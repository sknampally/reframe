"""RV-01: a page for every source file, in full, with the rules that cite it marked on its lines, an outline, its copybooks
linked, and how much of a program's PROCEDURE DIVISION the rules cite."""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from reframe.core.runfolder import new_run
from reframe.report import code


def cobol(*lines: str) -> str:
    return "".join(f"000{n:03d}" + (line if line.startswith("*") else " " + line) + "\n" for n, line in enumerate(lines, 1))


PROGRAM = cobol(
    "IDENTIFICATION DIVISION.",
    "PROGRAM-ID. PAY01C.",
    "DATA DIVISION.",
    "WORKING-STORAGE SECTION.",
    "COPY PAYREC.",
    "PROCEDURE DIVISION.",
    "MAIN-PARA.",
    "    PERFORM CHECK-AMOUNT",
    "    GOBACK.",
    "*   a comment is not code",
    "CHECK-AMOUNT.",
    "    IF PAY-AMOUNT = ZERO",
    "       MOVE 'Amount required' TO MSG",
    "    END-IF.",
)
FILES = {"app/cbl/PAY01C.cbl": PROGRAM, "app/cpy/PAYREC.cpy": cobol("01 PAY-RECORD.", "   05 PAY-AMOUNT PIC 9(7)V99."),
         "app/jcl/PAYJOB.jcl": "//PAYJOB   JOB 'PAY',CLASS=A\n//*  the nightly run\n//STEP01   EXEC PGM=PAY01C\n//SYSOUT   DD SYSOUT=*\n",
         "app/bms/PAYMAP.bms": "PAYSET   DFHMSD TYPE=MAP\nPAYMAP   DFHMDI SIZE=(24,80)\n         DFHMSD TYPE=FINAL\n",
         "app/data/PAY.dat": "\x00\x01binary", "docs/README.md": "# notes\n", "web/index.html": "<html><body></body></html>\n"}
RULES = {"app/cbl/PAY01C.cbl": [{"key": "rec/r1", "id": "R-1", "name": "A payment needs an amount", "text": "IF the amount is zero ...", "program": "PAY01C",
                                 "requirements": ["REQ-F-002"], "review": "reconciled", "hash": "#/c/0/rec/r1", "decision": "Kept: the code supports it",
                                 "confidence": "high", "ranges": [[12, 14]]}]}


class CodePagesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = new_run("demo", {"REFRAME_HOME": self.tmp.name})
        self.folder.update(project="demo")
        self.folder.path("source").mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(self.folder.path("source/archive.zip"), "w") as z:
            for name, text in FILES.items():
                z.writestr(name, text)
        self.folder.save("snapshot.json", {"source": "https://github.com/acme/pay.git", "form": "git-url", "commit": "a" * 40, "archive": "source/archive.zip"})

    def built(self, by_program=None):
        with mock.patch.object(code, "rules", return_value=(RULES, by_program or {}, "reconciled")):
            return code.pages(self.folder, code.REVIEWS_LOCAL)

    @staticmethod
    def data(page: str) -> dict:
        return json.loads(re.search(r"const D = (.*?);\n", page).group(1))

    def test_source_files_get_pages_and_data_and_documents_do_not(self):
        self.assertEqual(sorted(self.built()), ["app/bms/PAYMAP.bms.html", "app/cbl/PAY01C.cbl.html", "app/cpy/PAYREC.cpy.html", "app/jcl/PAYJOB.jcl.html",
                                                "index.html", "web/index.html.html"])

    def test_a_program_page_has_its_outline_copybooks_marks_and_coverage(self):
        shown = self.data(self.built()["app/cbl/PAY01C.cbl.html"])
        self.assertEqual(len(shown["lines"]), 14)
        self.assertEqual([(o["name"], o["level"]) for o in shown["outline"]],
                         [("IDENTIFICATION DIVISION", 0), ("DATA DIVISION", 0), ("WORKING-STORAGE", 1), ("PROCEDURE DIVISION", 0), ("MAIN-PARA", 2), ("CHECK-AMOUNT", 2)])
        self.assertEqual(shown["copies"], [{"line": 5, "name": "PAYREC", "path": "app/cpy/PAYREC.cpy"}])
        self.assertEqual(shown["rules"][0]["ranges"], [[12, 14]])
        # the PROCEDURE DIVISION's code: 7 lines without the comment; the rule cites 3 of them
        self.assertEqual(shown["coverage"], {"code": 7, "cited": 3})
        self.assertNotIn("github", shown)  # nothing links to a code host
        self.assertEqual((shown["up"], shown["reviews"]["reconciled"]), ("../../", "../reconcile/index.html"))

    def test_a_job_and_a_mapset_are_outlined(self):
        pages = self.built()
        self.assertEqual([o["name"] for o in self.data(pages["app/jcl/PAYJOB.jcl.html"])["outline"]], ["PAYJOB JOB", "STEP01 (PAY01C)"])
        self.assertEqual([o["name"] for o in self.data(pages["app/bms/PAYMAP.bms.html"])["outline"]], ["PAYSET (mapset)", "PAYMAP (map)"])

    def test_rules_with_no_lines_are_listed_on_their_programs_page(self):
        named = {"PAY01C": [{"key": "aws/x", "id": "", "name": "Pay", "text": "t", "program": "PAY01C", "requirements": [], "review": "aws", "hash": "#/f/0",
                             "decision": "", "confidence": ""}]}
        pages = self.built(named)
        self.assertEqual([r["name"] for r in self.data(pages["app/cbl/PAY01C.cbl.html"])["named"]], ["Pay"])
        self.assertEqual(self.data(pages["app/cpy/PAYREC.cpy.html"])["named"], [])  # a copybook is not the program
        listed = {f["path"]: f for f in self.data(pages["index.html"])["files"]}
        self.assertEqual((listed["app/cbl/PAY01C.cbl"]["rules"], listed["app/cbl/PAY01C.cbl"]["cited"]), (2, 3))

    def test_the_build_writes_the_folder_and_no_snapshot_means_no_pages(self):
        with mock.patch.object(code, "rules", return_value=({}, {}, "")):
            index = code.build_code(self.folder)
        self.assertEqual(index, self.folder.path(code.FOLDER) / "index.html")
        self.assertTrue((self.folder.path(code.FOLDER) / "app/cbl/PAY01C.cbl.html").is_file())
        self.folder.path("source/archive.zip").unlink()
        with mock.patch.object(code, "rules", return_value=({}, {}, "")):
            self.assertIsNone(code.build_code(self.folder))

    @unittest.skipUnless(shutil.which("node"), "Node is not installed")
    def test_the_pages_render_without_a_script_error(self):
        pages = self.built()
        out = Path(self.tmp.name) / "pages"
        for name in ("index.html", "app/cbl/PAY01C.cbl.html", "app/jcl/PAYJOB.jcl.html"):
            (out / name).parent.mkdir(parents=True, exist_ok=True)
            (out / name).write_text(pages[name])
        script = Path(__file__).with_name("render_code.js")
        for name, hash_ in (("index.html", ""), ("app/cbl/PAY01C.cbl.html", "#L12-L14"), ("app/jcl/PAYJOB.jcl.html", "")):
            done = json.loads(subprocess.run([shutil.which("node"), str(script), str(out / name), hash_], capture_output=True, text=True, timeout=60).stdout)
            self.assertTrue(done["ok"], done.get("error"))
        program = json.loads(subprocess.run([shutil.which("node"), str(script), str(out / "app/cbl/PAY01C.cbl.html")], capture_output=True, text=True, timeout=60).stdout)
        self.assertIn('data-r="0"', program["main"])  # the rule's mark at its first line
        self.assertIn('href="../../app/cpy/PAYREC.cpy.html"', program["main"])  # the COPY opens the copybook's page
        self.assertIn("../reconcile/index.html#/c/0/rec/r1", program["main"])  # and the rule its place in the review
        self.assertIn("43% of the PROCEDURE DIVISION", program["head"])


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(CodePagesTest(n) for n in vars(CodePagesTest) if n.startswith("test_"))
