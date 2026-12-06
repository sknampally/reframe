"""The source behind the reviews (RV-01): a page for every source file of the snapshot, with the rules marked on it.

outputs/code/<path>.html shows a file in full, with line numbers, an outline (a COBOL program's divisions, sections and
paragraphs, a job's steps, a mapset's maps), each COPY linked to its copybook's page, and every rule that cites the file
marked on the lines it cites. A side list gives the rules in source order, each linked to the lines and back to its place
in the review. A program's page says how many of its PROCEDURE DIVISION's lines of code any rule cites, and can mark
the lines no rule explains. outputs/code/index.html lists the files with their rules and that coverage.

The rules are the review's most reconciled set: the reconciliation's, with their evidence, when there is one; otherwise
Claude's rules, each with the lines it cites, and AWS Transform's, which name a program but give no lines, listed on
that program's page. Every page is built from the snapshot with no model. The reviews link each program and citation
here (`source.code` in their data). `reframe publish` leaves the pages out unless asked with --with-source: they copy
the whole source.

Each page also shows what the file connects to (RV-02, `connects.py`): what starts a program, what it calls and what
calls it, its screens, files, Db2 tables and copybooks, and for a job, copybook, mapset or table, who uses it; each link
cites its line, and a graph draws them one step out each way.

When the run has AWS Transform's results, its own analysis is on the pages too (RV-03, `aws_analysis.py`): its
dependency graph joins Reframe's readers (each link says who found it: both, AWS Transform only or Reframe only), and a
page shows the file's lines of code and complexity, how much of a program AWS Transform's rules cover with the lines
they do not, and the business functions its catalog puts the program in. The index lists what the code names but the
snapshot lacks.
"""

from __future__ import annotations

import html
import json
import re
import tempfile
import zipfile
from contextlib import contextmanager
from pathlib import Path, PurePosixPath
from typing import Any, Iterator

from reframe.core.runfolder import RunFolder
from reframe.source import kinds

FOLDER = "outputs/code"
MAX_BYTES = 2_000_000
# Files that are not mainframe source by AWS Transform's table but are code a rule can cite (a web front end, a template)
CODE_EXT = {".java": "Java", ".js": "JavaScript", ".mjs": "JavaScript", ".ts": "TypeScript", ".jsx": "JavaScript", ".tsx": "TypeScript",
            ".html": "HTML", ".htm": "HTML", ".css": "CSS", ".py": "Python", ".cs": "C#", ".vb": "Visual Basic", ".j2": "Jinja template",
            ".sh": "Shell", ".groovy": "Groovy", ".kt": "Kotlin", ".go": "Go", ".rb": "Ruby", ".php": "PHP", ".xml": "XML", ".yaml": "YAML",
            ".yml": "YAML", ".controlm": "Control-M schedule", ".properties": "Properties", ".json": "JSON", ".aspx": "ASP.NET", ".cshtml": "Razor", ".jsp": "JSP", ".sql": "SQL"}
CITE = re.compile(r"^(?P<path>.+?):(?P<start>\d+)(?:-(?P<end>\d+))?$")
# Where each review is, from the code folder: as Reframe writes them in a run, and as `reframe publish` copies them
REVIEWS_LOCAL = {"reconciled": "../reconcile/index.html", "claude": "../claude/report/index.html", "aws": "../report/index.html"}
REVIEWS_PUBLISHED = {"reconciled": "../reconciled/index.html", "claude": "../claude/index.html", "aws": "../aws/index.html"}
DECISION = {"agreed": "Agreed by both tools", "merged": "Merged from both tools", "aws": "AWS Transform was right", "claude": "Claude's plugin was right",
            "rewritten": "Rewritten from the code", "kept": "Kept: the code supports it", "rejected": "Rejected", "needs_sme": "Waiting for an SME"}


@contextmanager
def source_tree(folder: RunFolder) -> Iterator[Path | None]:
    """The snapshot as files: Claude's read-only copy when the run has one, else the archive unpacked for the build."""
    from reframe.claude.workspace import paths
    legacy = paths(folder)["legacy"]
    if legacy.is_dir() and any(legacy.iterdir()):
        yield legacy
        return
    snapshot = folder.load("snapshot.json") or {}
    archive = folder.path(str(snapshot.get("archive") or "source/archive.zip"))
    if not archive.is_file():
        yield None
        return
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(scratch) / "tree"
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                target = (root / info.filename).resolve()
                if info.is_dir() or not target.is_relative_to(root.resolve()) or info.file_size > MAX_BYTES:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(z.read(info))
        yield root


def kind_name(path: Path) -> str | None:
    """What a file is, in words; None for a file that gets no page (data, documents, images, binaries)."""
    kind = kinds.kind_of(path)
    if kind:
        return kinds.AWS_NAMES.get(kind, kind)
    return CODE_EXT.get(path.suffix.lower())


def read_text(path: Path) -> list[str] | None:
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if len(data) > MAX_BYTES or b"\0" in data[:8192]:
        return None
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n").split("\n")[:-1 if data.endswith((b"\n", b"\r")) else None]


def _fixed(line: str) -> tuple[bool, str]:
    """A fixed-format COBOL line: whether it is a comment, and its text from column 8 to 72."""
    return line[6:7] in ("*", "/"), line[7:72]


def outline(kind: str | None, lines: list[str]) -> list[dict[str, Any]]:
    """The places to jump to: divisions, sections and paragraphs; a job's steps; a mapset's maps; a copybook's records."""
    found: list[dict[str, Any]] = []
    procedure = False
    for n, line in enumerate(lines, 1):
        if kind == "cobol":
            comment, text = _fixed(line)
            if comment or not text.strip():
                continue
            upper = text.upper()
            if m := re.match(r"\s*([A-Z][A-Z0-9-]*)\s+DIVISION\b", upper):
                procedure = m[1] == "PROCEDURE"
                found.append({"line": n, "name": f"{m[1]} DIVISION", "level": 0})
            elif m := re.match(r"([A-Z0-9][A-Z0-9-]*)\s+SECTION\s*\.", upper):
                found.append({"line": n, "name": m[1], "level": 1})
            elif procedure and not text.startswith(" ") and (m := re.match(r"([A-Z0-9][A-Z0-9-]*)\s*\.\s*$", upper.rstrip())):
                found.append({"line": n, "name": m[1], "level": 2})
        elif kind in ("jcl", "proc", "include"):
            if m := re.match(r"//([A-Z0-9#@$]+)\s+(JOB|PROC|EXEC)\b\s*(?:PGM=|PROC=)?([A-Z0-9#@$.]*)", line.upper()):
                found.append({"line": n, "name": m[1] + (f" ({m[3]})" if m[2] == "EXEC" and m[3] else f" {m[2]}" if m[2] != "EXEC" else ""),
                              "level": 0 if m[2] in ("JOB", "PROC") else 1})
        elif kind == "bms":
            if m := re.match(r"([A-Z0-9#@$]+)\s+DFHM(SD|DI)\b", line.upper()):
                found.append({"line": n, "name": m[1] + (" (mapset)" if m[2] == "SD" else " (map)"), "level": 0 if m[2] == "SD" else 1})
        elif kind == "copybook":
            comment, text = _fixed(line)
            if not comment and (m := re.match(r"\s*01\s+([A-Z0-9][A-Z0-9-]*)", text.upper())):
                found.append({"line": n, "name": m[1], "level": 0})
    return found


COPY = re.compile(r"\bCOPY\s+['\"]?([A-Z0-9#@$][A-Z0-9#@$-]*)|\bEXEC\s+SQL\s+INCLUDE\s+([A-Z0-9#@$][A-Z0-9#@$-]*)", re.I)


def copies(kind: str | None, lines: list[str], books: dict[str, str]) -> list[dict[str, Any]]:
    """Each COPY or EXEC SQL INCLUDE of a copybook the snapshot holds, with the line and the copybook's path."""
    if kind not in ("cobol", "copybook"):
        return []
    found = []
    for n, line in enumerate(lines, 1):
        comment, text = _fixed(line)
        if comment:
            continue
        for m in COPY.finditer(text):
            name = (m[1] or m[2]).upper()
            if name in books and name not in ("SQLCA", "SQLDA"):
                found.append({"line": n, "name": name, "path": books[name]})
    return found


def code_lines(kind: str | None, lines: list[str]) -> list[int]:
    """The lines that do something: a COBOL program's PROCEDURE DIVISION without comments or blanks; elsewhere every
    line that is not blank or a comment."""
    out = []
    procedure = False
    for n, line in enumerate(lines, 1):
        if kind == "cobol":
            comment, text = _fixed(line)
            if comment or not text.strip():
                continue
            if re.match(r"\s*([A-Z][A-Z0-9-]*)\s+DIVISION\b", text.upper()):
                procedure = text.upper().split()[0] == "PROCEDURE"
                continue
            if procedure:
                out.append(n)
        elif line.strip() and not (kind in ("jcl", "proc", "include") and line.startswith("//*")):
            out.append(n)
    return out


def _cites(values: list[str]) -> list[tuple[str, int, int]]:
    out = []
    for value in values:
        m = CITE.match(str(value).strip())
        if m:
            start = int(m["start"])
            out.append((m["path"], start, max(start, int(m["end"] or start))))
    return out


def rules(folder: RunFolder, reconciled_page: bool | None = None) -> tuple[dict[str, list[dict[str, Any]]], dict[str, list[dict[str, Any]]], str]:
    """The rules to mark: by cited file, the rules that cite lines; by program, rules that name a program and no lines;
    and which review they come from."""
    from reframe.report import build, reconciled
    from reframe.report.compare import _links
    state = folder.state
    by_file: dict[str, list[dict[str, Any]]] = {}
    by_program: dict[str, list[dict[str, Any]]] = {}

    def add(data: dict[str, Any], review: str, cited: Any) -> None:
        links = _links(data, "")
        for r in data["rules"]:
            if r.get("disposition") not in (None, "", "captured"):
                continue
            entry = {"key": r["key"], "id": r.get("id") if review != "aws" else "", "name": r.get("name", ""), "text": str(r.get("text", ""))[:600],
                     "program": r.get("program", ""), "requirements": r.get("requirements") or [], "review": review, "hash": links.get(r["key"], ""),
                     "decision": DECISION.get(r.get("decision", ""), ""), "confidence": r.get("confidence", "")}
            ranges = _cites(cited(r))
            if not ranges:
                if r.get("program"):
                    by_program.setdefault(str(r["program"]).upper(), []).append(entry)
                continue
            for path in dict.fromkeys(p for p, _, _ in ranges):
                by_file.setdefault(path, []).append({**entry, "ranges": [[s, e] for p, s, e in ranges if p == path]})

    # the reconciliation's rules once its rules are written (before its page); a published copy says whether it has the page
    if folder.exists("outputs/reconcile/rules.json") and reconciled_page is not False:
        add(reconciled.collect_reconciled(folder), "reconciled", lambda r: r.get("evidence") or [])
        return by_file, {}, "reconciled"
    which = ""
    if folder.exists("outputs/claude/model.json") and folder.exists("outputs/claude/requirements.json"):
        add(build.collect_claude(folder), "claude", lambda r: [r["source"]] if r.get("source") else [])
        which = "claude"
    if state.get("tools") != "claude" and folder.exists("outputs/requirements"):
        add(build.collect(folder), "aws", lambda r: [])
        which = which or "aws"
    return by_file, by_program, which


def pages(folder: RunFolder, reviews: dict[str, str], reconciled_page: bool | None = None) -> dict[str, str]:
    """Every page of the code folder, by its path inside it: index.html and <source path>.html. `reconciled_page` is
    whether the reviews beside the pages include the reconciled one (a published copy may not)."""
    snapshot = folder.load("snapshot.json") or {}
    by_file, by_program, which = rules(folder, reconciled_page)
    out: dict[str, str] = {}
    listed = []
    with source_tree(folder) as root:
        if root is None:
            return {}
        from reframe.report import aws_analysis, connects
        aws = aws_analysis.load(folder) or {}  # RV-03: AWS Transform's own analysis, when the run has it
        graph = connects.read(root, aws)  # RV-02: what each file connects to
        graph.skipped += aws.get("skipped") or []
        if graph.skipped:
            folder.event("code_links_skipped", readers="; ".join(graph.skipped))
        files: dict[str, tuple[str, list[str], str | None]] = {}
        for path in sorted(p for p in root.rglob("*") if p.is_file()):
            rel = path.relative_to(root).as_posix()
            if ".git" in PurePosixPath(rel).parts[:-1]:
                continue
            name = kind_name(path)
            if name is None and rel not in by_file:
                continue
            lines = read_text(path)
            if lines is None:
                continue
            files[rel] = (name or path.suffix.lstrip(".").upper() or "Text", lines, kinds.kind_of(path))
        paged = set(files)  # a link goes only to a file that has a page
        books: dict[str, str] = {}
        for rel, (_, _, kind) in sorted(files.items(), key=lambda x: (x[1][2] != "copybook", x[0])):
            if kind in ("copybook", "dclgen"):
                books.setdefault(PurePosixPath(rel).stem.upper(), rel)
        for rel, (name, lines, kind) in files.items():
            program = PurePosixPath(rel).stem.upper()
            marked = sorted(by_file.get(rel, []), key=lambda r: (min(s for s, _ in r["ranges"]), r["name"]))
            named = by_program.get(program, []) if kind in ("cobol", "assembler", "pli", "jcl", "easytrieve", "natural", "rexx") else []
            cited = {n for r in marked for s, e in r["ranges"] for n in range(s, e + 1)}
            doing = code_lines(kind, lines)
            covered = sum(1 for n in doing if n in cited)
            data = {"path": rel, "kind": name, "cobol": kind == "cobol", "lines": lines, "outline": outline(kind, lines), "copies": copies(kind, lines, books),
                    "rules": marked, "named": named, "which": which, "coverage": {"code": len(doing), "cited": covered},
                    "context": (context := connects.context(graph, rel, kind, lines, paged)), "skipped": graph.skipped,
                    "linkable": sorted({c.rsplit(":", 1)[0] for e in context["in"] + context["out"] for c in e["cites"] + e.get("defined", [])} & paged),
                    "aws": {k: v for k, v in (("metrics", (aws.get("assets") or {}).get(rel)), ("coverage", (aws.get("coverage") or {}).get(rel)),
                                              ("catalog", (aws.get("catalog") or {}).get(rel))) if v},
                    "up": "../" * rel.count("/"), "reviews": reviews, "project": folder.state.get("project") or "",
                    "commit": str(snapshot.get("commit") or "")[:12]}
            out[f"{rel}.html"] = render(data, f"{PurePosixPath(rel).name} · source")
            listed.append({"path": rel, "kind": name, "lines": len(lines), "rules": len(marked) + len(named), "code": len(doing), "cited": covered,
                           "cobol": kind == "cobol", "complexity": ((aws.get("assets") or {}).get(rel) or {}).get("complexity"),
                           "aws_pct": ((aws.get("coverage") or {}).get(rel) or {}).get("pct")})
    index = {"index": True, "files": listed, "which": which, "up": "", "reviews": reviews, "project": folder.state.get("project") or "",
             "missing": aws.get("missing") or [], "aws": bool(aws),
             "commit": str(snapshot.get("commit") or "")[:12], "source": PurePosixPath(str(snapshot.get("source") or "")).name}
    out["index.html"] = render(index, f"Source code: {index['project'] or 'run'}")
    return out


def payload(data: dict[str, Any]) -> str:
    """The data as it goes inside a <script>: every < escaped, so source text with <!-- or </script> cannot end the
    script early."""
    return json.dumps(data, default=str).replace("<", "\\u003c")


def render(data: dict[str, Any], title: str) -> str:
    # the title first: the data can hold "{{title}}" (a Jinja or Angular template's own text)
    return TEMPLATE.replace("{{title}}", html.escape(title)).replace("/*DATA*/", payload(data))


def build_code(folder: RunFolder) -> Path | None:
    """Write the code folder again from the snapshot and the reviews' rules; None when the run has no snapshot."""
    import shutil
    built = pages(folder, REVIEWS_LOCAL)
    if not built:
        return None
    folder.save("code/files.json", sorted(name[:-5] for name in built if name != "index.html"))  # for the reviews' links
    target = folder.path(FOLDER)
    if target.is_dir():
        shutil.rmtree(target)
    for name, text in built.items():
        path = target / name
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        path.write_text(text)
        path.chmod(0o600)
    folder.event("code_pages_built", files=len(built) - 1)
    return target / "index.html"


TEMPLATE = (Path(__file__).with_name("code.html")).read_text() if (Path(__file__).with_name("code.html")).exists() else ""
