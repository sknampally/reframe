"""Pipeline 4, stage D6 for any stack: data contracts from the schema and the entities (L1-06, docs/any-legacy.md 5.4).

For a codebase that is not a mainframe, the contracts come from what the stack profile found as data:

- **SQL DDL,** read with no model: each `CREATE TABLE` is a record whose fields are its columns, each with its SQL type
  as written, a neutral type (text of n characters, an integer, a decimal with its digits and scale, floating point, a
  date, a timestamp, true or false, binary data), whether it may be empty, and its key (primary, or foreign to a table's
  column), citing the line it is on;
- **entity and record classes** (JPA, Entity Framework, plain classes the ORM maps), read by one Claude step per batch of
  files: each entity with its fields, their types as written, the neutral type, the key and whether a value is
  required, each citing its line. Reframe checks every cited line exists and shows the field's name; an answer that
  fails is asked again once with the reasons, then the file is kept as unread, never guessed.

The contracts have the copybooks' shape (reframe.design.contracts), so the specifications, the design page and the
package use them as they are. The target stack's code and column types apply as for copybooks; a date, a timestamp, a
boolean or binary data keeps its neutral type, since Reframe's type tables do not name those.

A program (a source file, L1-02) uses a contract when its code names the table or the entity.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path, PurePosixPath
from typing import Any

FILE = "design/schema.json"
METHOD = "schema-1"
BATCH_FILES = 8
NEUTRAL = ("text", "integer", "decimal", "float", "date", "timestamp", "time", "boolean", "binary")
CODE = {".java", ".kt", ".groovy", ".cs", ".vb", ".py", ".rb", ".php"}

PROMPT = """Read {input}. It holds entity and record classes of a legacy {languages} application, each with its lines numbered: the classes its code maps to stored data. The legacy source is under {legacy}/ if you need more; do not change anything.

For each file ("files", one entry per file, "file" exactly as listed), give the entities it defines ("entities"): each with its "name" (the class), the "table" it is stored in if the code says (else empty), its "line", and its "fields": each with "name" (as written), "type" (as written), "neutral" (one of text, integer, decimal, float, date, timestamp, time, boolean, binary), "length" (for text, if the code gives one, else 0), "digits" and "scale" (for a decimal, if the code gives them, else 0), "key" ("primary", "foreign" or empty), "required" (true when the code says a value must be given) and "line" (the line the field is declared on).

Use only what the files show. A file with no entity gets an empty list. Answer only with the JSON."""

RETRY = """Your answer failed Reframe's checks. Answer again with the whole JSON, fixing these:

{problems}"""

SCHEMA = {"type": "object", "required": ["files"], "properties": {"files": {"type": "array", "items": {
    "type": "object", "required": ["file", "entities"], "properties": {"file": {"type": "string"}, "entities": {"type": "array", "items": {
        "type": "object", "required": ["name", "table", "line", "fields"], "properties": {
            "name": {"type": "string"}, "table": {"type": "string"}, "line": {"type": "integer"},
            "fields": {"type": "array", "items": {"type": "object", "required": ["name", "type", "neutral", "length", "digits", "scale", "key", "required", "line"],
                                                  "properties": {"name": {"type": "string"}, "type": {"type": "string"},
                                                                 "neutral": {"type": "string", "enum": list(NEUTRAL)}, "length": {"type": "integer"},
                                                                 "digits": {"type": "integer"}, "scale": {"type": "integer"},
                                                                 "key": {"type": "string", "enum": ["primary", "foreign", ""]},
                                                                 "required": {"type": "boolean"}, "line": {"type": "integer"}}}}}}}}}}}}


# ---- neutral types -----------------------------------------------------------------------------------------------------

def sql_type(written: str) -> dict[str, Any]:
    """An SQL column type -> Reframe's neutral type."""
    t = written.upper().strip()
    m = re.match(r"(\w+(?:\s+(?:VARYING|PRECISION))?)\s*(?:\(\s*(\d+)\s*(?:,\s*(\d+)\s*)?\))?", t)
    name, a, b = (m.group(1), int(m.group(2) or 0), int(m.group(3) or 0)) if m else (t, 0, 0)
    if name in ("CHAR", "CHARACTER", "VARCHAR", "VARCHAR2", "NVARCHAR", "NCHAR", "CHARACTER VARYING", "TEXT", "CLOB", "STRING"):
        return {"type": "text", "length": a, "storage": "characters", "bytes": a}
    if name in ("SMALLINT", "INT", "INTEGER", "BIGINT", "TINYINT", "MEDIUMINT", "SERIAL", "BIGSERIAL"):
        digits = {"TINYINT": 3, "SMALLINT": 5, "MEDIUMINT": 7, "BIGINT": 19, "BIGSERIAL": 19}.get(name, 10)
        bits = {"TINYINT": 8, "SMALLINT": 16, "MEDIUMINT": 24, "BIGINT": 64, "BIGSERIAL": 64}.get(name, 32)
        return {"type": "integer", "digits": digits, "scale": 0, "signed": True, "storage": "binary", "bytes": bits // 8 if bits > 8 else 1, "bits": bits}
    if name in ("DECIMAL", "NUMERIC", "DEC", "NUMBER", "MONEY"):
        return {"type": "decimal" if b else "integer", "digits": a or 18, "scale": b, "signed": True, "storage": "decimal", "bytes": 0}
    if name in ("FLOAT", "REAL", "DOUBLE", "DOUBLE PRECISION"):
        return {"type": "float", "storage": "double float" if name != "REAL" else "single float", "bytes": 8}
    if name in ("DATE",):
        return {"type": "date"}
    if name in ("TIMESTAMP", "DATETIME", "DATETIME2", "TIMESTAMPTZ"):
        return {"type": "timestamp"}
    if name in ("TIME",):
        return {"type": "time"}
    if name in ("BOOLEAN", "BOOL", "BIT"):
        return {"type": "boolean"}
    if name in ("BLOB", "BINARY", "VARBINARY", "BYTEA", "IMAGE"):
        return {"type": "binary"}
    return {"type": "unknown"}


def from_answer(f: dict[str, Any]) -> dict[str, Any]:
    kind = f.get("neutral") or "unknown"
    if kind == "text":
        return {"type": "text", "length": int(f.get("length") or 0), "storage": "characters", "bytes": int(f.get("length") or 0)}
    if kind == "decimal" and not f.get("digits") and f.get("scale") in (None, ""):  # a C# decimal, a BigDecimal: no precision declared
        return {"type": "decimal", "digits": 0, "scale": 0, "signed": True, "storage": "decimal", "bytes": 0, "declared": False}
    if kind in ("integer", "decimal"):
        return {"type": kind, "digits": int(f.get("digits") or (18 if kind == "decimal" else 10)), "scale": int(f.get("scale") or 0),
                "signed": True, "storage": "decimal" if kind == "decimal" else "binary", "bytes": 0}
    if kind == "float":
        return {"type": "float", "storage": "double float", "bytes": 8}
    return {"type": kind}


def says(t: dict[str, Any]) -> str:
    from reframe.design.contracts import describe
    kind = t.get("type")
    if kind == "text":
        return f"text, {t['length']} characters" if t.get("length") else "text"
    if kind == "decimal" and t.get("declared") is False:
        return "decimal, its precision and scale not declared in the code"
    if kind in ("integer", "decimal") and t.get("storage") in ("binary", "decimal"):
        return (f"integer, {t['digits']} digits" if kind == "integer" else f"decimal, {t['digits'] - t['scale']} integer and {t['scale']} fraction digits")
    return {"date": "date", "timestamp": "date and time", "time": "time of day", "boolean": "true or false", "binary": "binary data",
            "unknown": "a type Reframe does not know"}.get(str(kind)) or describe(t)


def typed(t: dict[str, Any], types: dict[str, Any]) -> dict[str, str]:
    from reframe.design.contracts import on_stack
    if t.get("type") == "text" and not t.get("length"):
        return {}  # a text of no stated length: Reframe gives no column size it was not told
    return on_stack(t, types)


# ---- SQL DDL, with no model --------------------------------------------------------------------------------------------

CREATE = re.compile(r"\bCREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?((?:\{\{[^}]*\}\}\.)?[\w.\"`\[\]]+)\s*\(", re.I)
# A unique index names a table's key when the table declares no primary key (Db2 keeps keys that way: MP-10)
UNIQUE = re.compile(r"\bCREATE\s+UNIQUE\s+INDEX\s+([\w.\"`]+)\s+ON\s+([\w.\"`{}\s]+?)\s*\(([^)]*)\)", re.I)


def _split(body: str) -> list[tuple[str, int]]:
    """The comma-separated parts of a table body at depth 0, each with its offset."""
    parts, depth, start = [], 0, 0
    for i, ch in enumerate(body):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == "," and depth == 0:
            parts.append((body[start:i], start))
            start = i + 1
    parts.append((body[start:], start))
    return parts


def tables(text: str, rel: str, types: dict[str, Any]) -> list[dict[str, Any]]:
    """Every CREATE TABLE in one file, as contracts."""
    found = []
    for m in CREATE.finditer(text):
        depth, end = 1, m.end()
        while end < len(text) and depth:
            depth += {"(": 1, ")": -1}.get(text[end], 0)
            end += 1
        body, base = text[m.end():end - 1], m.end()
        name = m.group(1).strip('"`[]').split(".")[-1]
        fields, primary, foreign = [], set(), {}
        for part, offset in _split(body):
            clause = " ".join(part.split())
            if not clause:
                continue
            line = text[:base + offset + len(part) - len(part.lstrip())].count("\n") + 1
            # Db2 lets a key name itself after KEY ("FOREIGN KEY TRC_TYPE_CODE (TRC_TYPE_CODE) REFERENCES ..."), as CardDemo does
            pk = re.match(r"(?:CONSTRAINT\s+\w+\s+)?PRIMARY\s+KEY\s*(?:\w+\s*)?\(([^)]*)\)", clause, re.I)
            fk = re.match(r"(?:CONSTRAINT\s+\w+\s+)?FOREIGN\s+KEY\s*(?:\w+\s*)?\(([^)]*)\)\s*REFERENCES\s+([\w.\"`]+)\s*\(([^)]*)\)", clause, re.I)
            if pk:
                primary |= {c.strip().strip('"`').upper() for c in pk.group(1).split(",")}
                continue
            if fk:
                foreign[fk.group(1).strip().strip('"`').upper()] = f"{fk.group(2).strip(chr(34) + '`')}({fk.group(3).strip()})"
                continue
            if re.match(r"(CONSTRAINT|UNIQUE|CHECK|INDEX|KEY|PRIMARY\s+KEY|FOREIGN\s+KEY)\b", clause, re.I):  # never a column
                continue
            col = re.match(r"([\w\"`\[\]]+)\s+(.+)", clause)
            if not col:
                continue
            cname, rest = col.group(1).strip('"`[]'), col.group(2)
            written = re.match(r"[\w ]+?(?:\([^)]*\))?(?=\s+(?:NOT|NULL|DEFAULT|PRIMARY|REFERENCES|UNIQUE|CHECK|CONSTRAINT|GENERATED|AUTO_INCREMENT|IDENTITY)\b|\s*$)",
                               rest, re.I)
            sql = (written.group(0) if written else rest.split()[0]).strip()
            t = sql_type(sql)
            ref = re.search(r"\bREFERENCES\s+([\w.\"`]+)\s*\(([^)]*)\)", rest, re.I)
            if re.search(r"\bPRIMARY\s+KEY\b", rest, re.I):
                primary.add(cname.upper())
            if ref:
                foreign[cname.upper()] = f"{ref.group(1).strip(chr(34) + '`')}({ref.group(2).strip()})"
            field = {"name": cname, "level": 1, "group": "", "pic": sql, "usage": " ".join(rest[len(sql):].split()), **t, "says": says(t),
                     "line": line, "nullable": not re.search(r"\bNOT\s+NULL\b|\bPRIMARY\s+KEY\b", rest, re.I)}
            stack = typed(t, types)
            if stack:
                field["stack"] = stack
            fields.append(field)
        unique = ""
        if not primary:
            for u in UNIQUE.finditer(text):
                if u.group(2).strip().strip('"`').split(".")[-1].upper() == name.upper():
                    primary = {c.strip().strip('"`').split()[0].upper() for c in u.group(3).split(",") if c.strip()}
                    unique = u.group(1).strip('"`').split(".")[-1]
                    break
        for f in fields:
            if f["name"].upper() in primary:
                f["key"] = f"unique: {unique}" if unique else "primary"
            elif f["name"].upper() in foreign:
                f["key"] = f"foreign: {foreign[f['name'].upper()]}"
        found.append({"copybook": name.upper(), "kind": "table", "file": rel, "how": "SQL DDL, read with no model",
                      "records": [{"name": name, "line": text[:m.start()].count("\n") + 1, "fields": fields}]})
    return found


# ---- entities, by a checked Claude step --------------------------------------------------------------------------------

def _lines(legacy: Path, rel: str) -> list[str]:
    try:
        return (legacy / rel).read_text(errors="replace").splitlines()
    except OSError:
        return []


def problems(answer: dict[str, Any] | None, batch: list[str], legacy: Path) -> list[str]:
    if not answer or not isinstance(answer.get("files"), list):
        return ["no answer"]
    found, seen = [], set()
    for f in answer["files"]:
        name = f.get("file")
        if name not in batch:
            found.append(f"{name}: not a file of this batch")
            continue
        seen.add(name)
        lines = _lines(legacy, name)
        for e in f.get("entities") or []:
            if not 1 <= int(e.get("line") or 0) <= len(lines):
                found.append(f"{name}: entity {e.get('name')!r} cites line {e.get('line')}, which {name} does not have")
            for x in e.get("fields") or []:
                n = int(x.get("line") or 0)
                if not 1 <= n <= len(lines):
                    found.append(f"{name}: field {x.get('name')!r} cites line {n}, which {name} does not have ({len(lines)} lines)")
                elif str(x.get("name") or "") not in lines[n - 1]:
                    found.append(f"{name}: field {x.get('name')!r} is not on line {n}")
    found += [f"{name}: missing from the answer" for name in batch if name not in seen]
    return found


def entities(folder, claude, legacy: Path, files: list[str], words: str, types: dict[str, Any]) -> tuple[list[dict[str, Any]], list[str]]:
    """The entity classes of the files, as contracts, and the problems left after the second answer."""
    from reframe.claude.steps import stop_for
    from reframe.claude.workspace import paths
    saved = folder.load(FILE, {}) or {}
    kept, log = saved.get("entities") or {}, saved.get("log") or []
    places, project = paths(folder), folder.state["project"]
    folder_in = places["analysis"] / "reframe" / "design"
    left: list[str] = []
    out: list[dict[str, Any]] = []
    for i in range(0, len(files), BATCH_FILES):
        batch = files[i:i + BATCH_FILES]
        data = {"files": [{"file": f, "lines": "\n".join(f"{n:5} {x}" for n, x in enumerate(_lines(legacy, f), 1))} for f in batch]}
        key = f"b{i // BATCH_FILES + 1}"
        digest = hashlib.sha256(json.dumps([data, METHOD], sort_keys=True).encode()).hexdigest()[:16]
        before = kept.get(key) or {}
        if before.get("hash") != digest or before.get("problems"):
            if claude is None:
                left.append(f"{', '.join(batch)}: not read yet")
                continue
            folder_in.mkdir(parents=True, exist_ok=True)
            path = folder_in / f"schema-entities-{key}.json"
            path.write_text(json.dumps(data, indent=1))
            prompt = PROMPT.format(input=f"analysis/{project}/{path.relative_to(places['analysis']).as_posix()}", legacy=f"legacy/{project}", languages=words)
            answer, wrong = None, ["no answer"]
            for attempt in (1, 2):
                step = claude.run(f"schema-entities-{key}{'-retry' if attempt == 2 else ''}", prompt if attempt == 1 else
                                  prompt + "\n\n" + RETRY.format(problems="\n".join(f"- {p}" for p in wrong)), timeout=3600, schema=SCHEMA)
                log.append({"part": key, "attempt": attempt, **{k: v for k, v in step.as_json().items() if k in ("ok", "seconds", "tokens", "cost_usd", "problem")}})
                if not step.ok:
                    if step.problem in ("limit", "signin"):
                        folder.save(FILE, {**saved, "entities": kept, "log": log})
                        raise stop_for(step, "the data contracts")
                    wrong = [f"the step did not finish ({step.problem})"]
                    continue
                answer = claude.structured(step)
                wrong = problems(answer, batch, legacy)
                if not wrong:
                    break
            before = kept[key] = {"hash": digest, "answer": None if wrong else answer, "problems": wrong}
            folder.save(FILE, {**saved, "entities": kept, "log": log})
        left += before.get("problems") or []
        for f in (before.get("answer") or {}).get("files") or []:
            for e in f.get("entities") or []:
                fields = []
                for x in e.get("fields") or []:
                    t = from_answer(x)
                    field = {"name": x["name"], "level": 1, "group": "", "pic": x.get("type", ""), "usage": "required" if x.get("required") else "",
                             **t, "says": says(t), "line": int(x["line"]), "nullable": not x.get("required")}
                    if x.get("key"):
                        field["key"] = x["key"]
                    stack = typed(t, types)
                    if stack:
                        field["stack"] = stack
                    fields.append(field)
                out.append({"copybook": str(e["name"]).upper(), "kind": "entity", "file": f["file"], "table": e.get("table") or "",
                            "how": "entity class, read by a Claude step Reframe checked", "records": [{"name": e["name"], "line": int(e["line"]), "fields": fields}]})
    return out, left


# ---- all of it ---------------------------------------------------------------------------------------------------------

DBSET = re.compile(r"\b(?:I?DbSet|DbSet\(Of)\s*<?\s*(\w+)\s*>?\)?")


def named_entities(legacy: Path, code: list[str]) -> list[str]:
    """The entity classes a data context names (Entity Framework's `DbSet<CatalogItem>`), in the codebase's own files: a
    context configures only some of their properties, and the class declares them all."""
    from reframe.source import profile
    names = {n for rel in code for n in DBSET.findall("\n".join(_lines(legacy, rel)))}
    if not names:
        return []
    return sorted(p.relative_to(legacy).as_posix() for p in legacy.rglob("*") if p.is_file() and p.suffix.lower() in CODE and p.stem in names
                  and p.relative_to(legacy).as_posix() not in code and not profile.is_library(p.relative_to(legacy).as_posix()))


def read(folder, claude, legacy: Path, stack: dict[str, Any], types: dict[str, Any]) -> dict[str, Any]:
    """Every contract of a codebase that is not a mainframe: its tables, with no model, and its entities, by a checked step."""
    from reframe.source import profile
    data_files = profile.files_with(legacy, "data")
    found: dict[str, dict[str, Any]] = {}
    for rel in data_files:
        if PurePosixPath(rel).suffix.lower() in (".sql", ".ddl"):
            for c in tables((legacy / rel).read_text(errors="replace"), rel, types):
                found.setdefault(c["copybook"], c)
    code = [rel for rel in data_files if PurePosixPath(rel).suffix.lower() in CODE]
    code += named_entities(legacy, code)
    made, left = entities(folder, claude, legacy, code, stack["words"]["languages"], types)
    for c in made:
        name, n = c["copybook"], 1
        while name in found:  # the same name in two applications or files: each is kept
            n += 1
            name = f"{c['copybook']}-ENTITY" + (f"-{n - 1}" if n > 2 else "")
        found[name] = {**c, "copybook": name}
    return {"contracts": found, "problems": left}


SQL_USE = re.compile(r"\b(?:SELECT\b[\s\S]{0,400}?\bFROM|INSERT\s+INTO|UPDATE\s+\w+\s+SET|DELETE\s+FROM)\b", re.I)


def uses(legacy: Path, contracts: dict[str, dict[str, Any]]) -> dict[str, dict[str, str]]:
    """For each source file (the program, L1-02), the contracts its code names: a table by its name, an entity by its class."""
    from reframe.source import kinds, profile
    words = {name: {c["records"][0]["name"], *([c["table"]] if c.get("table") else [])} for name, c in contracts.items()}
    found: dict[str, dict[str, str]] = {}
    for p in sorted(legacy.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(legacy).as_posix()
        language = profile.language(rel, kinds.read_head(p))
        if profile.is_library(rel) or language == "SQL":
            continue
        text = p.read_text(errors="replace")
        if language is None and not SQL_USE.search(text):  # a mapper's XML, a query file: they name the tables they use
            continue
        mine = {name: ("table" if c["kind"] == "table" else "entity") for name, c in contracts.items()
                if c["file"] != rel and any(re.search(rf"\b{re.escape(w)}\b", text, re.I if c["kind"] == "table" else 0) for w in words[name])}
        mine.update({name: "entity" for name, c in contracts.items() if c["file"] == rel})
        if mine:
            found[rel.upper()] = mine
    return found
