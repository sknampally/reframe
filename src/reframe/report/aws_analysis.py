"""AWS Transform's own analysis of the code (RV-03), read from the files a run already retrieved, with no model and no
AWS call.

| What                         | Where in the run                                                                    |
|------------------------------|-------------------------------------------------------------------------------------|
| Dependencies, with lines     | `outputs/aws/results/analyze_code_results.zip`: `dependencies_*.json`               |
| Lines of code and complexity | the same zip: `assets_*.csv` (total, empty, effective and comment lines; cyclomatic) |
| What the code names but the snapshot lacks | the same zip: `missing_*.csv`                                         |
| How much of each program its rules cover | `outputs/aws/results/slicing_outputs.zip`: `json/<path>/stage8_statistics.json` |
| Business functions and data paths per program | `outputs/catalog/`: `business_function.csv` and `app/data/program/*.js` |

Each part is optional: a run that lacks one (a Claude-only run lacks all) still gets the others, and a part that cannot
be read (a truncated zip, a cut JSON file) is named in `skipped` while the others are read. `load` returns None when there
is nothing.
"""

from __future__ import annotations

import csv
import io
import json
import re
import zipfile
from pathlib import Path
from typing import Any

from reframe.core.runfolder import RunFolder


def _newest(z: zipfile.ZipFile, pattern: str) -> str | None:
    names = sorted(n for n in z.namelist() if re.fullmatch(pattern, n.rsplit("/", 1)[-1]))
    return names[-1] if names else None


def _number(row: dict[str, Any], key: str) -> int:
    try:
        return int(float(row.get(key) or 0))
    except ValueError:
        return 0


def _analyze(path: Path) -> dict[str, Any]:
    found: dict[str, Any] = {}
    with zipfile.ZipFile(path) as z:
        if name := _newest(z, r"dependencies_\d+\.json"):
            value = json.loads(z.read(name))
            found["dependencies"] = value if isinstance(value, list) else []
        if name := _newest(z, r"assets_\d+\.csv"):
            assets = {}
            for row in csv.DictReader(io.StringIO(z.read(name).decode("utf-8", errors="replace"))):
                if row.get("Path"):
                    assets[row["Path"]] = {"type": row.get("File type", ""), "complexity": _number(row, "Cyclomatic Complexity"),
                                           "total": _number(row, "Total lines"), "effective": _number(row, "Effective Lines"),
                                           "comment": _number(row, "Comment Lines"), "empty": _number(row, "Empty Lines")}
            found["assets"] = assets
        if name := _newest(z, r"missing_\d+\.csv"):
            found["missing"] = [{"name": r.get("Name", ""), "type": r.get("Type", ""), "parents": [p for p in (r.get("Parents") or "").split(";") if p],
                                 "links": r.get("Link Types", "")}
                                for r in csv.DictReader(io.StringIO(z.read(name).decode("utf-8", errors="replace")))]
    return found


def _coverage(path: Path) -> dict[str, dict[str, Any]]:
    """Program path -> how much of it AWS Transform's business-logic extraction covered, and the lines it did not."""
    found = {}
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            m = re.fullmatch(r"json/(.+)/stage8_statistics\.json", name)
            if not m:
                continue
            try:
                stats = json.loads(z.read(name))
            except ValueError:
                continue
            if isinstance(stats, dict) and isinstance(stats.get("coverage"), (int, float)):
                lines = sorted(int(n) for n in (stats.get("uncovered_lines") or {}) if str(n).isdigit())
                found[m[1]] = {"pct": round(float(stats["coverage"]), 1), "uncovered": lines}
    return found


def _catalog(base: Path) -> dict[str, dict[str, Any]]:
    """Program path -> the business functions and data paths AWS Transform's catalog puts it in, and its lines of code."""
    names = {}
    table = base / "business_function.csv"
    if table.is_file():
        for row in csv.DictReader(io.StringIO(table.read_text(errors="replace"))):
            names[row.get("bf_id", "")] = row.get("bf_name", "")
            names[row.get("path_id", "")] = row.get("path_name", "")
    found = {}
    for script in sorted((base / "app" / "data" / "program").glob("*.js")):
        m = re.search(r"\(\s*\"[^\"]*\"\s*,\s*(.*)\)\s*;?\s*$", script.read_text(errors="replace"), re.S)
        try:
            records = json.loads(m[1]) if m else []
        except ValueError:
            continue
        for p in records if isinstance(records, list) else []:
            if not isinstance(p, dict) or not p.get("id"):
                continue
            found[p["id"]] = {"loc": p.get("loc"), "functions": [names.get(b, b) for b in p.get("bfs") or []],
                              "paths": [{"name": (x.get("display") or {}).get("en") or names.get(x.get("path_id", ""), ""), "position": x.get("position", "")}
                                        for x in p.get("paths") or [] if isinstance(x, dict)]}
    return found


def load(folder: RunFolder) -> dict[str, Any] | None:
    results = folder.path("outputs/aws/results")
    found: dict[str, Any] = {}
    skipped: list[str] = []

    def part(label: str, read: Any) -> Any:
        try:
            return read()
        except (zipfile.BadZipFile, ValueError, KeyError, TypeError, OSError) as error:  # one bad file costs only its own part
            skipped.append(f"{label}: {type(error).__name__}: {str(error)[:160]}")
            return None
    analyze = sorted(results.glob("analyze_code_results*.zip")) if results.is_dir() else []
    if analyze:
        found.update(part("AWS Transform's code analysis", lambda: _analyze(analyze[-1])) or {})
    slicing = sorted(results.glob("slicing_outputs*.zip")) if results.is_dir() else []
    if slicing:
        coverage = part("AWS Transform's coverage", lambda: _coverage(slicing[-1]))
        if coverage:
            found["coverage"] = coverage
    catalog = part("AWS Transform's catalog", lambda: _catalog(folder.path("outputs/catalog")))
    if catalog:
        found["catalog"] = catalog
    if skipped:
        found["skipped"] = skipped
    return found or None
