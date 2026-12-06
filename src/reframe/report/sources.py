"""Each program's own file, for a review page's links.

A rule's evidence (`app/cbl/CBACT01C.cbl:253-260`) and a program's name are the way a reviewer checks a rule against the
code, so the pages show them on every requirement and rule, each linked to that file's page in the run's code pages
(RV-01). Nothing links to a code host (3 December 2026, the owner's decision): a client's code comes as a ZIP, a folder or
an S3 location, not from a public repository, and the code pages are the view of it.
"""

from __future__ import annotations

import zipfile
from pathlib import PurePosixPath
from typing import Any

from reframe.core.runfolder import RunFolder

# A program's own file comes before a copybook, map or control card of the same name.
RANK = {".cbl": 0, ".cob": 0, ".cobol": 0, ".pli": 0, ".pl1": 0, ".asm": 0, ".jcl": 1, ".proc": 1, ".prc": 1, ".rexx": 1,
        ".bms": 2, ".cpy": 3, ".copy": 3}


def program_files(folder: RunFolder, snapshot: dict[str, Any], programs: set[str]) -> dict[str, str]:
    """For each program the page names, the path of its own file in the snapshot, when exactly one file is the best match."""
    archive = folder.path(str(snapshot.get("archive") or "source/archive.zip"))
    wanted = {p.upper() for p in programs if p}
    if not wanted or not archive.is_file():
        return {}
    best: dict[str, list[tuple[int, str]]] = {}
    try:
        with zipfile.ZipFile(archive) as z:
            names = z.namelist()
    except zipfile.BadZipFile:
        return {}
    for name in names:
        path = PurePosixPath(name)
        if name.endswith("/") or path.stem.upper() not in wanted:
            continue
        best.setdefault(path.stem.upper(), []).append((RANK.get(path.suffix.lower(), 4), name))
    found = {}
    for program, options in best.items():
        options.sort()
        if len(options) == 1 or options[0][0] < options[1][0]:  # two files of the same rank: no guess
            found[program] = options[0][1]
    return found


def linked(folder: RunFolder, snapshot: dict[str, Any], data: dict[str, Any]) -> dict[str, Any]:
    """A review page's data with its `source` given `programs` (each program the page names → its file)."""
    named = {str(r.get("program") or "") for r in data.get("rules") or []}
    named |= {str(o.get("program") or "") for r in data.get("rules") or [] for o in r.get("originals") or []}
    named |= {str(p) for q in data.get("requirements") or [] for p in q.get("programs") or []}
    data["source"].update(programs=program_files(folder, snapshot, named))
    return data
