"""What each source file connects to (RV-02), read from the source with no model, each link citing the line that shows it.

Nodes are the things a mainframe system is made of: programs, CICS transactions, jobs, mapsets, files (a CICS file or a
batch DD name), Db2 tables, copybooks and web pages. Links are what the source says about them:

| Link       | From → to               | Read from                                                                  |
|------------|-------------------------|----------------------------------------------------------------------------|
| starts     | transaction → program   | the CSD's DEFINE TRANSACTION, or CICS resource-builder YAML (the flow's); IMS's CREATE TRAN or APPLCTN and TRANSACT (MP-09's) |
| runs       | job → program           | a step's `EXEC PGM=`, or `RUN PROGRAM(...)` under the Db2 TSO batch program |
| xctl, link | program → program       | EXEC CICS XCTL and LINK, the name resolved as the flow resolves it         |
| call       | program → program       | a COBOL CALL of a literal, or of a variable resolved the same way          |
| returns    | program → program       | EXEC CICS RETURN TRANSID, to the transaction's program                     |
| sends      | program → mapset        | EXEC CICS SEND MAP and RECEIVE MAP, by their MAPSET                        |
| reads, writes, updates, deletes | program → file | EXEC CICS file commands' FILE or DATASET (a CICS file, its dataset from the CSD's DEFINE FILE); a batch SELECT ... ASSIGN and its OPEN (a DD name, the program's own) |
| uses       | program → table         | a host-variable copybook that declares the table, or SQL naming it (MP-10) |
| copies     | program → copybook      | COPY and EXEC SQL INCLUDE                                                  |
| calls      | web page → program      | the page's calls through z/OS Connect (MP-09)                             |

A batch file's datasets come from the DD statements of the job steps that run the program.
A link found more than once is listed once on a page, with every line that shows it. Each reader stands alone: one
that fails on an unusual codebase is named in `skipped` and the others still give their links.
"""

from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Callable

from reframe.source import kinds

PROGRAM_KINDS = ("cobol", "assembler", "pli", "easytrieve", "natural", "rexx")
JCL_KINDS = ("jcl", "proc", "include")
NAME = r"[A-Z0-9#@$][A-Z0-9#@$-]*"
FILE_OPS = {"READ": "reads", "STARTBR": "reads", "READNEXT": "reads", "READPREV": "reads", "WRITE": "writes", "REWRITE": "updates", "DELETE": "deletes"}
OPEN_OPS = {"INPUT": "reads", "OUTPUT": "writes", "EXTEND": "writes", "I-O": "updates"}


class Graph:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.nodes: dict[str, dict[str, Any]] = {}
        self.links: list[dict[str, Any]] = []
        self.seen: set[tuple[str, str, str, str, str]] = set()
        self.skipped: list[str] = []
        self.parsed: list[Any] | None = None
        self.assign: dict[tuple[str, str], str] = {}  # (program, the file a SELECT names) -> its DD name
        self.sources: set[str] = set()  # who found links: "reframe", and "aws" when AWS Transform's dependencies were read
        self.index: tuple[dict[str, list[dict[str, Any]]], dict[str, list[dict[str, Any]]]] | None = None  # links by end, made once

    def rel(self, path: Path) -> str:
        return path.relative_to(self.root).as_posix()

    def node(self, kind: str, name: str, path: str | None = None, key: str | None = None, **extra: Any) -> str:
        key = key or f"{kind}:{name}"
        entry = self.nodes.setdefault(key, {"kind": kind, "name": name, "path": None})
        if path and not entry["path"]:
            entry["path"] = path
        for k, v in extra.items():
            if v:
                entry.setdefault(k, [])
                if v not in entry[k]:
                    entry[k].append(v)
        return key

    def link(self, kind: str, source: str, target: str, cite: str, by: str = "reframe", detail: str = "") -> None:
        mark = (kind, source, target, cite, by)
        if source != target and mark not in self.seen:
            self.seen.add(mark)
            self.sources.add(by)
            self.index = None
            self.links.append({"kind": kind, "from": source, "to": target, "cite": cite, "by": by, "detail": detail})


def _lines(path: Path) -> list[str]:
    return path.read_text(errors="replace").splitlines()


def _cobol_code(line: str) -> str:
    """A fixed-format COBOL line's code (columns 8 to 72), or nothing for a comment."""
    return "" if line[6:7] in ("*", "/") else line[7:72]


def read(root: Path, aws: dict[str, Any] | None = None) -> Graph:
    """Reframe's own readers, then AWS Transform's dependencies when the run has them (RV-03), in one graph."""
    g = Graph(root)
    programs: dict[str, str] = {}
    for kind in PROGRAM_KINDS:
        for p in kinds.files(root, kind):
            programs.setdefault(p.stem.upper(), g.rel(p))
    for name, path in programs.items():
        g.node("program", name, path)
    for p in kinds.files(root, "copybook") + kinds.files(root, "dclgen"):
        g.node("copybook", p.stem.upper(), g.rel(p))
    for p in kinds.files(root, "bms"):
        g.node("mapset", p.stem.upper(), g.rel(p))
    steps: dict[str, list[dict[str, Any]]] = defaultdict(list)  # program -> the job steps that run it, with their DDs
    for label, reader in (("job steps", lambda: _jobs(g, programs, steps)), ("transactions and CICS transfers", lambda: _flow(g, programs)),
                          ("CALLs", lambda: _calls(g, programs)), ("screens", lambda: _screens(g, programs)),
                          ("files", lambda: _files(g, programs, steps)), ("Db2 tables and copybooks", lambda: _data(g, programs)),
                          ("IMS transactions", lambda: _ims(g, programs)), ("web pages", lambda: _web(g))):
        _guard(g, label, reader)
    if aws and aws.get("dependencies"):
        _guard(g, "AWS Transform's dependencies", lambda: add_aws(g, aws["dependencies"]))
    return g


def _guard(g: Graph, label: str, reader: Callable[[], None]) -> None:
    try:
        reader()
    except Exception as error:  # noqa: BLE001 - one reader's failure must not cost the page its other links
        g.skipped.append(f"{label}: {type(error).__name__}: {error}"[:300])


def _jobs(g: Graph, programs: dict[str, str], steps: dict[str, list[dict[str, Any]]]) -> None:
    for kind in JCL_KINDS:
        for p in kinds.files(g.root, kind):
            rel, run = g.rel(p), None
            step: dict[str, Any] | None = None
            dds: dict[str, tuple[str, str]] = {}
            dd: str | None = None
            job = g.node("job", rel, rel)
            for n, line in enumerate(_lines(p), 1):
                upper = line.upper()
                if upper.startswith("//*"):
                    continue
                if m := re.match(rf"//({NAME})?\s+EXEC\s+(?:PGM=({NAME}))?", upper):
                    dds, dd = {}, None
                    step = {"step": m[1] or "", "line": n, "dds": dds}
                    run = m[2]
                    if run and run in programs:
                        g.link("runs", job, g.node("program", run), f"{rel}:{n}")
                        steps[run].append(step)
                    continue
                if step is not None and (m := re.search(rf"\bRUN\s+PROGRAM\s*\(\s*({NAME})\s*\)", upper)) and m[1] in programs:
                    g.link("runs", job, g.node("program", m[1]), f"{rel}:{n}")
                    steps[m[1]].append(step)
                if m := re.match(rf"//({NAME})\s+DD\b", upper):
                    dd = m[1]
                elif not re.match(r"//\s", upper):
                    dd = None  # in-stream data or another statement: a DSN here is not the DD's
                if step is not None and dd and dd not in dds and (m := re.search(r"\bDSN(?:AME)?=([A-Z0-9#@$.&()+-]+)", upper)):
                    dds[dd] = (m[1].rstrip(","), f"{rel}:{n}")


def _flow(g: Graph, programs: dict[str, str]) -> None:
    from reframe.design import flow
    found = flow.flow(g.root, {})
    for t in found["transactions"]:
        cite = t["lines"][0]
        tran = g.node("transaction", t["transaction"], cite.rsplit(":", 1)[0])
        g.link("starts", tran, g.node("program", t["program"], programs.get(t["program"])), cite)
    for link in found["links"]:
        if link["kind"] in ("xctl", "link", "return") and link["to"] != flow.CALLER:
            mine = [c for c in link["lines"] if c.rsplit(":", 1)[0] == programs.get(link["from"])]
            g.link("returns" if link["kind"] == "return" else link["kind"], g.node("program", link["from"]),
                   g.node("program", link["to"], programs.get(link["to"])), (mine or link["lines"])[-1])


def _programs(g: Graph, programs: dict[str, str]) -> list[Any]:
    """The COBOL programs, read once as the flow reads them (constants, VALUE tables, paragraphs)."""
    from reframe.design import flow
    if g.parsed is None:
        books = flow._copybooks(g.root)
        g.parsed = [flow.read_program(g.root / path, g.root, books) for path in programs.values() if kinds.kind_of(g.root / path) == "cobol"]
    return g.parsed


def _calls(g: Graph, programs: dict[str, str]) -> None:
    from reframe.design import flow
    for prog in _programs(g, programs):
        for n, line in enumerate(_lines(g.root / prog.file), 1):
            for m in re.finditer(r"\bCALL\s+('[^']+'|\"[^\"]+\"|[A-Z0-9][A-Z0-9-]*)", _cobol_code(line), re.I):
                for v in flow.resolve(prog, m[1]):
                    target = v["value"].strip().upper()
                    if re.fullmatch(NAME, target):
                        g.link("call", g.node("program", prog.name), g.node("program", target, programs.get(target)), f"{prog.file}:{n}")


def _screens(g: Graph, programs: dict[str, str]) -> None:
    from reframe.design import flow
    for prog in _programs(g, programs):
        for keyword in ("SEND", "RECEIVE"):
            for line, block in flow.statements_with(prog, keyword):
                expr = flow.option(block, "MAPSET") or flow.option(block, "MAP")
                if not expr:
                    continue
                for v in flow.resolve(prog, expr):
                    name = v["value"].strip().upper()
                    if re.fullmatch(NAME, name):
                        g.link("sends", g.node("program", prog.name), g.node("mapset", name), f"{prog.file}:{line}")


def _files(g: Graph, programs: dict[str, str], steps: dict[str, list[dict[str, Any]]]) -> None:
    from reframe.design import flow
    defined: dict[str, tuple[str, str]] = {}  # a CICS file -> (its dataset, the line that defines it)
    for p in kinds.files(g.root, "csd"):
        text = p.read_text(errors="replace")
        for m in re.finditer(r"DEFINE\s+FILE\(\s*([A-Z0-9#@$]+)\s*\)(.*?)(?=\bDEFINE\b|\Z)", text, re.S | re.I):
            named = re.search(r"\bDSNAME\(\s*([A-Z0-9#@$.]+)\s*\)", m[2], re.I)
            defined[m[1].upper()] = (named[1].upper() if named else "", f"{g.rel(p)}:{text[:m.start()].count(chr(10)) + 1}")
    for prog in _programs(g, programs):
        me = g.node("program", prog.name)
        for command, op in FILE_OPS.items():
            for line, block in flow.statements_with(prog, command):
                expr = flow.option(block, "FILE") or flow.option(block, "DATASET")
                for v in flow.resolve(prog, expr) if expr else []:
                    name = v["value"].strip().upper()
                    if re.fullmatch(NAME, name):
                        dsn, where = defined.get(name, ("", ""))
                        g.link(op, me, g.node("file", name, where.rsplit(":", 1)[0] if where else None, dataset=dsn, defined=where), f"{prog.file}:{line}")
        # batch: SELECT <file> ASSIGN TO <dd>, then OPEN <mode> <file>
        lines = _lines(g.root / prog.file)
        code = [_cobol_code(line).upper() for line in lines]
        assign: dict[str, tuple[str, int]] = {}
        for n, text in enumerate(code, 1):
            select = re.search(rf"\bSELECT\s+(?:OPTIONAL\s+)?({NAME})\b", text)
            if select:
                rest = " ".join(code[n - 1:n + 2])
                to = re.search(rf"\bASSIGN\s+(?:TO\s+)?['\"]?({NAME})", rest[rest.find(select[1]):])
                if to:  # UT-S-INFILE and the like name the DD after their device prefix
                    assign[select[1]] = (re.sub(r"^(?:UT|DA|UR)-[A-Z]-", "", to[1]), n)
                    g.assign[(prog.name, select[1])] = assign[select[1]][0]
        for n, text in enumerate(code, 1):
            if not re.search(r"\bOPEN\b", text):
                continue
            statement, j = text, n  # an OPEN may go on over the next lines, to its period
            while "." not in statement and j < len(code) and j - n < 8:
                statement, j = statement + " " + code[j], j + 1
            for opened in re.finditer(r"\bOPEN\s+((?:(?:INPUT|OUTPUT|I-O|EXTEND)\s+(?:[A-Z0-9][A-Z0-9-]*\s*)+)+)", statement):
                mode = None
                for word in opened[1].split():
                    if word in OPEN_OPS:
                        mode = OPEN_OPS[word]
                    elif word in assign and mode:
                        ddname = assign[word][0]
                        # a DD name is the program's own: two programs' INFILE are different files
                        found = [s["dds"][ddname] for s in steps.get(prog.name, []) if ddname in s["dds"]]
                        key = f"dd:{prog.name}:{ddname}"
                        node = g.node("dd", ddname, found[0][1].rsplit(":", 1)[0] if found else None, key=key)
                        for dsn, where in found:
                            g.node("dd", ddname, key=key, dataset=dsn, defined=where)
                        g.link(mode, me, node, f"{prog.file}:{n}")


def _data(g: Graph, programs: dict[str, str]) -> None:
    from reframe.design import contracts
    tables = contracts.db2_tables(g.root, {})
    keys = contracts.table_keys(g.root)
    by_key = {key: table for table, key in keys.items()}
    for table, found in tables.items():
        fields = found["records"][0]["fields"] if found.get("records") else []
        g.node("table", table, found["file"], defined=f"{found['file']}:{fields[0]['line']}" if fields and fields[0].get("line") else "")
    for program, used in contracts.uses(g.root).items():
        path = programs.get(program)
        if not path:
            continue
        lines = _lines(g.root / path)
        sql, inside = [], False  # the lines of EXEC SQL blocks
        for i, line in enumerate(lines, 1):
            code = _cobol_code(line).upper()
            inside = inside or "EXEC SQL" in code
            if inside:
                sql.append((i, code))
            if "END-EXEC" in code:
                inside = False
        me = g.node("program", program)
        for name, role in used.items():
            if role == "table":
                table = by_key.get(name, name)
                n = next((i for i, code in sql if re.search(rf"(?<![\w-]){re.escape(table)}(?![\w-])", code) and "INCLUDE" not in code), None)
                g.link("uses", me, g.node("table", table), f"{path}:{n}" if n else path)
            else:
                n = next((i for i, line in enumerate(lines, 1) if re.search(rf"\b(?:COPY|INCLUDE)\s+['\"]?{re.escape(name)}\b", _cobol_code(line), re.I)), None)
                g.link("copies", me, g.node("copybook", name), f"{path}:{n}" if n else path)


def _ims(g: Graph, programs: dict[str, str]) -> None:
    from reframe.design import web
    for tran, (program, cite) in web.ims_programs(g.root).items():
        g.link("starts", g.node("transaction", tran, cite.rsplit(":", 1)[0], key=f"ims:{tran}"), g.node("program", program, programs.get(program)), cite)


def _web(g: Graph) -> None:
    from reframe.design import web
    pages = web.pages(g.root)
    if not pages:
        return
    for page, found in web.calls(g.root, pages).items():
        me = g.node("page", page, page)
        for c in found["calls"]:
            if c.get("program"):
                g.link("calls", me, g.node("program", c["program"].upper()), c["lines"][0] if c.get("lines") else page)


# ---- AWS Transform's dependencies (RV-03) -----------------------------------------------------------------------------

# AWS Transform's words for a dependency -> Reframe's verb; None leaves the part out (it says nothing a reviewer needs)
AWS_VERB: dict[str, str | None] = {
    "Copy": "copies", "Copy Replacing": "copies", "Include SQL": "copies", "Macro call": "copies",
    "Exec program": "runs", "Run DSN program": "runs", "Exec JCL": "runs", "Start program": "starts", "Default start program": "starts",
    "Exec CICS program": "transfers", "Call": "call", "Exec CICS Return transaction": "returns", "Exec CICS map": "sends",
    "Exec CICS Read dataset": "reads", "Exec CICS Read file": "reads", "Exec CICS Startbr dataset": "reads", "Exec CICS Readnext dataset": "reads",
    "Exec CICS Readprev dataset": "reads", "Exec CICS Write dataset": "writes", "Exec CICS Rewrite dataset": "updates", "Exec CICS Rewrite file": "updates",
    "Exec CICS Delete dataset": "deletes", "Read file": "reads", "Write file": "writes", "Rewrite file": "updates", "Read Dataset": "reads",
    "Write Dataset": "writes", "Read Write Dataset": "updates", "Define DATASET": "defines", "Select query": "reads", "Insert query": "writes",
    "Update query": "updates", "Delete/Drop query": "deletes", "Alter query": "updates", "Declare query": "declares", "Fk reference": "refers to",
    "Assignment clause": "assigns", "Control card": "control card", "Program Specification Block": "uses PSB", "Database Description": "uses DBD",
    "Define TRANSACTION": "defines", "Define CICS_FILE": "defines", "Define SCHEDULED_TASK": "schedules", "Exec Next Scheduled Task": "then",
    "IMS message invocation": "IMS call", "FTP put": "sends by FTP", "Define [SQL]TABLE": "defines",
    "Exec CICS Endbr dataset": None, "Open file": None, "Close file": None, "GDG increment": None, "GDG latest": None, "Resolved Symbol": None,
    "[Dynamic] Call": None, "File declaration assignement": None, "PDS use": None, "Related dataset": None, "Create in query": None,
}
DATASET_TYPES = ("DATASET", "PS", "GDG BASE", "INIT", "FTP Dataset", "dat", "txt")


def _aws_lines(value: Any) -> list[int]:
    """AWS Transform's lineNo: "610;610", "[521 540]", ";[71 109]" or "0" -> the lines, counted from 1, in order.

    AWS Transform counts lines from 0 (checked on CardDemo, 2 December 2026: its COPY COCOM01Y in COTRN02C at 70 is line 71
    of the file, its STEP05 in READACCT at 31 is line 32), so each is one more here. It gives 0 for a line it does not know
    (an SQL query's), so 0 is no line."""
    return sorted({int(n) + 1 for n in re.findall(r"\d+", str(value or "")) if int(n) > 0})


def _aws_verbs(text: str) -> list[str]:
    out = []
    for part in (p.strip() for p in str(text or "").split(";")):
        if not part:
            continue
        verb = AWS_VERB.get(part, part.lower()) if not part.startswith("Define [SQL]") or part == "Define [SQL]TABLE" else None
        if verb and verb not in out:
            out.append(verb)
    return out


def _aws_file_node(g: Graph, path: str, name: str) -> str:
    """The node of a file in the snapshot, as Reframe's readers key it."""
    stem = Path(path).stem.upper()
    kind = kinds.kind_of(g.root / path) if (g.root / path).is_file() else None
    if kind in PROGRAM_KINDS:
        return g.node("program", stem, path)
    if kind in JCL_KINDS:
        return g.node("job", path, path)
    if kind in ("copybook", "dclgen", "macro", "pli-copybook"):
        return g.node("copybook", stem, path)
    if kind == "bms":
        return g.node("mapset", stem, path)
    return g.node("source", Path(path).name, path, key=f"src:{path}")


def _aws_node(g: Graph, entry: dict[str, Any], verb: list[str], program: str | None) -> str | None:
    """A dependency's end as a node: a file of the snapshot by its path, or by what AWS Transform says it is."""
    kind, name, path = str(entry.get("type") or ""), str(entry.get("name") or ""), str(entry.get("path") or "")
    missing = kind.startswith("Missing")
    base = kind.removeprefix("Missing").strip(" []") if missing else kind
    if path and not path.startswith(("Global:", "scripts/markers/")) and path != "-" and (g.root / path).is_file() and base not in DATASET_TYPES:
        if "assigns" in verb and program:  # a SELECT assigned to a file of the snapshot, by its DD name
            return g.node("dd", name.upper(), path, key=f"dd:{program}:{Path(name).stem.upper()}")
        return _aws_file_node(g, path, name)
    if base == "TRANSACTION":
        return g.node("transaction", name.upper())
    if base == "CICS_FILE":
        return g.node("file", name.upper())
    if base == "SCHEDULED_TASK":
        return g.node("task", name)
    if base == "FILE_DEFINITION" and program:
        dd = g.assign.get((program, name.upper()))
        return g.node("dd", dd, key=f"dd:{program}:{dd}") if dd else g.node("fd", name.upper(), key=f"fd:{program}:{name.upper()}")
    if "assigns" in verb and program:
        return g.node("dd", name.upper(), key=f"dd:{program}:{name.upper()}", missing="the snapshot" if missing else "")
    if base == "[SQL]TABLE":
        return g.node("table", name.split(".")[-1].upper())
    if base.startswith("[SQL]") or base == "PDS":
        return None
    if base.endswith("DATASET") or base in DATASET_TYPES or base in ("Dataset", "Dataset, PDS"):
        return g.node("dataset", name, key=f"dataset:{name}", type=base, missing="the snapshot" if missing else "")
    if base == "Dynamic Call Value":
        return g.node("dynamic", name, key=f"dynamic:{name}")
    other = ("copybook" if "copies" in verb else "program" if set(verb) & {"call", "runs", "transfers", "starts"} else "source")
    stem = Path(name).stem.upper() if other != "source" else name
    return g.node(other, stem, key=f"{other}:{stem}", outside="the snapshot" if missing else "the system" if base == "System" else "")


def add_aws(g: Graph, dependencies: list[dict[str, Any]]) -> None:
    """AWS Transform's dependency graph, each link with its lines in the file it comes from, beside Reframe's."""
    for entry in dependencies:
        if not isinstance(entry, dict):
            continue
        path, etype = str(entry.get("path") or ""), str(entry.get("type") or "")
        file_based = bool(path) and not path.startswith(("Global:", "scripts/markers/")) and (g.root / path).is_file()
        if file_based:
            source = _aws_file_node(g, path, str(entry.get("name") or ""))
        elif etype == "TRANSACTION":
            source = g.node("transaction", str(entry.get("name") or "").upper())
        elif etype == "CICS_FILE":
            source = g.node("file", str(entry.get("name") or "").upper())
        elif etype == "SCHEDULED_TASK":
            source = g.node("task", str(entry.get("name") or ""))
        else:
            continue
        program = g.nodes[source]["name"] if source.startswith("program:") else None
        for dep in entry.get("dependencies") or []:
            if not isinstance(dep, dict):
                continue
            words = str(dep.get("dependencyType") or "")
            props: dict[str, Any] = dep["properties"] if isinstance(dep.get("properties"), dict) else {}
            if etype == "CICS_FILE" and "Related dataset" in words:  # the dataset behind a CICS file
                g.node("file", g.nodes[source]["name"], dataset=str(dep.get("name") or ""))
                continue
            verbs = _aws_verbs(words)
            if not verbs:
                continue
            target = _aws_node(g, dep, verbs, program)
            if not target:
                continue
            if etype in ("CONTROLM", "CA7") and "schedules" in verbs:
                g.node("task", g.nodes[target]["name"], path)
            if source.startswith("job:") and props.get("JCL.ddnameToDataset") and target.startswith("program:"):
                for pair in str(props["JCL.ddnameToDataset"]).split(";"):  # STEP.DD=DSN: the datasets of the step's DDs
                    if "=" in pair and "." in pair.split("=")[0]:
                        dd, dsn = pair.split("=", 1)[0].split(".")[-1].upper(), pair.split("=", 1)[1]
                        g.node("dd", dd, key=f"dd:{g.nodes[target]['name']}:{dd}", dataset=dsn)
            dynamic = "[Dynamic] Call" in words
            detail = "dynamic, through " + str(props["variableName"]) if dynamic and props.get("variableName") else "dynamic" if dynamic else ""
            if props.get("JCL.gdgOperation"):
                detail = (detail + "; " if detail else "") + "generation " + str(props["JCL.gdgOperation"])
            lines = _aws_lines(props.get("lineNo")) if file_based else []
            for verb in verbs:
                for cite in [f"{path}:{n}" for n in lines] or [""]:
                    g.link(verb, source, target, cite, by="aws", detail=detail)


# ---- a file's links -----------------------------------------------------------------------------------------------------

FILE_TYPES = ("file", "dd", "fd", "dataset")


def link_class(verb: str, other: str) -> str:
    """What a link is about, to group it on the page and to match AWS Transform's links with Reframe's."""
    if verb in ("starts", "runs") or (verb == "calls" and other == "page"):
        return "start"
    if verb in ("xctl", "link", "transfers", "returns", "call"):
        return "transfer"
    if verb == "sends":
        return "screen"
    if verb == "copies":
        return "copy"
    if other == "table":
        return "table"
    if other in FILE_TYPES:
        return "file"
    if verb in ("schedules", "then"):
        return "schedule"
    if verb in ("control card", "uses PSB", "uses DBD"):
        return "control"
    if verb in ("defines", "assigns", "declares", "refers to"):
        return "define"
    return "other"


def nodes_of(g: Graph, rel: str, kind: str | None, lines: list[str]) -> list[str]:
    """The nodes a file is: a program, a job, a mapset, a copybook, the tables it defines, the transactions and files a
    CSD defines in it, a web page, the scheduled tasks a scheduler file defines, and the file itself as AWS Transform names it."""
    stem = Path(rel).stem.upper()
    mine = [key for key, n in g.nodes.items() if n["path"] == rel and (n["kind"] in ("table", "transaction", "page", "job", "task") or (n["kind"] == "file" and kind == "csd"))]
    if kind in PROGRAM_KINDS and (g.nodes.get(f"program:{stem}") or {}).get("path") in (rel, None):
        mine.append(f"program:{stem}")  # two programs of one name: the links are the first one's, so the other shows none
    elif kind in ("copybook", "dclgen"):
        mine.append(f"copybook:{stem}")
    elif kind == "bms":
        mine.append(f"mapset:{stem}")
        for line in lines:
            if m := re.match(rf"({NAME})\s+DFHMSD\b", line.upper()):
                mine.append(f"mapset:{m[1]}")
    mine.append(f"src:{rel}")
    return list(dict.fromkeys(k for k in mine if k in g.nodes or k.startswith("program:")))


def context(g: Graph, rel: str, kind: str | None, lines: list[str], paged: set[str] | None = None) -> dict[str, Any]:
    """A file's links in and out: one entry per other end and kind of link, with the verbs, every line that shows it,
    and who found it (Reframe's readers, AWS Transform's dependencies, or both). With `paged`, the files that have a page:
    an end whose file has none keeps its name and loses its link, so a page never links to a page that does not exist."""
    mine = set(nodes_of(g, rel, kind, lines))
    if g.index is None:  # once per graph, not once per file
        outgoing: dict[str, list[dict[str, Any]]] = defaultdict(list)
        incoming: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for x in g.links:
            outgoing[x["from"]].append(x)
            incoming[x["to"]].append(x)
        g.index = (dict(outgoing), dict(incoming))
    outgoing, incoming = g.index

    def ends(pairs: list[tuple[dict[str, Any], str]]) -> list[dict[str, Any]]:
        grouped: dict[tuple[str, str], dict[str, Any]] = {}
        for link, key in pairs:
            n = g.nodes.get(key) or {"kind": key.split(":", 1)[0], "name": key.split(":", 1)[-1], "path": None}
            cls = link_class(link["kind"], n["kind"])
            path = n.get("path") if paged is None or n.get("path") in paged else None
            entry = grouped.setdefault((cls, key), {"cls": cls, "verbs": [], "cites": [], "by": [], "details": [], "type": n["kind"], "name": n["name"],
                                                    "path": path, **{k: n[k] for k in ("dataset", "defined", "missing", "outside") if n.get(k)}})
            for field, value in (("verbs", link["kind"]), ("cites", link["cite"]), ("by", link.get("by", "reframe")), ("details", link.get("detail"))):
                if value and value not in entry[field]:
                    entry[field].append(value)
        return list(grouped.values())

    out = [x for key in mine for x in outgoing.get(key, []) if x["to"] not in mine]
    into = [x for key in mine for x in incoming.get(key, []) if x["from"] not in mine]
    return {"out": ends([(x, x["to"]) for x in out]), "in": ends([(x, x["from"]) for x in into]), "sources": sorted(g.sources)}
