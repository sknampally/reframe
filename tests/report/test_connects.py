"""RV-02: what each file connects to, read from the source with no model, each link citing the line that shows it."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from reframe.report import connects
from tests.report.test_code import cobol

ONLINE = cobol(
    "IDENTIFICATION DIVISION.", "PROGRAM-ID. ACCTUPD.", "DATA DIVISION.", "WORKING-STORAGE SECTION.",
    "01 WS-NEXT PIC X(8) VALUE 'ACCTMENU'.", "COPY ACCTREC.", "    EXEC SQL INCLUDE ACCDB2 END-EXEC.", "PROCEDURE DIVISION.",
    "    EXEC CICS READ FILE('ACCTDAT') INTO(ACCT-REC) RIDFLD(WS-ID)", "    END-EXEC.",
    "    EXEC CICS REWRITE FILE('ACCTDAT') FROM(ACCT-REC) END-EXEC.",
    "    EXEC CICS SEND MAP('ACCTUP1') MAPSET('ACCTUPM') END-EXEC.",
    "    CALL 'DATEVAL' USING WS-DATE.",
    "    EXEC SQL SELECT BALANCE INTO :HV-BAL FROM ACCOUNT END-EXEC.",
    "    EXEC CICS XCTL PROGRAM(WS-NEXT) END-EXEC.",
)
BATCH = cobol(
    "IDENTIFICATION DIVISION.", "PROGRAM-ID. ACCTRPT.", "ENVIRONMENT DIVISION.", "INPUT-OUTPUT SECTION.", "FILE-CONTROL.",
    "    SELECT ACCT-FILE ASSIGN TO ACCTIN", "        ORGANIZATION IS INDEXED.", "    SELECT RPT-FILE ASSIGN TO UT-S-RPTOUT.",
    "DATA DIVISION.", "PROCEDURE DIVISION.", "    OPEN INPUT ACCT-FILE OUTPUT RPT-FILE.", "    GOBACK.",
)
FILES = {
    "app/cbl/ACCTUPD.cbl": ONLINE, "app/cbl/ACCTRPT.cbl": BATCH, "app/cbl/DATEVAL.cbl": cobol("IDENTIFICATION DIVISION.", "PROGRAM-ID. DATEVAL."),
    "app/cbl/ACCTMENU.cbl": cobol("IDENTIFICATION DIVISION.", "PROGRAM-ID. ACCTMENU."),
    "app/cpy/ACCTREC.cpy": cobol("01 ACCT-REC.", "   05 ACCT-ID PIC X(8)."),
    "app/cpy/ACCDB2.cpy": cobol("    EXEC SQL DECLARE ACCOUNT TABLE", "       ( BALANCE DECIMAL(12, 2) )", "    END-EXEC."),
    "app/bms/ACCTUPM.bms": "ACCTUPM  DFHMSD TYPE=MAP\nACCTUP1  DFHMDI SIZE=(24,80)\n         DFHMSD TYPE=FINAL\n",
    "app/csd/APP.csd": "DEFINE TRANSACTION(AU01) GROUP(APP) PROGRAM(ACCTUPD)\nDEFINE FILE(ACCTDAT) GROUP(APP)\n       DSNAME(PROD.ACCT.KSDS)\n",
    "app/jcl/ACCTRPT.jcl": "//ACCTRPT  JOB 'RPT',CLASS=A\n//*  the nightly report\n//STEP01   EXEC PGM=ACCTRPT\n//ACCTIN   DD DISP=SHR,\n//            DSN=PROD.ACCT.KSDS\n"
                           "//RPTOUT   DD DSN=PROD.ACCT.REPORT,DISP=(NEW,CATLG)\n//SYSIN    DD *\nDSN=NOT.A.DD\n/*\n",
    "app/ddl/ACCOUNT.sql": "CREATE TABLE ACCOUNT (\n  ACCT_ID CHAR(8) NOT NULL,\n  BALANCE DECIMAL(12, 2)\n);\n",
    "app/ims/STAGE1.ims": "         APPLCTN PSB=ACCTRPT\n         TRANSACT CODE=IBRPT\n",
}


def ends(found: list[dict]) -> set[tuple]:
    return {("/".join(e["verbs"]), e["type"], e["name"], tuple(e["cites"])) for e in found}


class ConnectsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for rel, text in FILES.items():
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text(text)
        self.graph = connects.read(self.root)

    def context(self, rel: str) -> dict:
        from reframe.source import kinds
        path = self.root / rel
        return connects.context(self.graph, rel, kinds.kind_of(path), path.read_text().splitlines())

    def test_an_online_programs_connections_each_cite_their_line(self):
        self.assertEqual(self.graph.skipped, [])
        found = self.context("app/cbl/ACCTUPD.cbl")
        self.assertEqual(ends(found["in"]), {("starts", "transaction", "AU01", ("app/csd/APP.csd:1",))})
        out = ends(found["out"])
        # a file read and updated is one entry, with both verbs and both lines
        self.assertLessEqual({("reads/updates", "file", "ACCTDAT", ("app/cbl/ACCTUPD.cbl:9", "app/cbl/ACCTUPD.cbl:11")),
                              ("sends", "mapset", "ACCTUPM", ("app/cbl/ACCTUPD.cbl:12",)), ("call", "program", "DATEVAL", ("app/cbl/ACCTUPD.cbl:13",)),
                              ("uses", "table", "ACCOUNT", ("app/cbl/ACCTUPD.cbl:14",)), ("copies", "copybook", "ACCTREC", ("app/cbl/ACCTUPD.cbl:6",))}, out)
        # the XCTL's name is a variable, resolved through its VALUE as the flow resolves it
        xctl = next(e for e in found["out"] if "/".join(e["verbs"]) == "xctl")
        self.assertEqual((xctl["name"], xctl["path"]), ("ACCTMENU", "app/cbl/ACCTMENU.cbl"))
        cics = next(e for e in found["out"] if e["name"] == "ACCTDAT")
        self.assertEqual((cics["dataset"], cics["defined"]), (["PROD.ACCT.KSDS"], ["app/csd/APP.csd:2"]))
        table = next(e for e in found["out"] if e["type"] == "table")
        self.assertEqual(table["path"], "app/ddl/ACCOUNT.sql")

    def test_a_batch_program_is_run_by_its_job_and_its_dds_name_their_datasets(self):
        found = self.context("app/cbl/ACCTRPT.cbl")
        self.assertEqual(ends(found["in"]), {("runs", "job", "app/jcl/ACCTRPT.jcl", ("app/jcl/ACCTRPT.jcl:3",)),
                                             ("starts", "transaction", "IBRPT", ("app/ims/STAGE1.ims:2",))})  # IMS's own definition
        files = {e["name"]: e for e in found["out"] if e["type"] == "dd"}
        self.assertEqual({k: ("/".join(e["verbs"]), e["dataset"]) for k, e in files.items()},
                         {"ACCTIN": ("reads", ["PROD.ACCT.KSDS"]), "RPTOUT": ("writes", ["PROD.ACCT.REPORT"])})  # DSN on a continuation line too
        self.assertEqual(files["ACCTIN"]["defined"], ["app/jcl/ACCTRPT.jcl:5"])
        self.assertNotIn("ACCTDAT", {e["name"] for e in found["out"]})  # a DD is not the CICS file of another name

    def test_the_other_end_sees_the_link_too(self):
        self.assertEqual(ends(self.context("app/jcl/ACCTRPT.jcl")["out"]), {("runs", "program", "ACCTRPT", ("app/jcl/ACCTRPT.jcl:3",))})
        self.assertEqual({e["name"] for e in self.context("app/cpy/ACCTREC.cpy")["in"]}, {"ACCTUPD"})
        self.assertEqual({("/".join(e["verbs"]), e["name"]) for e in self.context("app/bms/ACCTUPM.bms")["in"]}, {("sends", "ACCTUPD")})
        self.assertEqual({("/".join(e["verbs"]), e["name"]) for e in self.context("app/ddl/ACCOUNT.sql")["in"]}, {("uses", "ACCTUPD")})
        csd = self.context("app/csd/APP.csd")
        self.assertIn(("starts", "program", "ACCTUPD"), {("/".join(e["verbs"]), e["type"], e["name"]) for e in csd["out"]})
        self.assertEqual({("/".join(e["verbs"]), e["name"]) for e in self.context("app/cbl/DATEVAL.cbl")["in"]}, {("call", "ACCTUPD")})

    def test_a_reader_that_fails_is_named_and_the_others_still_run(self):
        from unittest import mock
        with mock.patch.object(connects, "_screens", side_effect=ValueError("odd source")):
            graph = connects.read(self.root)
        self.assertEqual(graph.skipped, ["screens: ValueError: odd source"])
        self.assertTrue(any(x["kind"] == "reads" for x in graph.links))  # the file reader still ran
        self.assertFalse(any(x["kind"] == "sends" for x in graph.links))

    @unittest.skipUnless(shutil.which("node"), "Node is not installed")
    def test_the_page_draws_the_graph_and_lists(self):
        from unittest import mock
        from reframe.core.runfolder import new_run
        from reframe.report import code
        folder = new_run("demo", {"REFRAME_HOME": self.tmp.name + "/home"})
        import contextlib

        @contextlib.contextmanager
        def tree(_):
            yield self.root
        with mock.patch.object(code, "source_tree", tree), mock.patch.object(code, "rules", return_value=({}, {}, "")):
            pages = code.pages(folder, code.REVIEWS_LOCAL)
        page = Path(self.tmp.name) / "page.html"
        page.write_text(pages["app/cbl/ACCTUPD.cbl.html"])
        done = json.loads(subprocess.run([shutil.which("node"), str(Path(__file__).with_name("render_code.js")), str(page)],
                                         capture_output=True, text=True, timeout=60).stdout)
        self.assertTrue(done["ok"], done.get("error"))
        self.assertIn("<svg", done["main"])
        self.assertIn('href="../../app/csd/APP.csd.html#L1"', done["main"])  # the transaction's own line in the CSD
        self.assertIn("PROD.ACCT.KSDS", done["main"])


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(ConnectsTest(n) for n in vars(ConnectsTest) if n.startswith("test_"))
