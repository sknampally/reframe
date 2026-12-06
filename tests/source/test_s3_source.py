"""The owner's decision of 3 December 2026: a client's code may already be in S3, so a run can read its source from
s3://<bucket>/<key>.zip or s3://<bucket>/<prefix>/ with the run's AWS sign-in, and never writes to that bucket."""
import io
import tempfile
import unittest
import zipfile
from pathlib import Path

from reframe.core.errors import Stop
from reframe.core.runfolder import new_run
from reframe.source import snapshot

PROGRAM = "000100 IDENTIFICATION DIVISION.\n000200 PROGRAM-ID. PAY01C.\n"
FILES = {"app/cbl/PAY01C.cbl": PROGRAM, "app/jcl/PAYJOB.jcl": "//PAYJOB JOB 'PAY',CLASS=A\n//STEP01 EXEC PGM=PAY01C\n"}


class FakeAws:
    """Serves one bucket: a ZIP object, and the same files under a prefix. Records every call."""

    def __init__(self):
        self.calls = []
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as z:
            for name, text in FILES.items():
                z.writestr(name, text)
        self.zip = buffer.getvalue()

    def read(self, *args, timeout=120):
        self.calls.append(args)
        if args[:2] == ("s3api", "get-object"):
            Path(args[-1]).write_bytes(self.zip)
        elif args[:2] == ("s3", "cp"):
            target = Path(args[3])
            if "empty" not in args[2]:
                for name, text in FILES.items():
                    (target / name).parent.mkdir(parents=True, exist_ok=True)
                    (target / name).write_text(text)
        return {}


class S3SourceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = new_run("demo", {"REFRAME_HOME": self.tmp.name})
        self.aws = FakeAws()

    def names(self, record):
        with zipfile.ZipFile(self.folder.path(record["archive"])) as z:
            return sorted(z.namelist())

    def test_s3_locations_are_a_kind_of_source(self):
        self.assertEqual(snapshot.kind("s3://client-code/carddemo.zip"), "s3")
        self.assertEqual(snapshot.kind("s3://client-code/legacy/carddemo/"), "s3")
        with self.assertRaises(Stop):
            snapshot.kind("s3://Not_A_Bucket/x.zip")

    def test_a_zip_object_is_read_as_it_is(self):
        record = snapshot.take(self.folder, "s3://client-code/carddemo.zip", None, aws=self.aws)
        self.assertEqual((record["form"], record["files"]), ("s3-zip", 2))
        self.assertEqual(self.names(record), sorted(FILES))
        self.assertEqual(self.aws.calls[0][:6], ("s3api", "get-object", "--bucket", "client-code", "--key", "carddemo.zip"))
        self.assertFalse(any(c[1] in ("put-object", "delete-object", "rm") for c in self.aws.calls))  # never written to

    def test_a_prefix_is_read_and_zipped_as_a_folder_is(self):
        record = snapshot.take(self.folder, "s3://client-code/legacy/carddemo", None, aws=self.aws)
        self.assertEqual(record["form"], "s3-folder")
        self.assertEqual(self.names(record), sorted(FILES))
        self.assertEqual(self.aws.calls[0][:3], ("s3", "cp", "s3://client-code/legacy/carddemo/"))  # a prefix ends with /
        self.assertFalse(self.folder.path("source/s3").exists())  # the downloaded copy is not kept beside the archive

    def test_an_empty_prefix_a_ref_or_no_sign_in_is_refused(self):
        with self.assertRaises(Stop) as empty:
            snapshot.take(self.folder, "s3://client-code/empty/", None, aws=self.aws)
        self.assertIn("no files under", empty.exception.message)
        with self.assertRaises(Stop) as ref:
            snapshot.take(self.folder, "s3://client-code/carddemo.zip", "main", aws=self.aws)
        self.assertIn("--ref", ref.exception.message)
        with self.assertRaises(Stop) as signin:
            snapshot.take(self.folder, "s3://client-code/carddemo.zip", None)
        self.assertIn("--profile", signin.exception.message)

    def test_a_claude_only_run_from_s3_needs_a_profile(self):
        import os
        from unittest import mock
        from reframe.core.commands import starting
        with mock.patch.dict(os.environ, {"REFRAME_HOME": self.tmp.name}), mock.patch("reframe.core.commands._fail", side_effect=lambda stop: stop) as failed:
            starting.start_claude_only(source="s3://client-code/carddemo.zip", profile=None, ref=None, mode="autonomous", region=None, project=None,
                                       auth="subscription", max_agents=None, foreground=False, brief=False, stack=None, legacy=None)
        self.assertIn("--profile", failed.call_args.args[0].message)


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(S3SourceTest(n) for n in vars(S3SourceTest) if n.startswith("test_"))
