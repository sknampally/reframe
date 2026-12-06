"""MP-10: Db2 tables defined in SQL DDL or in-stream in JCL (members and Jinja templates) are data contracts on a
mainframe codebase, with their columns, SQL types and keys, matched to the host-variable copybooks that declare them."""
import tempfile
import unittest
from pathlib import Path

from reframe.design import contracts, package, schema, specs
from tests.design.test_flow import cobol
from tests.design.test_specs import SpecsTest, STACK, written

JCL = """//DB2CREAT JOB 'DB2',NOTIFY=&SYSUID,CLASS=A
//JOBLIB  DD  DISP=SHR,DSN={{ db2.hlq }}.SDSNLOAD
//SYSIN    DD  *
-- the bank's tables
CREATE TABLESPACE ACCOUNT IN BANKZ ;

CREATE TABLE BANKZ.ACCOUNT (
                    ACCOUNT_SORTCODE               CHAR(6) NOT NULL,
                    ACCOUNT_NUMBER                 CHAR(8) NOT NULL,
                    ACCOUNT_OPENED                 DATE,
                    ACCOUNT_BALANCE                DECIMAL(12, 2)
                   )
IN BANKZ.ACCOUNT   NOT VOLATILE
CARDINALITY  AUDIT NONE  DATA CAPTURE NONE;

CREATE UNIQUE INDEX BANKZ.ACCTINDX
  ON BANKZ.ACCOUNT(ACCOUNT_SORTCODE,ACCOUNT_NUMBER)
  ;

CREATE TABLE {{ db2.schema }}.PROCTRAN (
                    PROCTRAN_NUMBER                CHAR(8) NOT NULL,
                    PROCTRAN_AMOUNT                DECIMAL(12, 2)
                   );
/*
"""
DCLGEN = cobol(
    "    EXEC SQL DECLARE ACCOUNT TABLE",
    "       ( ACCOUNT_SORTCODE             CHAR(06) NOT NULL,",
    "         ACCOUNT_NUMBER               CHAR(8) NOT NULL,",
    "         ACCOUNT_OPENED               DATE,",
    "         ACCOUNT_BALANCE              DECIMAL(10, 2) )",
    "    END-EXEC.",
    "01 HV-ACCOUNT-ROW.",
    "   03 HV-ACCOUNT-SORTCODE PIC X(6).",
)
RECORD = cobol("01 ACCOUNT-DATA.", "   05 ACCOUNT-ID PIC X(8).")
BY_DCLGEN = cobol(
    "IDENTIFICATION DIVISION.", "PROGRAM-ID. INQACC.", "DATA DIVISION.", "WORKING-STORAGE SECTION.",
    "    EXEC SQL INCLUDE ACCDB2 END-EXEC.", "COPY ACCOUNT.", "PROCEDURE DIVISION.",
    "    EXEC SQL SELECT ACCOUNT_NUMBER INTO :HV-ACCOUNT-SORTCODE FROM ACCOUNT END-EXEC.",
)
BY_SQL = cobol(
    "IDENTIFICATION DIVISION.", "PROGRAM-ID. XFRFUN.", "DATA DIVISION.", "WORKING-STORAGE SECTION.", "PROCEDURE DIVISION.",
    "    EXEC SQL INSERT INTO PROCTRAN (PROCTRAN_NUMBER) VALUES (:HV-ACCOUNT) END-EXEC.",
)


def bank(root: Path) -> Path:
    for rel, text in ((".setup/jcl/Db2-create.j2", JCL), ("src/copy/ACCDB2.cpy", DCLGEN), ("src/copy/ACCOUNT.cpy", RECORD),
                      ("src/cobol/INQACC.cbl", BY_DCLGEN), ("src/cobol/XFRFUN.cbl", BY_SQL),
                      ("docs/README.md", "CREATE TABLE NOTES (A INT);\n")):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text)
    return root


class Db2TablesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.legacy = bank(Path(self.tmp.name))

    def tearDown(self):
        self.tmp.cleanup()

    def test_tables_in_a_jcl_template_with_their_columns_types_and_keys(self):
        keys = contracts.table_keys(self.legacy)
        # a copybook already has the name ACCOUNT, so the table's contract is ACCOUNT-TABLE; a document is never read
        self.assertEqual(keys, {"ACCOUNT": "ACCOUNT-TABLE", "PROCTRAN": "PROCTRAN"})
        found = contracts.contracts(self.legacy, {"ACCOUNT-TABLE", "PROCTRAN", "ACCOUNT"}, contracts.stack_types(contracts.parse_stack(STACK)))
        table = found["ACCOUNT-TABLE"]
        self.assertEqual((table["kind"], table["file"], table["records"][0]["name"]), ("table", ".setup/jcl/Db2-create.j2", "ACCOUNT"))
        self.assertIn("in JCL", table["how"])
        fields = {f["name"]: f for f in table["records"][0]["fields"]}
        self.assertEqual(list(fields), ["ACCOUNT_SORTCODE", "ACCOUNT_NUMBER", "ACCOUNT_OPENED", "ACCOUNT_BALANCE"])
        lines = JCL.splitlines()
        for f in fields.values():  # each column cites its own line in the template
            self.assertIn(f["name"], lines[f["line"] - 1])
        self.assertEqual(fields["ACCOUNT_BALANCE"]["pic"], "DECIMAL(12, 2)")
        self.assertEqual((fields["ACCOUNT_BALANCE"]["type"], fields["ACCOUNT_BALANCE"]["scale"]), ("decimal", 2))
        self.assertEqual(fields["ACCOUNT_BALANCE"]["stack"]["column"], "NUMERIC(12,2)")
        self.assertEqual(fields["ACCOUNT_OPENED"]["type"], "date")
        self.assertEqual([f["key"] for f in fields.values() if f.get("key")], ["unique: ACCTINDX", "unique: ACCTINDX"])
        self.assertFalse(fields["ACCOUNT_NUMBER"]["nullable"])
        self.assertEqual(found["PROCTRAN"]["records"][0]["name"], "PROCTRAN")  # a Jinja-qualified name
        self.assertNotIn("kind", found["ACCOUNT"])  # the copybook of the same name stays a copybook

    def test_the_host_variable_copybook_and_where_it_differs(self):
        table = contracts.contracts(self.legacy, {"ACCOUNT-TABLE"}, contracts.stack_types(None))["ACCOUNT-TABLE"]
        # CHAR(06) is CHAR(6): only the balance's precision differs
        self.assertEqual(table["host_variables"], [{"copybook": "ACCDB2", "differences": ["ACCOUNT_BALANCE: DECIMAL(12, 2) in the table, DECIMAL(10, 2) in ACCDB2"]}])
        text = package.contract_md(table, "Table of INQACC.")
        self.assertIn("| ACCOUNT_SORTCODE | unique: ACCTINDX | CHAR(6) NOT NULL |", text)
        self.assertIn("Host variables: copybook ACCDB2: its declaration differs from the table's: ACCOUNT_BALANCE: DECIMAL(12, 2) in the table, "
                      "DECIMAL(10, 2) in ACCDB2.", text)

    def test_programs_use_a_table_by_its_copybook_or_their_sql(self):
        uses = contracts.uses(self.legacy)
        self.assertEqual(uses["INQACC"], {"ACCDB2": "working storage", "ACCOUNT": "working storage", "ACCOUNT-TABLE": "table"})
        # XFRFUN names PROCTRAN in its SQL; its host variable :HV-ACCOUNT is not the ACCOUNT table
        self.assertEqual(uses["XFRFUN"], {"PROCTRAN": "table"})

    def test_a_commented_out_table_is_not_a_table(self):  # P4-17 (#543)
        (self.legacy / "src/ddl").mkdir()
        (self.legacy / "src/ddl/ACCOUNT.sql").write_text(
            "/* the old definition:\nCREATE TABLE OLDACCT (\n  OLD_ID CHAR(4)\n);\n*/\n"
            "CREATE TABLE PROCTRAN ( /* the number */\n  PROCTRAN_NUMBER CHAR(8) NOT NULL,\n  PRIMARY KEY (PROCTRAN_NUMBER)\n);\n")
        tables = contracts.db2_tables(self.legacy, {})
        self.assertNotIn("OLDACCT", tables)
        field = tables["PROCTRAN"]["records"][0]["fields"][0]
        self.assertEqual((field["name"], field["line"]), ("PROCTRAN_NUMBER", 7))  # lines kept through the comment
        self.assertEqual(sorted(contracts.db2_tables(self.legacy, {})), ["ACCOUNT", "PROCTRAN"])

    def test_in_jcl_a_line_starting_slash_star_ends_the_data_and_is_not_a_comment(self):  # release review, 3 December 2026
        (self.legacy / "jcl").mkdir(exist_ok=True)
        (self.legacy / "jcl/TWO.jcl").write_text("//TWO JOB 'DB2',CLASS=A\n//SYSIN DD *\nCREATE TABLE FIRSTT (\n  A CHAR(1)\n);\n/*\n"
                                                 "//STEP2 EXEC PGM=X\n//SYSIN DD *\nCREATE TABLE SECONDT (\n  B CHAR(1)\n);\n/*\n")
        tables = contracts.db2_tables(self.legacy, {})
        self.assertIn("FIRSTT", tables)
        self.assertIn("SECONDT", tables)  # a /* comment would have hidden it
        self.assertIn("in JCL", tables["SECONDT"]["how"])

    def test_a_control_card_is_not_jcl_and_a_named_foreign_key_is_not_a_column(self):  # release review, 3 December 2026
        (self.legacy / "ctl").mkdir(exist_ok=True)
        (self.legacy / "ctl/DB2CREAT.ctl").write_text(
            "/* the category table\n   with a foreign key */\nCREATE TABLE CATG (\n  TRC_TYPE_CODE CHAR(2) NOT NULL,\n"
            "  PRIMARY KEY (TRC_TYPE_CODE),\n  FOREIGN KEY TRC_TYPE_CODE (TRC_TYPE_CODE) REFERENCES CARDDEMO.TRANSACTION_TYPE (TR_TYPE)\n);\n")
        table = contracts.db2_tables(self.legacy, {})["CATG"]
        self.assertNotIn("in JCL", table["how"])
        fields = {f["name"]: f for f in table["records"][0]["fields"]}
        self.assertEqual(list(fields), ["TRC_TYPE_CODE"])  # no column called FOREIGN
        self.assertEqual(fields["TRC_TYPE_CODE"]["key"], "primary")

    def test_each_sql_block_is_read_on_its_own(self):  # release review, 3 December 2026
        self.assertEqual(contracts.tables_named("SELECT EXTRACT(YEAR FROM OPEN_DATE) FROM ACCT"), {"ACCT"})
        (self.legacy / "src/cobol/TWOSQL.cbl").write_text(cobol(
            "IDENTIFICATION DIVISION.", "PROGRAM-ID. TWOSQL.", "DATA DIVISION.", "PROCEDURE DIVISION.",
            "    EXEC SQL SELECT A INTO :X FROM PROCTRAN END-EXEC.",
            "    EXEC SQL UPDATE PROCTRAN SET A = 1, ACCOUNT = :Y END-EXEC."))
        self.assertNotIn("ACCOUNT-TABLE", contracts.uses(self.legacy)["TWOSQL"])  # ACCOUNT is a column here

    def test_a_table_is_used_where_sql_names_a_table_not_a_column(self):  # P4-17 (#543)
        named = contracts.tables_named("SELECT ACCOUNT, PROCTRAN_NUMBER INTO :HV-X FROM BANKZ.PROCTRAN P, \"LOG\" L "
                                       "WHERE P.ACCOUNT = :ACCOUNT FOR UPDATE; UPDATE STAFF SET A = 1; "
                                       "DECLARE C1 CURSOR FOR SELECT X FROM T1 JOIN T2 ON T1.A = T2.A; INSERT INTO AUDIT (A) VALUES (1)")
        self.assertEqual(named, {"PROCTRAN", "LOG", "STAFF", "T1", "T2", "AUDIT"})
        (self.legacy / "src/cobol/COLUMN.cbl").write_text(cobol(
            "IDENTIFICATION DIVISION.", "PROGRAM-ID. COLUMN.", "DATA DIVISION.", "PROCEDURE DIVISION.",
            "    EXEC SQL SELECT ACCOUNT INTO :HV-ACCOUNT FROM PROCTRAN END-EXEC."))
        self.assertEqual(contracts.uses(self.legacy)["COLUMN"], {"PROCTRAN": "table"})  # the column ACCOUNT is not the table

    def test_a_table_defined_twice_is_cited_where_the_ddl_file_is(self):
        (self.legacy / "src/ddl").mkdir()
        (self.legacy / "src/ddl/PROCTRAN.sql").write_text("CREATE TABLE PROCTRAN (\n  PROCTRAN_NUMBER CHAR(8) NOT NULL,\n  PRIMARY KEY (PROCTRAN_NUMBER)\n);\n")
        table = contracts.db2_tables(self.legacy, {})["PROCTRAN"]
        self.assertEqual((table["file"], table["also_in"]), ("src/ddl/PROCTRAN.sql", [".setup/jcl/Db2-create.j2"]))
        self.assertEqual(table["records"][0]["fields"][0]["key"], "primary")
        self.assertIn("Also defined in: `.setup/jcl/Db2-create.j2`.", package.contract_md({**table, "copybook": "PROCTRAN"}))

    def test_a_unique_index_is_the_key_on_any_stack_and_a_primary_key_comes_first(self):
        ddl = "CREATE TABLE T (A INT, B INT, PRIMARY KEY (B));\nCREATE UNIQUE INDEX TX ON T (A);\nCREATE TABLE U (A INT);\nCREATE UNIQUE INDEX UX ON U (A DESC);\n"
        found = {c["copybook"]: c["records"][0]["fields"] for c in schema.tables(ddl, "x.sql", {})}
        self.assertEqual([f.get("key", "") for f in found["T"]], ["", "primary"])
        self.assertEqual(found["U"][0]["key"], "unique: UX")

    def test_types_written_two_ways_are_the_same(self):
        self.assertTrue(contracts._same("CHAR(02)", "CHAR(2)"))
        self.assertTrue(contracts._same("DECIMAL(11)", "DECIMAL(11, 0)"))
        self.assertFalse(contracts._same("DECIMAL(12, 2)", "DECIMAL(10, 2)"))


class Db2SpecsTest(SpecsTest):
    def test_a_capabilitys_program_using_a_table_gets_it_as_a_stored_record(self):
        legacy = self.folder.root / "claude" / "legacy" / "demo"
        (legacy / "app/jcl").mkdir(parents=True, exist_ok=True)
        (legacy / "app/jcl/DB2CRT.jcl").write_text(JCL)
        (legacy / "app/cpy/ACCDB2.cpy").write_text(DCLGEN)
        (legacy / "app/cbl/ACCTV00C.cbl").write_text(cobol(
            "IDENTIFICATION DIVISION.", "PROGRAM-ID. ACCTV00C.", "DATA DIVISION.", "WORKING-STORAGE SECTION.",
            "COPY CVACT01Y.", "    EXEC SQL INCLUDE ACCDB2 END-EXEC.", "PROCEDURE DIVISION.",
            "    EXEC CICS READ FILE('ACCTDAT') INTO(ACCOUNT-RECORD) RIDFLD(WS-ID) END-EXEC."))
        value = specs.run(self.folder, self.writer(written), STACK)
        view = next(s for s in value["full"] if s["function"] == "Accounts/View")
        roles = {b["copybook"]: b["role"] for b in view["contracts"]}
        self.assertEqual(roles.get("ACCOUNT"), "table")
        saved = self.folder.load(specs.CONTRACTS)["contracts"]["ACCOUNT"]
        self.assertEqual((saved["kind"], saved["host_variables"][0]["copybook"]), ("table", "ACCDB2"))


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite(Db2TablesTest(n) for n in vars(Db2TablesTest) if n.startswith("test_"))
    suite.addTests(Db2SpecsTest(n) for n in vars(Db2SpecsTest) if n.startswith("test_"))
    return suite
