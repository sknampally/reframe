"""Review pages show where each requirement and rule comes from: its programs and cited lines, linked to the file's code
page, never to a code host."""
import tempfile
import unittest
import zipfile

from reframe.core.runfolder import new_run
from reframe.report import build, sources

SHA = "59cc6c2fd7ebd7ef7925cad552a01a4b8b6e4d5e"


def snap(source: str, form: str = "git-url", commit: str = SHA) -> dict:
    return {"source": source, "form": form, "commit": commit, "archive": "source/archive.zip"}


class ProgramFilesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = new_run("demo", {"REFRAME_HOME": self.tmp.name})
        self.folder.path("source").mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(self.folder.path("source/archive.zip"), "w") as z:
            for name in ("app/cbl/PAY01C.cbl", "app/cpy/PAY01C.cpy", "app/jcl/PAYJOB.jcl", "app/cbl/TWICE.cbl", "lib/TWICE.cbl", "docs/PAY01C.md"):
                z.writestr(name, "x")
        self.folder.save("snapshot.json", snap("https://github.com/acme/app.git"))

    def test_each_program_gets_its_own_file_and_a_tie_gets_none(self):
        found = sources.program_files(self.folder, snap(""), {"PAY01C", "payjob", "TWICE", "GONE"})
        self.assertEqual(found, {"PAY01C": "app/cbl/PAY01C.cbl", "PAYJOB": "app/jcl/PAYJOB.jcl"})

    def test_the_page_data_carries_the_links(self):
        data = build.collect(self.folder)
        self.assertNotIn("browse", data["source"])  # nothing links to a code host (3 December 2026)
        self.assertEqual(data["source"]["programs"], {})  # no rule names a program here
        linked = sources.linked(self.folder, snap(""), {"source": {}, "rules": [{"program": "PAY01C", "originals": [{"program": "PAYJOB"}]}],
                                                        "requirements": [{"programs": ["TWICE"]}]})
        self.assertEqual(linked["source"]["programs"], {"PAY01C": "app/cbl/PAY01C.cbl", "PAYJOB": "app/jcl/PAYJOB.jcl"})

    def test_the_template_shows_programs_and_citations_on_every_card(self):
        page = build.TEMPLATE
        for piece in ("function citeLink(", "function programLink(", "function ruleCites(", "whereLine(r.programs", "'<h4>Evidence in the source</h4>' + ruleCites(r)"):
            self.assertIn(piece, page)


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for case in (ProgramFilesTest,):
        suite.addTests(case(n) for n in vars(case) if n.startswith("test_"))
    return suite
