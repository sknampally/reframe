"""Fixes from the release review of 3 December 2026 to the code pages (RV-01 to RV-03) and the published copy."""
import json
import re
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from reframe.report import aws_analysis, code, connects, publish
from tests.report.test_code import CodePagesTest, cobol
from tests.report.test_connects import FILES


def data(page: str) -> dict:
    return json.loads(re.search(r"const D = (.*?);\n", page).group(1))


class PagesReviewTest(CodePagesTest):
    def test_a_bad_aws_file_costs_only_its_own_part(self):
        results = self.folder.path("outputs/aws/results")
        results.mkdir(parents=True)
        (results / "analyze_code_results.zip").write_bytes(b"not a zip")
        with zipfile.ZipFile(results / "slicing_outputs.zip", "w") as z:
            z.writestr("json/app/cbl/PAY01C.cbl/stage8_statistics.json", json.dumps({"coverage": 50.0, "uncovered_lines": {"9": "x"}}))
        found = aws_analysis.load(self.folder)
        self.assertEqual(found["coverage"]["app/cbl/PAY01C.cbl"]["pct"], 50.0)
        self.assertIn("AWS Transform's code analysis: BadZipFile", found["skipped"][0])
        shown = data(self.built()["app/cbl/PAY01C.cbl.html"])  # the pages are still written, naming what was skipped
        self.assertTrue(any("BadZipFile" in s for s in shown["skipped"]))

    def test_a_failure_in_the_code_pages_never_costs_the_review(self):
        from reframe.report import build
        reviewed = {"source": {}}
        with mock.patch.object(code, "build_code", side_effect=RuntimeError("odd source")):
            build._with_code(self.folder, reviewed, "../code/")
        self.assertNotIn("code", reviewed["source"])
        self.assertIn("code_pages_failed", self.folder.path("events.jsonl").read_text())

    def test_source_text_cannot_end_the_script_or_take_the_title(self):
        page = code.render({"lines": ["<!-- {{title}} <script>", "</script>"], "index": True, "files": []}, "x.j2 · source")
        payload = page.split("const D = ", 1)[1].split(";\n", 1)[0]
        self.assertNotIn("<", payload)
        self.assertEqual(json.loads(payload)["lines"][0], "<!-- {{title}} <script>")
        self.assertIn("<title>x.j2 · source</title>", page)

    def test_the_reviews_and_a_published_copy_link_only_to_files_with_a_page(self):
        code.build_code(self.folder)
        files = self.folder.load("code/files.json")
        self.assertIn("app/cbl/PAY01C.cbl", files)
        self.assertNotIn("app/data/PAY.dat", files)  # binary: no page, so no link
        self.assertNotIn("docs/README.md", files)

    def test_a_published_copy_without_the_reconciled_review_marks_claudes_rules(self):
        self.folder.save("outputs/reconcile/rules.json", {})
        with mock.patch("reframe.report.reconciled.collect_reconciled") as collected:
            self.assertEqual(code.rules(self.folder, reconciled_page=False)[2], "")
        collected.assert_not_called()

    def test_published_source_keeps_its_own_words(self):
        self.folder.update(profile="default", account="123456789012")
        cleaner = publish.Cleaner(self.folder, generic=False, with_profile=False)
        text = "switch (x) { default: send('ops@example.com', 'arn:aws:iam::123456789012:role/x') }"
        cleaned = cleaner.clean(text)
        self.assertIn("default:", cleaned)
        self.assertIn("ops@example.com", cleaned)
        self.assertNotIn("123456789012", cleaned)
        self.assertIn("<profile>", publish.Cleaner(self.folder).clean("profile default here"))  # the reviews are cleaned as before


class LinksReviewTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for rel, text in FILES.items():
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text(text)

    def test_an_end_with_no_page_keeps_its_name_and_loses_its_link(self):
        deps = [{"name": "ACCTUPD.cbl", "path": "app/cbl/ACCTUPD.cbl", "type": "COB", "dependencies": [
            {"dependencyType": "Control card", "name": "PARM.txt", "path": "app/ctl/PARM.txt", "type": "CTL", "properties": {"lineNo": "3"}}]}]
        (self.root / "app/ctl").mkdir(parents=True)
        (self.root / "app/ctl/PARM.txt").write_text("SOME PARM\n")
        g = connects.read(self.root, {"dependencies": deps})
        lines = (self.root / "app/cbl/ACCTUPD.cbl").read_text().splitlines()
        parm = next(e for e in connects.context(g, "app/cbl/ACCTUPD.cbl", "cobol", lines, {"app/cbl/ACCTUPD.cbl"})["out"] if e["name"] == "PARM.txt")
        self.assertIsNone(parm["path"])

    def test_two_programs_of_one_name_do_not_share_links(self):
        (self.root / "b/cbl").mkdir(parents=True)
        (self.root / "b/cbl/ACCTUPD.cbl").write_text(FILES["app/cbl/ACCTUPD.cbl"])
        g = connects.read(self.root)
        lines = FILES["app/cbl/ACCTUPD.cbl"].splitlines()
        first = connects.context(g, "app/cbl/ACCTUPD.cbl", "cobol", lines)
        second = connects.context(g, "b/cbl/ACCTUPD.cbl", "cobol", lines)
        self.assertTrue(first["out"])
        self.assertFalse(any(c.startswith("app/") for e in second["out"] for c in e["cites"]))  # never the other file's lines

    def test_an_open_over_several_lines_opens_every_file(self):
        batch = cobol("IDENTIFICATION DIVISION.", "PROGRAM-ID. TWOFILE.", "ENVIRONMENT DIVISION.", "INPUT-OUTPUT SECTION.", "FILE-CONTROL.",
                      "    SELECT IN-FILE ASSIGN TO INDD.", "    SELECT OUT-FILE ASSIGN TO OUTDD.", "DATA DIVISION.", "PROCEDURE DIVISION.",
                      "    OPEN INPUT IN-FILE", "         OUTPUT OUT-FILE.", "    GOBACK.")
        (self.root / "app/cbl/TWOFILE.cbl").write_text(batch)
        g = connects.read(self.root)
        found = connects.context(g, "app/cbl/TWOFILE.cbl", "cobol", batch.splitlines())
        self.assertEqual(sorted((e["name"], e["verbs"][0]) for e in found["out"] if e["type"] == "dd"), [("INDD", "reads"), ("OUTDD", "writes")])


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite(PagesReviewTest(n) for n in vars(PagesReviewTest) if n.startswith("test_"))
    suite.addTests(LinksReviewTest(n) for n in vars(LinksReviewTest) if n.startswith("test_"))
    return suite
