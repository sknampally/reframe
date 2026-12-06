# Reframe specification: the code behind the review

A requirement or a rule is only as good as the code it comes from. The reviews cite the lines each rule rests on (#568). An
expert who checks a rule needs more than those lines: the whole program, where the rule sits in it, what else the program
does that no rule explains, and what the program connects to. These pages give them that, inside the report, built from
the snapshot with no model.

## 1. A page for every source file (RV-01)

`outputs/code/<path>.html`, one for each source file of the snapshot: every kind of AWS Transform's table of mainframe
sources (MP-01), the code around it a rule can cite (Java, JavaScript, HTML, templates and the like), and any other file a
rule cites. Data files, documents, binaries and files over 2 MB get no page.

Each page shows:

- **the file in full**, with line numbers; `#L12` or `#L12-L30` in the address marks those lines and scrolls to them;
- **an outline**: a COBOL program's divisions, sections and paragraphs, a job's steps with the program each runs, a
  mapset's maps, a copybook's records;
- **each COPY and EXEC SQL INCLUDE** linked to the copybook's own page;
- **the rules that cite it**, marked on the lines they cite and listed beside the code in source order, each with its
  decision, the requirements it backs, its lines, and a link back to its place in the review. The rules are the review's
  most reconciled set: the reconciliation's, with their evidence, when there is one; otherwise Claude's, each with the
  lines it cites. AWS Transform's rules name a program and give no lines, so a run without a reconciliation lists them
  on that program's page, apart;
- **what no rule explains**: for a COBOL program, how many of its PROCEDURE DIVISION's lines of code (without comments
  and blank lines) a rule cites, and a button that tints the ones none does;
- the commit the run read, when it read one. Nothing links to a code host (the owner's decision, 3 December 2026): a client's code comes as a ZIP, a folder or an S3 location, and these pages are the view of it.

`outputs/code/index.html` lists every file with its kind, length, rules and that coverage, to filter and sort (least
cited first finds the programs whose logic the review has not covered).

**From the reviews.** Every program name and every citation on the three reviews opens the file's page at its lines, and
each review's bar links the list. The pages are written again whenever a review is.

**Publishing.** The pages copy the whole source. `reframe publish` leaves them out unless asked with `--with-source`, and
without them the reviews' citations are plain text, with the quoted lines as the evidence. On GitHub Pages the confirmation says the site holds
the source. CardDemo is Apache-2.0 and its notice is in the copy, so its published reports include them; Bank-of-Z's
publish only numbers (the owner's decision), and a client's code is never published unless someone asks for it.

## 2. What each program connects to (RV-02)

Each page also says what the file connects to, read from the source with no model (`report/connects.py`). Every link
cites the line that shows it, and its other end opens that file's page.

| Link | From → to | Read from |
|---|---|---|
| starts | transaction → program | the CSD's DEFINE TRANSACTION or CICS resource-builder YAML (the design's flow reader); IMS's CREATE TRAN, or APPLCTN and TRANSACT (MP-09's reader) |
| runs | job → program | a step's `EXEC PGM=`, or `RUN PROGRAM(...)` under the Db2 TSO batch program; programs outside the snapshot (utilities) are left out |
| XCTL, LINK, returns to | program → program | EXEC CICS XCTL and LINK, and RETURN TRANSID to the transaction's program, the name resolved as the flow resolves it (a literal, a VALUE, MOVEs into it) |
| CALL | program → program | a COBOL CALL of a literal or of a variable resolved the same way; a routine outside the snapshot is named without a page |
| sends map | program → mapset | EXEC CICS SEND MAP and RECEIVE MAP, by their MAPSET |
| reads, writes, updates, deletes | program → file | EXEC CICS file commands' FILE or DATASET, a CICS file with its dataset from the CSD's DEFINE FILE; a batch `SELECT ... ASSIGN TO` and its OPEN mode, a DD name with its datasets from the DD statements of the job steps that run the program |
| uses | program → Db2 table | a host-variable copybook that declares the table, or SQL naming it (MP-10), citing the first SQL line that names it |
| copies | program → copybook | COPY and EXEC SQL INCLUDE |
| calls | web page → program | the page's calls through z/OS Connect (MP-09) |

The page shows them two ways:

- **a graph one step out each way**: who comes in (transactions, jobs, web pages, programs that transfer or call here) on
  the left, what the file uses (programs, mapsets, files, tables) on the right, at most twelve a side; copybooks are
  listed but not drawn, except on a copybook's own page;
- **lists grouped by kind** (Started by, Comes from, Calls, Screens, Files, Db2 tables, Copybooks, and for a job,
  copybook, mapset, table or CSD, who uses it), each with its datasets and the lines that show it.

A link found more than once is listed once, with every line. Each reader stands alone: one that fails on an unusual
codebase is named on the page and in the run's events, and the others still give their links. On CardDemo the readers
find 543 links in 2 seconds; on Bank-of-Z, 405, 7 of them IMS transactions, with every reader running.

## 3. AWS Transform's own analysis on the pages (RV-03)

The owner's point (2 December 2026): AWS Transform already analyses the code, so its findings belong on these pages
beside Reframe's. A run retrieves them with its results; Reframe reads them with no model and no AWS call
(`report/aws_analysis.py`):

| What | Where in the run |
|---|---|
| Its dependency graph, with lines | `outputs/aws/results/analyze_code_results.zip`: `dependencies_*.json` |
| Lines of code (effective, comment, blank) and cyclomatic complexity per file | the same zip: `assets_*.csv` |
| What the code names but the snapshot lacks | the same zip: `missing_*.csv` |
| How much of each program its rules cover, and the lines they do not | `outputs/aws/results/slicing_outputs.zip`: `json/<path>/stage8_statistics.json` |
| The business functions and data paths its catalog puts each program in | `outputs/catalog/`: `business_function.csv` and `app/data/program/*.js` |

**Its dependencies join Reframe's.** Each AWS Transform link is turned into a link between the same nodes Reframe's
readers use (a program by its file, a job by its path, a CICS file, a COBOL file by the DD its SELECT names, a Db2 table
without its schema), so a link both found is one entry, marked **both**; one only AWS Transform found is marked **AWS
Transform only**, and one only Reframe's readers found **Reframe only**. AWS Transform adds what Reframe's readers do
not read: a job's datasets with their types and GDG generations, utility steps, the Control-M and CA-7 schedule (which
job each task runs), control cards, PSBs and DBDs, system copybooks and routines, dynamic calls with the variable behind
them, and everything the code names that the snapshot does not hold (a dashed box, tagged *not in the snapshot*). Load
libraries, indexes, tablespaces and cursors are left out: they say nothing a reviewer needs.

**Its line numbers count from 0.** On CardDemo its `COPY COCOM01Y` in COTRN02C is at 70, which is line 71 of the file,
and READACCT's STEP05 at 31 is line 32. Reframe adds one, so both tools cite the same lines. It gives 0 for a line it
does not know (an SQL query's), which Reframe treats as no line.

**Its figures on each page:** lines of code, comments, blanks and complexity; how much of a program its rules cover,
beside Reframe's own figure, with a button that tints the lines its rules do not cover; the business functions and data
paths its catalog puts the program in. The index adds complexity and AWS Transform's coverage as columns (sortable by
complexity), and lists what the code names that the snapshot lacks.

On CardDemo (2 December 2026 run): AWS Transform gives 1,714 links and Reframe's readers 543. Across the COBOL programs'
pages, 522 entries are found by both, 144 by AWS Transform only and 3 by Reframe only. On Bank-of-Z, 646 and 405, every
reader running. A run without AWS Transform's results (a Claude-only run) shows Reframe's readers alone, unmarked.
