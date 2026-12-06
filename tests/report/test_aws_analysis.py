"""RV-03: AWS Transform's own analysis on the code pages: its dependencies beside Reframe's readers, each link marked by
who found it, and its lines of code, complexity, coverage and catalog, read from the files the run retrieved."""
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from reframe.core.runfolder import new_run
from reframe.report import aws_analysis, connects
from tests.report.test_connects import FILES

# AWS Transform counts lines from 0: its 8 is line 9 of the file
DEPENDENCIES = [
    {"name": "ACCTUPD.cbl", "path": "app/cbl/ACCTUPD.cbl", "type": "COB", "dependencies": [
        {"dependencyType": "Exec CICS Read dataset; Exec CICS Rewrite dataset; [Dynamic] Call", "name": "ACCTDAT", "path": "Global:CICS_FILE:ACCTDAT",
         "type": "CICS_FILE", "properties": {"variableName": "WS-FILE", "lineNo": "[8 10];[8 10]"}},
        {"dependencyType": "Copy", "name": "ACCTREC.cpy", "path": "app/cpy/ACCTREC.cpy", "type": "CPY", "properties": {"lineNo": "5"}},
        {"dependencyType": "Copy", "name": "DFHAID", "path": None, "type": "System", "properties": {"lineNo": "4"}},
        {"dependencyType": "Exec CICS Return transaction", "name": "AU01", "path": "Global:TRANSACTION:AU01", "type": "TRANSACTION", "properties": {"lineNo": "14"}},
        {"dependencyType": "Call", "name": "NOTHERE", "path": None, "type": "Missing Program", "properties": {"lineNo": "12"}},
        {"dependencyType": "Select query", "name": "BANK.ACCOUNT", "path": "Global:TABLE:BANK.ACCOUNT", "type": "[SQL]TABLE", "properties": {"lineNo": "0"}}]},
    {"name": "ACCTRPT.cbl", "path": "app/cbl/ACCTRPT.cbl", "type": "COB", "dependencies": [
        {"dependencyType": "Close file; Open file; Read file", "name": "ACCT-FILE", "path": "Global:FILE_DEFINITION:ACCT-FILE", "type": "FILE_DEFINITION",
         "properties": {"lineNo": "10;10"}},
        {"dependencyType": "Assignment clause", "name": "ACCTIN", "path": "scripts/markers/ACCTIN", "type": "Unknown", "properties": {"lineNo": "5"}}]},
    {"name": "ACCTRPT.jcl", "path": "app/jcl/ACCTRPT.jcl", "type": "JCL", "dependencies": [
        {"dependencyType": "Exec program", "name": "ACCTRPT.cbl", "path": "app/cbl/ACCTRPT.cbl", "type": "COB",
         "properties": {"lineNo": "2", "JCL.ddnameToDataset": "STEP01.ACCTIN=PROD.ACCT.KSDS;STEP01.RPTOUT=PROD.ACCT.REPORT"}},
        {"dependencyType": "GDG increment; Write Dataset", "name": "PROD.ACCT.REPORT", "path": "Global:DATASET:PROD.ACCT.REPORT", "type": "GDG BASE",
         "properties": {"lineNo": "5", "JCL.gdgOperation": "+1"}},
        {"dependencyType": "PDS use", "name": "PROD.LOADLIB", "path": None, "type": "Missing PDS", "properties": {"lineNo": "1"}}]},
    {"name": "NIGHTLY-1", "path": "Global:SCHEDULED_TASK:NIGHTLY-1", "type": "SCHEDULED_TASK", "dependencies": [
        {"dependencyType": "Exec JCL", "name": "ACCTRPT.jcl", "path": "app/jcl/ACCTRPT.jcl", "type": "JCL", "properties": None}]},
]


class AwsLinksTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for rel, text in FILES.items():
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text(text)
        self.graph = connects.read(self.root, {"dependencies": DEPENDENCIES})

    def context(self, rel: str) -> dict:
        from reframe.source import kinds
        path = self.root / rel
        return connects.context(self.graph, rel, kinds.kind_of(path), path.read_text().splitlines())

    def entry(self, found: list[dict], name: str, cls: str | None = None) -> dict:
        return next(e for e in found if e["name"] == name and (cls is None or e["cls"] == cls))

    def test_links_both_found_are_one_entry_and_aws_lines_count_from_one(self):
        self.assertEqual(self.graph.skipped, [])
        out = self.context("app/cbl/ACCTUPD.cbl")["out"]
        cics = self.entry(out, "ACCTDAT")
        self.assertEqual((cics["by"], cics["verbs"], cics["cites"]), (["reframe", "aws"], ["reads", "updates"], ["app/cbl/ACCTUPD.cbl:9", "app/cbl/ACCTUPD.cbl:11"]))
        self.assertEqual(cics["details"], ["dynamic, through WS-FILE"])
        self.assertEqual(self.entry(out, "ACCTREC")["by"], ["reframe", "aws"])
        self.assertEqual(self.entry(out, "ACCOUNT", "table")["by"], ["reframe", "aws"])  # its schema is dropped to match

    def test_what_only_aws_transform_finds_is_marked_so(self):
        out = self.context("app/cbl/ACCTUPD.cbl")["out"]
        system = self.entry(out, "DFHAID")
        self.assertEqual((system["by"], system["type"], system["outside"]), (["aws"], "copybook", ["the system"]))
        missing = self.entry(out, "NOTHERE")
        self.assertEqual((missing["type"], missing["outside"], missing["cites"]), ("program", ["the snapshot"], ["app/cbl/ACCTUPD.cbl:13"]))
        self.assertEqual(self.entry(out, "AU01")["verbs"], ["returns"])

    def test_a_batch_file_by_its_fd_and_its_dd_is_one_file_with_the_steps_datasets(self):
        out = self.context("app/cbl/ACCTRPT.cbl")["out"]
        acct = [e for e in out if e["cls"] == "file" and e["name"] == "ACCTIN"]
        self.assertEqual(len(acct), 1)  # AWS's ACCT-FILE (the FD) and ACCTIN (the DD) are Reframe's DD of the SELECT
        self.assertEqual((sorted(acct[0]["by"]), acct[0]["dataset"]), (["aws", "reframe"], ["PROD.ACCT.KSDS"]))

    def test_a_jobs_datasets_and_its_schedule(self):
        found = self.context("app/jcl/ACCTRPT.jcl")
        report = self.entry(found["out"], "PROD.ACCT.REPORT")
        self.assertEqual((report["type"], report["verbs"], report["details"], report["cites"]),
                         ("dataset", ["writes"], ["generation +1"], ["app/jcl/ACCTRPT.jcl:6"]))
        self.assertNotIn("PROD.LOADLIB", {e["name"] for e in found["out"]})  # a load library says nothing a reviewer needs
        task = self.entry(found["in"], "NIGHTLY-1")
        self.assertEqual((task["type"], task["verbs"], task["by"]), ("task", ["runs"], ["aws"]))

    def test_without_aws_results_every_link_is_reframes_and_none_is_marked(self):
        found = connects.read(self.root)
        self.assertEqual(found.sources, {"reframe"})


class LoadTest(unittest.TestCase):
    def test_the_runs_files_are_read_and_each_part_is_optional(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = new_run("demo", {"REFRAME_HOME": tmp})
            self.assertIsNone(aws_analysis.load(folder))
            results = folder.path("outputs/aws/results")
            results.mkdir(parents=True)
            with zipfile.ZipFile(results / "analyze_code_results.zip", "w") as z:
                z.writestr("dependencies_1.json", json.dumps(DEPENDENCIES))
                z.writestr("assets_1.csv", "Name,Path,File type,Cyclomatic Complexity,Total lines,Empty Lines,Effective Lines,Comment Lines\n"
                                           "ACCTUPD.cbl,app/cbl/ACCTUPD.cbl,COB,7,15,0,12,3\n")
                z.writestr("missing_1.csv", "Name,Type,Path,Parents,Link Types\nNOTHERE,Missing Program,-,ACCTUPD.cbl,Call\n")
            with zipfile.ZipFile(results / "slicing_outputs.zip", "w") as z:
                z.writestr("json/app/cbl/ACCTUPD.cbl/stage8_statistics.json", json.dumps({"coverage": 90.7272, "uncovered_lines": {"12": "x", "9": "y"}}))
            catalog = folder.path("outputs/catalog")
            (catalog / "app/data/program").mkdir(parents=True)
            (catalog / "business_function.csv").write_text("bf_name,bf_id,path_name,path_id\nAccount upkeep,BF-1,Update an account,DP-1\n")
            (catalog / "app/data/program/0.js").write_text('DVS.load("program/0", ' + json.dumps([{"id": "app/cbl/ACCTUPD.cbl", "loc": 12, "bfs": ["BF-1"],
                                                       "paths": [{"path_id": "DP-1", "display": {"en": "Update an account"}, "position": "entry"}]}]) + ");\n")
            found = aws_analysis.load(folder)
        self.assertEqual(len(found["dependencies"]), 4)
        self.assertEqual(found["assets"]["app/cbl/ACCTUPD.cbl"], {"type": "COB", "complexity": 7, "total": 15, "effective": 12, "comment": 3, "empty": 0})
        self.assertEqual(found["missing"], [{"name": "NOTHERE", "type": "Missing Program", "parents": ["ACCTUPD.cbl"], "links": "Call"}])
        self.assertEqual(found["coverage"]["app/cbl/ACCTUPD.cbl"], {"pct": 90.7, "uncovered": [9, 12]})
        self.assertEqual(found["catalog"]["app/cbl/ACCTUPD.cbl"], {"loc": 12, "functions": ["Account upkeep"],
                                                                   "paths": [{"name": "Update an account", "position": "entry"}]})


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite(AwsLinksTest(n) for n in vars(AwsLinksTest) if n.startswith("test_"))
    suite.addTests(LoadTest(n) for n in vars(LoadTest) if n.startswith("test_"))
    return suite
