"""Pipeline 4, stage D6: the final specifications, one per capability (docs/pipeline-4.md, section 4, P4-07).

Reframe assembles each specification from what the earlier stages decided, with no model:

- the final requirements: the reconciled requirements, as the last reconciliation round left them (marks applied, *Agree*
  kept word for word);
- the business rules, with their kind, confidence, worked examples and evidence, each classed as a business rule,
  formatting, error handling, a side effect, a historical artifact or a design note (from its kind);
- acceptance criteria, Given/When/Then, from the rules' worked examples, each citing its rule and the requirements it checks;
- the screen specifications: the modern screens (stage D4) whose components serve the capability, and their journeys;
- the data contracts: the copybooks the capability's programs use, as typed records (contracts.py);
- the decision tables from the reconciliation, each row citing its rule, with the combinations no rule covers as gaps;
- the open questions: the SME list's open entries on the capability's rules.

One headless Claude step per function (in batches of capabilities) writes only what needs words: a summary, acceptance
criteria for each requirement no worked example covers, and a design note for each technical rule. Reframe checks every
answer (every capability answered, every such requirement given a criterion that cites its rules, every technical rule a
note); a failed answer is asked once more with the reasons. A batch whose input is unchanged keeps its answer.

A capability in a signed-off function is final; every other is draft. Reframe then checks every specification: every
requirement, rule, screen and copybook cited exists, and every requirement of the capability is in it with a criterion.

    python -m reframe.design.specs [--run <run>] [--stack "<front end>; <back end>; <data>"]

writes design/specs.json, design/contracts.json, design/specs/<capability>.json and the design page,
outputs/design/index.html.
"""

from __future__ import annotations

import hashlib
import json
import re
import threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from reframe.design import contracts as data_contracts
from reframe.design.screens import plain

FILE = "design/specs.json"
CONTRACTS = "design/contracts.json"
STACK = "design/stack.json"
SPECS = "design/specs"
METHOD = "specs-2"  # P4-15: the business needs and folding
PARALLEL = 4
BATCH = 12  # capabilities per step

# Each rule's class, from its kind (P3-21): the forward build keeps business rules exactly, may restyle formatting, and
# asks before carrying a historical artifact; technical steps become design notes.
CLASS = {"business": "business rule", "validation": "business rule", "compliance": "business rule", "display": "formatting",
         "error_handling": "error handling", "side_effect": "side effect", "leftover": "historical artifact", "technical": "design note"}
CLASS_ORDER = ("business rule", "side effect", "error handling", "formatting", "historical artifact", "legacy interaction", "design note")
LEGACY = "legacy interaction"
# The data contracts a capability keeps: a mainframe file record, an SQL table or an ORM entity (L1-06). The rest are
# records a program only builds or passes.
PERSISTENT = ("file record", "table", "entity")

# The old screen's mechanics (P4-07, after review): a rule that is only about them says what the terminal did, not what
# the business needs, so it is classed "legacy interaction": the modern screen replaces it, and it gets no acceptance
# criterion. Read from the rule's words, with no model; a technical rule stays a design note.
KEY = r"(?:PF\s?\d{1,2}|PA\s?\d|F\d{1,2}|ENTER|CLEAR)"
MECHANICS_ONLY = (
    ("an unsupported key", re.compile(r"invalid key|any key other than|keys? other than|unsupported key|unrecogni[sz]ed key|no other key", re.I)),
    ("cursor placement", re.compile(r"^\W*(?:(?:WHEN|IF) [^,]*,\s*(?:THEN\s+)?)?THE [^,]*? SHALL (?:place|put|position|move|set) the cursor", re.I)),
    ("a paging key", re.compile(r"\b(?:PF\s?[78]|F[78])\b|\bpag(?:e|es|ing) (?:forward|backward|back|up|down)\b", re.I)),
    ("an exit key", re.compile(rf"\b(?:on|with|presses|pressed)\s+{KEY}\b[^.]*\b(?:return|exit|leave|back to|transfer|go(?:es)? to)\b"
                               rf"|\b(?:return|exit|leave)\w*\b[^.]*\b(?:on|with)\s+{KEY}\b", re.I)),
    ("session plumbing", re.compile(r"EIBCALEN|COMMAREA|pseudo-?conversational|RETURN TRANSID|first time (?:in|into|through)|re-?entry|"
                                    r"on re-?entering|\bsender\b|calling program|\bcaller\b", re.I)),
)
# Mentions of the old screen's mechanics in a rule that keeps its business meaning: its criteria carry a note, so the
# team builds the modern equivalent the screen specification gives, not the key or the typed answer.
MENTIONS = re.compile(rf"\b{KEY}\b|\((?:Y/N|Y or N)\)|\bY or N\b|\btyp(?:e|es|ing) [YN]\b|\bcursor\b|EIBCALEN|EIBAID|COMMAREA", re.I)

SCHEMA = {"type": "object", "required": ["capabilities"], "properties": {
    "capabilities": {"type": "array", "items": {"type": "object", "required": ["key", "summary", "needs", "acceptance", "design_notes"], "properties": {
        "key": {"type": "string"}, "summary": {"type": "string"},
        "needs": {"type": "array", "items": {"type": "object", "required": ["text", "requirements"], "properties": {
            "text": {"type": "string"}, "requirements": {"type": "array", "items": {"type": "string"}}}}},
        "folds_into": {"type": "string"},
        "acceptance": {"type": "array", "items": {"type": "object", "required": ["requirement", "rules", "given", "when", "then"], "properties": {
            "requirement": {"type": "string"}, "rules": {"type": "array", "items": {"type": "string"}},
            "given": {"type": "string"}, "when": {"type": "string"}, "then": {"type": "string"}}}},
        "design_notes": {"type": "array", "items": {"type": "object", "required": ["rule", "note"], "properties": {
            "rule": {"type": "string"}, "note": {"type": "string"}}}},
        "placement": {"type": "array", "items": {"type": "object", "required": ["example", "requirements"], "properties": {
            "example": {"type": "string"}, "requirements": {"type": "array", "items": {"type": "string"}}}}}}}}}}

PROMPT = """Read {input}. It holds capabilities of one business function of a legacy mainframe application being modernized: each with its requirements (EARS), the business rules behind them (with their kind) and the modern screens that serve it. The legacy source is under {legacy}/ if you need it; do not change anything.

For each capability listed, write the parts of its final specification that need words:

- "summary": two or three sentences for the team building the new application: what the capability does, for whom, and what it must never get wrong. Plain words; name programs or files only where the business does.
- "needs": the business needs the capability's requirements serve, for the reimagined application, not a copy of the legacy one. Each is one sentence a business owner would sign ("The system shall ..."), saying what the business must get, not how the legacy system does it: no data sets, record layouts, byte positions or program names, and without the mainframe mechanics (VSAM, CICS, JCL, COMMAREA), unless the business itself names them. Keep the values the rules give (limits, messages, codes) and invent nothing they do not state. Each need names the "requirements" (codes) it restates; every requirement of the capability is named by at least one need. Requirements that say the same thing for the business share one need. A requirement only about how the legacy system moves its data still gets the need it serves: for a sort by card number before statements, "Each card's statement lists only that card's transactions, in transaction order".
- "folds_into": only when every requirement of the capability just moves or prepares data for another capability listed here (a sort, a copy, a file load, an extract) and nothing in it would be asked for on its own: that capability's key. It is then built as part of that one. Otherwise leave it out.
- "acceptance": a Given/When/Then acceptance criterion for each requirement listed under "needs_criteria" (at least one each), each naming the "requirement" (its code) and the "rules" (keys) it checks, taken from that requirement's own rules. Make them testable, with the concrete values the rule text gives (messages word for word, limits, codes); do not invent behaviour the rules do not state. Where a requirement's rules are the old screen's mechanics (rules listed with "mechanics": paging, an exit key, re-entry), write the criterion against what the modern screen does instead (a Next or Back control, a kept or reloaded state), not the key or the terminal. The other requirements already have criteria from the rules' worked examples.
- "design_notes": one note for each rule listed under "technical_rules", naming the "rule" key: what the new application needs from that technical step (a keyed lookup, a sorted extract, a scheduled job, a message to another system), without the mainframe mechanics (VSAM, CICS, JCL, COMMAREA) unless there is no other way to say it.
- "placement": only for a capability that lists "shared_examples" (worked examples whose rule is behind more than one requirement): for each one, its "example" id and the "requirements" (codes, from that example's own list) whose case its given and then actually show. A rule with two branches, say kept on success and discarded on failure, has an example that tests one branch only. If that leaves a requirement of "shared_examples" with no criterion (not placed, and not under "example_covered"), write one for it under "acceptance".

If the file lists "decisions", the owner made them: follow each one that applies to these capabilities.

Use only the keys listed. Answer only with the JSON."""

RETRY = """Your answer failed Reframe's checks. Answer again with the whole JSON, fixing these:

{problems}"""


def _hash(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()[:16]


def page_of(fid: str) -> str:
    return "rec/" + (fid or "unassigned")


def slug(text: str) -> str:
    return re.sub(r"-+", "-", "".join(c if c.isalnum() else "-" for c in text)).strip("-")[:80] or "x"


# ---- assembled with no model -------------------------------------------------------------------------------------------

def class_of(kind: str) -> str:
    return CLASS.get(kind or "", "business rule")


def mechanics_of(rule: dict[str, Any]) -> list[str]:
    """Which of the old screen's mechanics a rule is only about (empty when it is about the business)."""
    text = f"{rule.get('name', '')} {rule.get('text', '')}"
    return [what for what, rx in MECHANICS_ONLY if rx.search(text)]


def class_for(rule: dict[str, Any]) -> str:
    """A rule's class: from its kind, except that a rule only about the old screen's mechanics is legacy interaction."""
    kind = rule.get("kind", "")
    if kind != "technical" and mechanics_of(rule):
        return LEGACY
    return class_of(kind)


# The mechanics that carry no business meaning at all: a criterion for them would test a key or the cursor (release review,
# 3 December 2026). A requirement only about these is exempt from acceptance criteria, with the reason recorded. Every other
# legacy interaction (paging, an exit key, re-entry and session handling) can hide behaviour the business needs, so it gets
# a criterion written against what the modern screen does instead.
PURE = ("an unsupported key", "cursor placement")
PURE_WORDS = {"an unsupported key": "handling of unsupported keys", "cursor placement": "cursor placement"}


def exempt(rules: list[dict[str, Any]]) -> str:
    """Why a requirement has no acceptance criterion, or "" when it needs one."""
    legacy = [r for r in rules if class_for(r) == LEGACY]
    if requirement_class(rules) != LEGACY or not legacy or any(set(mechanics_of(r)) - set(PURE) for r in legacy):
        return ""
    found = sorted({PURE_WORDS[m] for r in legacy for m in mechanics_of(r)})
    return f"it is only about the old screen's {' and '.join(found)}, which the modern screen replaces, so it has no acceptance criterion"


def requirement_class(rules: list[dict[str, Any]]) -> str:
    """A requirement's class: the first of its rules' classes in CLASS_ORDER."""
    found = {class_for(r) for r in rules}
    return next((c for c in CLASS_ORDER if c in found), "business rule")


TRIGGER = re.compile(r"^\s*(?:WHEN|IF|WHILE|WHERE)\s+(.+?),\s*(?:THEN\s+)?THE\s", re.I | re.S)
SUBJECT = re.compile(r"^\s*THE\s+(.+?)\s+SHALL\b", re.I | re.S)


def when_of(rule: dict[str, Any]) -> str:
    """The trigger of a rule in EARS form ("WHEN x, THE y SHALL z" gives "x"), or "<y> runs". A trigger written as two
    ("WHEN x, WHEN y") is joined into one ("x and y")."""
    text = rule.get("text", "")
    m = TRIGGER.match(text)
    if m:
        trigger = re.sub(r"\s+", " ", m.group(1)).strip()
        return re.sub(r",?\s+(?:WHEN|IF)\s+", " and ", trigger)
    m = SUBJECT.match(text)
    subject = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    return f"{subject} runs" if m else f"{rule.get('name') or 'the rule'} applies"


def event_of(rule: dict[str, Any]) -> str:
    """What happens in a worked example, without the rule's condition: "<the part of the system> processes these inputs".
    The condition belongs to the rule; a worked example may show the case it is not met (P4-07, after review), so the
    example's criterion never restates it."""
    m = re.search(r"(?:^\s*|,\s*(?:THEN\s+)?)THE\s+(.+?)\s+SHALL\b", rule.get("text", ""), re.I | re.S)
    subject = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    return f"the {subject} processes these inputs" if subject else f"{rule.get('name') or 'the system'} is applied to these inputs"


def given_of(example: dict[str, Any]) -> str:
    def value(v: Any) -> str:
        v = str(v if v is not None else "")
        return f'"{v}"' if v != v.strip() or not v else v
    given = [f"{g.get('field', '')}: {value(g.get('value', ''))}" for g in example.get("given") or []]
    return "; ".join(given) if given else "no particular input"


def example_criteria(reqs: list[dict[str, Any]], rules: dict[str, Any]) -> list[dict[str, Any]]:
    """A criterion for each worked example of the capability's rules, citing its rule and every requirement of the
    capability that rule is behind."""
    behind: dict[str, list[str]] = defaultdict(list)
    for q in reqs:
        for k in q["rules"]:
            behind[k].append(q["code"])
    found: list[dict[str, Any]] = []
    shared = 0
    for k, codes in behind.items():
        r = rules.get(k) or {}
        if class_for(r) == LEGACY:
            continue  # the old screen's mechanics: the modern screen replaces them, so no criterion
        mentions = list(dict.fromkeys(m.group(0) for m in MENTIONS.finditer(r.get("text", ""))))
        for i, x in enumerate(r.get("examples") or [], 1):
            item: dict[str, Any] = {"requirements": list(codes), "rules": [k], "given": given_of(x), "when": event_of(r), "then": str(x.get("then", "")),
                                    "from": f"worked example {i} of the rule"}
            if len(codes) > 1:  # the rule is behind several requirements: the model says which its case tests (P4-16)
                shared += 1
                item["example"] = f"E{shared}"
            if mentions:
                item["note"] = ("Legacy interaction: " + ", ".join(mentions) + ". The modern screen replaces it; build and test the "
                                "equivalent its screen specification gives, not the key or the typed answer.")
            found.append(item)
    return found


def what_runs(legacy: Path) -> tuple[set[str], set[str]]:
    """For any stack but the mainframe (L1-07): the source files of job definitions and of routes, each with the files it
    uses, by path in capitals (a program's name, L1-02)."""
    from reframe.design.general import used_files
    from reframe.source import profile
    stems: dict[str, list[str]] = defaultdict(list)
    for item in legacy.rglob("*"):
        if item.is_file():
            stems[item.stem].append(item.relative_to(legacy).as_posix())
    jobs: set[str] = set()
    routes: set[str] = set()
    for what, into in (("jobs", jobs), ("routes", routes)):
        for rel in profile.files_with(legacy, what):
            into |= {x.upper() for x in [rel, *used_files(legacy, rel, stems)]}
    return jobs, routes


def runs_as(rules: list[dict[str, Any]], online: set[str], jobs: set[str] | None = None, routes: set[str] | None = None) -> str:
    """How the capability runs in the new application: online (behind screens), as a scheduled job (from JCL), or both;
    a service when the source shows neither. For any stack but the mainframe (L1-07, docs/any-legacy.md section 5.4),
    `jobs` and `routes` are the source files of job definitions and routes, with the files they use: a rule whose code
    is one of them, or whose entry cites one, runs as a scheduled job, or as a service when no screen reaches it; a
    library when nothing in the source shows how it runs."""
    entries = [e.lower() for r in rules for e in r.get("entry") or []]
    on = any("/csd/" in e or e.endswith(".csd") for e in entries) or any(str(r.get("program", "")).upper() in online for r in rules)
    job = any(re.search(r"/(jcl|proc|scheduler)/|\.jcl\b|\.prc\b", e) for e in entries)
    if jobs is None:
        return "online and scheduled job" if on and job else "online" if on else "scheduled job" if job else "service"
    code = {str(r.get("program", "")).upper() for r in rules} | {e.rsplit(":", 1)[0].upper() for e in entries}
    on = on or bool(code & online)
    job = job or bool(code & jobs)
    served = bool(code & (routes or set()))
    return "online and scheduled job" if on and job else "online" if on else "scheduled job" if job else "service" if served else "library"


def screens_for(key: str, codes: set[str], rule_keys: set[str], modern: dict[str, Any], journeys: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[str]]:
    """The modern screens that serve a capability: those with a component citing one of its requirements or rules, or in
    a journey that lists it; each with only the components that serve it. And the journeys."""
    mine = [j["id"] for j in journeys if key in (j.get("capabilities") or [])]
    mapping: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for d in (modern.get("domains") or {}).values():
        for m in d.get("mapping") or []:
            mapping[m.get("legacy_screen", "")][m.get("how", "")] += 1
    found = []
    for s in modern.get("screens") or []:
        parts = [c for c in s.get("components") or [] if set(c.get("requirements") or []) & codes or set(c.get("rules") or []) & rule_keys]
        if not parts:
            continue  # a screen of the journey with nothing of this capability: named as context (context_screens), not specified
        how: dict[str, int] = defaultdict(int)
        for m in s.get("replaces") or []:
            for h, n in mapping.get(m, {}).items():
                how[h] += n
        found.append({"id": s["id"], "title": s.get("title", ""), "purpose": s.get("purpose", ""), "replaces": s.get("replaces") or [],
                      "journeys": [j for j in s.get("journeys") or [] if j in mine], "prototype": f"prototype/index.html#/{s['id']}",
                      "mapping": dict(how),
                      "components": [{k: (plain(c[k]) if k == "type" else c[k])  # the design system's name, without Markdown marks
                                      for k in ("id", "type", "label", "section", "shows", "validation", "goes_to", "keyboard", "rules", "requirements")
                                      if c.get(k)} for c in parts]})
    return found, mine


def context_screens(key: str, found: list[dict[str, Any]], modern: dict[str, Any], journeys: list[dict[str, Any]]) -> list[dict[str, str]]:
    """The other screens of the capability's journeys: named, with no component table, since none of their components
    serves it (P4-07, after review)."""
    mine = {j["id"] for j in journeys if key in (j.get("capabilities") or [])}
    have = {x["id"] for x in found}
    return [{"id": s["id"], "title": s.get("title", "")} for s in modern.get("screens") or []
            if s["id"] not in have and set(s.get("journeys") or []) & mine and s.get("replaces")]


def questions_for(rule_keys: list[str], rules: dict[str, Any], sme: list[dict[str, Any]], own: list[Any]) -> list[dict[str, Any]]:
    """The SME list's open questions on the capability's rules (matched through the input rules each recommended rule
    covers), and the capability's own questions from the requirements."""
    covers = {c: k for k in rule_keys for c in (rules.get(k) or {}).get("covers") or []}
    found = []
    for q in sme:
        if q.get("status") != "open":
            continue
        on = sorted({covers[c] for c in q.get("rules") or [] if c in covers})
        if on:
            found.append({"id": q["id"], "question": q["question"], "owner": q.get("owner", ""), "rules": on})
    for q in own or []:
        found.append({"id": "", "question": q if isinstance(q, str) else q.get("question", str(q)), "owner": "", "rules": []})
    return found


def assemble(folder, legacy: Path | None, signoffs: list[dict[str, Any]] | None = None,
             contracts: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    """Every capability's specification without the model's parts, and what the model step is to write for each."""
    requirements = folder.load("outputs/reconcile/requirements.json") or {}
    rules = {r["key"]: r for r in (folder.load("outputs/reconcile/rules.json") or {}).get("rules") or []}
    modern = folder.load("design/modern.json") or {}
    journeys = (folder.load("design/journeys.json") or {}).get("journeys") or []
    inventory = folder.load("design/screens.json") or {}
    flow = folder.load("design/flow.json") or {}
    sme = (folder.load("reconcile/questions.json") or {}).get("questions") or []
    signed: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for x in list((folder.state.get("reconcile") or {}).get("signoffs") or []) + list(signoffs or []):
        signed[x["function"]].append({"reviewer": x.get("reviewer", ""), "at": x.get("at", ""), "comment": x.get("comment", "")})
    online = {p["name"].upper() for s in inventory.get("screens") or [] for p in s.get("programs") or []} | \
             {str(t.get("program", "")).upper() for t in flow.get("transactions") or []}
    jobs: set[str] | None = None
    routes: set[str] | None = None
    written: dict[str, str] = {}
    if contracts is not None:  # any stack but the mainframe (L1-06): the tables and entities each source file names
        from reframe.design import schema
        uses = schema.uses(legacy, contracts) if legacy and legacy.is_dir() else {}
        if legacy and legacy.is_dir():
            jobs, routes = what_runs(legacy)
            written = {p.relative_to(legacy).as_posix().upper(): p.relative_to(legacy).as_posix() for p in legacy.rglob("*") if p.is_file()}
    else:
        uses = data_contracts.uses(legacy) if legacy and legacy.is_dir() else {}
    domain_of = {f: d for d in requirements.get("domains") or [] for f in d.get("functions") or []}
    names = requirements.get("names") or {}
    found = []
    for fid, body in (requirements.get("functions") or {}).items():
        page = page_of(fid)
        domain = domain_of.get(fid) or {}
        for cap in body.get("capabilities") or []:
            key = f"{page}#{cap['number']}"
            reqs = cap.get("requirements") or []
            rule_keys = list(dict.fromkeys(k for q in reqs for k in q.get("rules") or []))
            mine = [rules[k] for k in rule_keys if k in rules]
            codes = {f"{page}/{q['code']}" for q in reqs}
            screens, journey_ids = screens_for(key, codes, set(rule_keys), modern, journeys)
            context = context_screens(key, screens, modern, journeys)
            shown = {x["id"] for x in screens} | {x["id"] for x in context}
            # every screen of the capability's journeys, in order, as the model step reads them: unchanged by the review's
            # split into specified and context screens, so a saved answer still fits
            titles = [x.get("title", "") for x in modern.get("screens") or [] if x["id"] in shown]
            programs = sorted({str(r.get("program", "")).upper() for r in mine if r.get("program")})
            if contracts is not None:  # the files the rules cite: a mapper's SQL names the tables a controller's rule reads (L1-09)
                programs += sorted({str(e).split(":")[0].upper() for r in mine for e in r.get("evidence") or []} - set(programs))
            books: dict[str, dict[str, Any]] = {}
            for p in programs:
                for b, role in (uses.get(p) or {}).items():
                    entry = books.setdefault(b, {"copybook": b, "role": role, "programs": []})
                    entry["programs"].append(written.get(p, p))
                    if role in PERSISTENT:
                        entry["role"] = role
            criteria = example_criteria(reqs, rules)
            covered = {c for x in criteria for c in x["requirements"]}
            shared = [{"example": x["example"], "rule": x["rules"][0], "given": x["given"], "then": x["then"], "requirements": x["requirements"]}
                      for x in criteria if x.get("example")]
            placing = {"shared_examples": shared,
                       "example_covered": sorted({c for x in criteria if not x.get("example") for c in x["requirements"]})} if shared else {}
            found.append({
                "key": key, "function": fid, "function_name": (names.get(fid) or {}).get("name", fid), "domain": domain.get("name", "No domain"),
                "domain_key": domain.get("key", ""), "number": cap["number"], "title": cap.get("title", ""), "story": cap.get("story", ""),
                "risk": cap.get("risk", ""), "touches": cap.get("touches") or [],
                "status": "final" if signed.get(page) else "draft", "signed_off": signed.get(page) or [],
                "runs_as": runs_as(mine, online, jobs, routes),
                "requirements": [{"key": f"{page}/{q['code']}", "code": q["code"], "kind": q.get("kind", ""), "pattern": q.get("pattern", ""), "text": q["text"],
                                  "rules": q.get("rules") or [], "class": requirement_class([rules[k] for k in q.get("rules") or [] if k in rules]),
                                  **({"exempt": why} if (why := exempt([rules[k] for k in q.get("rules") or [] if k in rules])) else {})} for q in reqs],
                "rules": [{"key": r["key"], "name": r.get("name", ""), "kind": r.get("kind", ""), "class": class_for(r),
                           **({"mechanics": mechanics_of(r)} if class_for(r) == LEGACY else {}),
                           "confidence": r.get("confidence", ""), "decision": r.get("decision", ""), "program": r.get("program", ""), "text": r["text"],
                           "examples": r.get("examples") or [], "evidence": r.get("evidence") or []} for r in mine],
                "acceptance": criteria,
                "needs_criteria": [q["code"] for q in reqs if q["code"] not in covered and not exempt([rules[k] for k in q.get("rules") or [] if k in rules])],
                "technical_rules": [r["key"] for r in mine if r.get("kind") == "technical"],
                **placing,
                "screens": screens, "journeys": journey_ids, "context_screens": context, "screen_titles": titles,
                "contracts": sorted(books.values(), key=lambda b: (b["role"] not in PERSISTENT, b["copybook"])),
                "tables": cap.get("tables") or [],
                "questions": questions_for(rule_keys, rules, sme, cap.get("questions") or []),
            })
    return {"specs": found, "rules": rules, "books": sorted({b["copybook"] for s in found for b in s["contracts"]})}


# ---- the model's part --------------------------------------------------------------------------------------------------

def batches(specs: list[dict[str, Any]]) -> list[tuple[str, list[dict[str, Any]]]]:
    """Per function, in batches of capabilities; a function with nothing to write needs a summary still."""
    by_fn: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for s in specs:
        by_fn[s["function"]].append(s)
    found = []
    for fid, mine in by_fn.items():
        for i in range(0, len(mine), BATCH):
            found.append((f"{fid}#{i // BATCH + 1}" if len(mine) > BATCH else fid, mine[i:i + BATCH]))
    return found


def batch_input(mine: list[dict[str, Any]]) -> dict[str, Any]:
    first = mine[0]
    return {"function": first["function_name"], "domain": first["domain"], "capabilities": [{
        "key": s["key"], "title": s["title"], "story": s["story"], "runs_as": s["runs_as"],
        "requirements": [{"code": q["code"], "text": q["text"], "rules": q["rules"]} for q in s["requirements"]],
        "rules": [{"key": r["key"], "kind": r["kind"], "name": r["name"], "text": r["text"][:400]} for r in s["rules"]],
        "screens": s.get("screen_titles", [x["title"] for x in s["screens"]]),
        "needs_criteria": s["needs_criteria"], "technical_rules": s["technical_rules"],
        **{k: s[k] for k in ("shared_examples", "example_covered") if k in s}} for s in mine]}


def batch_parts(data: dict[str, Any]) -> dict[str, str]:
    """What a batch was made from, piece by piece, so a round can say why it was redone."""
    from reframe.design import rounds
    caps = data["capabilities"]
    return rounds.parts({"requirements": [c["requirements"] for c in caps], "rules": [c["rules"] for c in caps], "screens": [c["screens"] for c in caps],
                         "capabilities": [{k: c[k] for k in ("key", "title", "story", "runs_as", "needs_criteria", "technical_rules")} for c in caps],
                         **{k: v for k, v in data.items() if k not in ("capabilities", "function", "domain")}}, METHOD)


def problems(answer: dict[str, Any] | None, data: dict[str, Any]) -> list[str]:
    if not isinstance(answer, dict):
        return ["no answer"]
    found = []
    caps = {c["key"]: c for c in data["capabilities"]}
    given: dict[str, int] = defaultdict(int)
    for a in answer.get("capabilities") or []:
        key = a.get("key", "")
        given[key] += 1
        cap = caps.get(key)
        if not cap:
            found.append(f'capability "{key}" is not listed')
            continue
        if not str(a.get("summary", "")).strip():
            found.append(f"{key}: the summary is empty")
        behind = {q["code"]: set(q["rules"]) for q in cap["requirements"]}
        met = set()
        for i, x in enumerate(a.get("acceptance") or [], 1):
            code = x.get("requirement", "")
            if code not in behind:
                found.append(f'{key}: acceptance criterion {i} names requirement "{code}", which is not one of this capability')
                continue
            wrong = [k for k in x.get("rules") or [] if k not in behind[code]]
            if not x.get("rules") or wrong:
                found.append(f"{key}: acceptance criterion {i} for {code} must cite that requirement's own rules" + (f' (not {", ".join(wrong)})' if wrong else ""))
                continue
            if not all(str(x.get(p, "")).strip() for p in ("given", "when", "then")):
                found.append(f"{key}: acceptance criterion {i} for {code} needs a given, a when and a then")
                continue
            met.add(code)
        for code in cap["needs_criteria"]:
            if code not in met:
                found.append(f"{key}: requirement {code} has no acceptance criterion")
        codes = {q["code"] for q in cap["requirements"]}
        named: set[str] = set()
        for i, n in enumerate(a.get("needs") or [], 1):
            cited = set(n.get("requirements") or [])
            if not str(n.get("text", "")).strip():
                found.append(f"{key}: business need {i} is empty")
            if not cited or cited - codes:
                found.append(f"{key}: business need {i} must name one or more of this capability's requirements"
                             + (f' (not {", ".join(sorted(cited - codes))})' if cited - codes else ""))
            named |= cited & codes
        for code in sorted(codes - named):
            found.append(f"{key}: requirement {code} is named by no business need")
        into = str(a.get("folds_into") or "")
        if into and (into == key or into not in caps):
            found.append(f'{key}: folds into "{into}", which is not another capability listed here')
        if cap.get("shared_examples"):  # P4-16: each such example sits only under the requirements its case tests
            shared = {x["example"]: set(x["requirements"]) for x in cap["shared_examples"]}
            placed: dict[str, int] = defaultdict(int)
            shown = set(cap.get("example_covered") or []) | met
            for x in a.get("placement") or []:
                ex, codes = x.get("example", ""), set(x.get("requirements") or [])
                if ex not in shared:
                    found.append(f'{key}: placement names example "{ex}", which is not one of this capability\'s shared examples')
                    continue
                placed[ex] += 1
                if not codes or codes - shared[ex]:
                    found.append(f"{key}: example {ex} must be placed under one or more of its own requirements ({', '.join(sorted(shared[ex]))})")
                    continue
                shown |= codes
            for ex in shared:
                if placed[ex] != 1:
                    found.append(f"{key}: example {ex} is placed {placed[ex]} times, not once")
            for code in sorted({c for codes in shared.values() for c in codes} - shown):
                found.append(f"{key}: requirement {code} has no acceptance criterion once its shared examples are placed")
        technical = set(cap["technical_rules"])
        noted = set()
        for n in a.get("design_notes") or []:
            if n.get("rule") not in technical:
                found.append(f'{key}: design note on "{n.get("rule")}", which is not one of this capability\'s technical rules')
            elif str(n.get("note", "")).strip():
                noted.add(n["rule"])
        for k in cap["technical_rules"]:
            if k not in noted:
                found.append(f"{key}: technical rule {k} has no design note")
    folding = {str(a.get("key", "")): str(a.get("folds_into") or "") for a in answer.get("capabilities") or [] if a.get("folds_into")}
    for key, into in folding.items():
        if folding.get(into):
            found.append(f'{key}: folds into "{into}", which itself folds into "{folding[into]}"; fold into the capability that is built')
    for key in caps:
        if given.get(key, 0) == 0:
            found.append(f"capability {key} is not answered")
        elif given[key] > 1:
            found.append(f"capability {key} is answered {given[key]} times")
    return found


# ---- the specification, checked ----------------------------------------------------------------------------------------

def finish(spec: dict[str, Any], written: dict[str, Any] | None) -> dict[str, Any]:
    """A specification with the model's parts added, and its acceptance criteria numbered."""
    written = written or {}
    out = {k: v for k, v in spec.items() if k not in ("needs_criteria", "technical_rules", "screen_titles", "shared_examples", "example_covered")}
    out["summary"] = written.get("summary", "")
    placed = {x.get("example"): x.get("requirements") or [] for x in written.get("placement") or []}
    examples = []
    for before in spec["acceptance"]:
        x = {k: v for k, v in before.items() if k != "example"}
        codes = [c for c in placed.get(before.get("example"), []) if c in before["requirements"]]
        if codes:  # the requirements its case tests (P4-16); with no placement, every requirement its rule is behind
            x["requirements"] = codes
        examples.append(x)
    criteria = examples + [{"requirements": [x["requirement"]], "rules": x.get("rules") or [], "given": x["given"], "when": x["when"],
                                            "then": x["then"], "from": "written from the rule"} for x in written.get("acceptance") or []
                                           if x.get("requirement") in {q["code"] for q in spec["requirements"]}]
    for i, x in enumerate(criteria, 1):
        x["id"] = f"AC-{i:02d}"
        x["key"] = f"{spec['key']}/AC-{i:02d}"
    out["acceptance"] = criteria
    out["design_notes"] = [{"rule": n["rule"], "note": n["note"]} for n in written.get("design_notes") or [] if n.get("rule") in spec["technical_rules"]]
    by_code = defaultdict(list)
    for x in criteria:
        for code in x["requirements"]:
            by_code[code].append(x["id"])
    for q in out["requirements"]:
        q["criteria"] = by_code.get(q["code"], [])
    out["gaps"] = sum(len(t.get("gaps") or []) for t in spec["tables"])
    # P4-15: the business needs, each citing the requirements it restates and their rules; the legacy wording stays as built today
    own = {q["code"]: q for q in out["requirements"]}
    needs: list[dict[str, Any]] = []
    for x in written.get("needs") or []:
        cited = [c for c in dict.fromkeys(x.get("requirements") or []) if c in own]
        if str(x.get("text", "")).strip() and cited:
            needs.append({"id": f"N-{len(needs) + 1:02d}", "text": str(x["text"]).strip(), "requirements": cited,
                          "rules": list(dict.fromkeys(k for c in cited for k in own[c]["rules"]))})
    out["needs"] = needs
    for q in out["requirements"]:
        q["needs"] = [n["id"] for n in needs if q["code"] in n["requirements"]]
    out["folds_into"] = str(written.get("folds_into") or "")
    return out


def fold(specs: list[dict[str, Any]]) -> None:
    """P4-15: a capability that only moves data for another is built as part of it. Each says so: the folded one names the
    one it is built in, and that one lists what it folds in. A fold into an unknown or folded capability is dropped."""
    by_key = {s["key"]: s for s in specs}
    for s in specs:  # first the folds into nothing known, or into itself...
        target = by_key.get(s.get("folds_into") or "")
        if not target or target is s:
            s["folds_into"] = ""
    chained = {s["key"] for s in specs if s.get("folds_into") and by_key[s["folds_into"]].get("folds_into")}
    for s in specs:  # ...then, all at once, the folds into a capability that folds itself: the result is the same in any order
        if s["key"] in chained:
            s["folds_into"] = ""
    for s in specs:
        s["folded_in"] = [x["key"] for x in specs if x.get("folds_into") == s["key"]]


def check(spec: dict[str, Any], source: dict[str, Any], rules: dict[str, Any], screens: set[str], books: dict[str, Any]) -> list[str]:
    """Every requirement, rule, screen and copybook a specification cites exists; every requirement of the capability is
    in it, with an acceptance criterion; every technical rule has a design note."""
    key, found = spec["key"], []
    wanted = {q["code"] for q in source.get("requirements") or []}
    have = {q["code"] for q in spec["requirements"]}
    found += [f"{key}: requirement {c} is not in the specification" for c in sorted(wanted - have)]
    for q in spec["requirements"]:
        found += [f"{key}: {q['code']} cites rule {k}, which does not exist" for k in q["rules"] if k not in rules]
        if not q["criteria"] and not q.get("exempt"):
            found.append(f"{key}: {q['code']} has no acceptance criterion")
    for x in spec["acceptance"]:
        found += [f"{key}: {x['id']} cites rule {k}, which does not exist" for k in x["rules"] if k not in rules]
    found += [f"{key}: screen {s['id']} does not exist" for s in spec["screens"] if s["id"] not in screens]
    found += [f"{key}: copybook {b['copybook']} is not a contract" for b in spec["contracts"] if b["copybook"] not in books]
    for t in spec["tables"]:
        found += [f"{key}: decision table \"{t.get('title', '')}\" cites rule {r['rule']}, which does not exist" for r in t.get("rows") or []
                  if r.get("rule") and r["rule"] not in rules]
    if spec.get("needs"):  # P4-15: every requirement restated as a business need, each need citing real ones
        cited = {c for n in spec["needs"] for c in n["requirements"]}
        found += [f"{key}: {q['code']} is in no business need" for q in spec["requirements"] if q["code"] not in cited]
        found += [f"{key}: business need {n['id']} cites requirement {c}, which is not in the specification" for n in spec["needs"]
                  for c in n["requirements"] if c not in have]
    noted = {n["rule"] for n in spec["design_notes"]}
    found += [f"{key}: technical rule {r['key']} has no design note" for r in spec["rules"] if r["kind"] == "technical" and r["key"] not in noted]
    return found


# ---- run ---------------------------------------------------------------------------------------------------------------

def stack_of(folder, stack: str | None) -> dict[str, Any] | None:
    """The target stack: the one given now (recorded with when), or the one recorded before; never a default."""
    from reframe.core.runfolder import iso
    if stack:
        given = {"stack": stack, **data_contracts.parse_stack(stack), "given_by": "the engineer (--stack)", "at": iso()}
        before = folder.load(STACK) or {}
        if before.get("stack") != stack:
            folder.save(STACK, given)
        return folder.load(STACK)
    return folder.load(STACK) or None


def run(folder, claude, stack: str | None = None, more=None, plan_only: bool = False, signoffs: list[dict[str, Any]] | None = None,
        screenless: bool = False) -> dict[str, Any]:
    """D6. `more(name, data)` gives a batch's extra input for a round (the decisions that name its capabilities);
    `signoffs` adds sign-offs read in the round; `plan_only` says what would be redone, and why, without a step."""
    from reframe.claude.steps import stop_for
    from reframe.design import rounds
    from reframe.claude.workspace import paths
    places = paths(folder)
    project = folder.state["project"]
    if not (folder.load("outputs/reconcile/requirements.json") or {}).get("functions"):
        raise ValueError("run the reconciliation first")
    if not screenless and not folder.load("design/modern.json"):  # a codebase with no screens has none to wait for (L1-04)
        raise ValueError("run the screen inventory, the flow, the journeys and the modern screens first")
    target = stack_of(folder, None if plan_only else stack)
    types = data_contracts.stack_types(target)
    from reframe.source import profile
    stack_profile = profile.of_run(folder)
    schema_problems: list[str] = []
    if stack_profile.get("family", "mainframe") == "mainframe":
        built = assemble(folder, places["legacy"], signoffs)
        books = data_contracts.contracts(places["legacy"], set(built["books"]), types)
    else:  # the schema with no model and the entities by a checked step (L1-06)
        from reframe.design import schema
        read = schema.read(folder, None if plan_only else claude, places["legacy"], stack_profile, types)
        schema_problems = [f"data contracts: {p}" for p in read["problems"]]
        built = assemble(folder, places["legacy"], signoffs, read["contracts"])
        books = {name: c for name, c in read["contracts"].items() if name in set(built["books"])}
    if not plan_only:
        folder.save(CONTRACTS, {"stack": target, "notes": types["notes"], "contracts": books})
    saved = folder.load(FILE, {}) or {}
    kept, log = saved.get("batches") or {}, saved.get("log") or []
    folder_in = places["analysis"] / "reframe" / "design"
    folder_in.mkdir(parents=True, exist_ok=True)
    stopped: list[Any] = []
    lock, todo, why = threading.Lock(), [], []
    plan = batches(built["specs"])
    for name, mine in plan:
        data = batch_input(mine)
        data.update(more(name, data) if more else {})
        digest = _hash([data, METHOD])
        before = kept.get(name) or {}
        if before.get("hash") != digest or before.get("problems"):
            todo.append((name, data, digest))
            why.append((name, rounds.changed(before or None, batch_parts(data)) if before.get("hash") != digest else ["problems"]))
        elif before and not before.get("parts") and not plan_only:  # kept, but made before rounds recorded its pieces (P4-10)
            before["parts"] = batch_parts(data)
    told = rounds.summary(why, [n for n, _ in plan if n not in {x[0] for x in todo}])
    if plan_only:
        return {"round": told}

    def one(item) -> None:
        name, data, digest = item
        if stopped:
            return
        safe = slug(name)[:50] + "-" + hashlib.sha256(name.encode()).hexdigest()[:6]  # unique: batches of one function share a long name
        path = folder_in / f"specs-{safe}.json"
        path.write_text(json.dumps(data, indent=1))
        from reframe.source import profile
        prompt = profile.in_words(PROMPT, profile.of_run(folder)).format(input=f"analysis/{project}/{path.relative_to(places['analysis']).as_posix()}", legacy=f"legacy/{project}")
        answer, wrong, attempts = None, ["no answer"], 0
        for attempt in (1, 2):
            attempts = attempt
            step = claude.run(f"specs-{safe}{'-retry' if attempt == 2 else ''}",
                              prompt if attempt == 1 else prompt + "\n\n" + RETRY.format(problems="\n".join(f"- {p}" for p in wrong[:80])),
                              timeout=3600, schema=SCHEMA)
            with lock:
                log.append({"batch": name, "attempt": attempt, **{k: v for k, v in step.as_json().items() if k in ("ok", "seconds", "tokens", "cost_usd", "problem")}})
            if not step.ok:
                if step.problem in ("limit", "signin"):
                    with lock:
                        stopped.append(step)
                    return
                wrong = [f"the step did not finish ({step.problem})"]
                continue
            answer = claude.structured(step)
            wrong = problems(answer, data)
            if not wrong:
                break
        with lock:
            kept[name] = {"hash": digest, "parts": batch_parts(data), "attempts": attempts, "capabilities": [c["key"] for c in data["capabilities"]],
                          "answer": {a.get("key"): a for a in (answer or {}).get("capabilities") or [] if isinstance(a, dict)}, "problems": wrong}
            folder.save(FILE, {"batches": kept, "log": log})

    with ThreadPoolExecutor(max_workers=PARALLEL) as pool:
        list(pool.map(one, todo))
    folder.save(FILE, {"batches": kept, "log": log})
    if stopped:
        raise stop_for(stopped[0], "the final specifications")
    written = {k: a for name, _ in plan for k, a in ((kept.get(name) or {}).get("answer") or {}).items()}
    requirements = folder.load("outputs/reconcile/requirements.json") or {}
    sources = {f"{page_of(fid)}#{c['number']}": c for fid, body in requirements["functions"].items() for c in body.get("capabilities") or []}
    screen_ids = {s["id"] for s in (folder.load("design/modern.json") or {}).get("screens") or []}
    specs, found = [], []
    for spec in built["specs"]:
        done = finish(spec, written.get(spec["key"]))
        found += check(done, sources[spec["key"]], built["rules"], screen_ids, books)
        specs.append(done)
    fold(specs)
    folder.path(SPECS).mkdir(parents=True, exist_ok=True)
    for old in folder.path(SPECS).glob("*.json"):
        old.unlink()
    for s in specs:
        folder.save(f"{SPECS}/{slug(s['function'])}-{s['number']}.json", s)
    batch_problems = [f"{name}: {p}" for name, _ in plan for p in (kept.get(name) or {}).get("problems") or []]
    value = {"batches": kept, "log": log, "stack": target, "stack_notes": types["notes"],
             "specs": [{k: s[k] for k in ("key", "function", "function_name", "domain", "number", "title", "status", "runs_as")} for s in specs],
             "counts": counts(specs, books),
             "problems": batch_problems + schema_problems + found,
             "steps": len(todo), "cost_usd": round(sum(x.get("cost_usd") or 0 for x in log), 2)}
    folder.save(FILE, value)
    from reframe.design import order
    folder.save(order.FILE, order.order(specs))  # the order of replacement (P4-12), from risk and what each touches
    value["full"] = specs
    value["contracts"] = books
    value["round"] = told
    return value


def counts(specs: list[dict[str, Any]], books: dict[str, Any]) -> dict[str, Any]:
    criteria = [x for s in specs for x in s["acceptance"]]
    return {"capabilities": len(specs), "final": sum(1 for s in specs if s["status"] == "final"), "draft": sum(1 for s in specs if s["status"] == "draft"),
            "requirements": sum(len(s["requirements"]) for s in specs), "rules": len({r["key"] for s in specs for r in s["rules"]}),
            "criteria": len(criteria), "from_examples": sum(1 for x in criteria if x["from"].startswith("worked")),
            "written": sum(1 for x in criteria if x["from"].startswith("written")), "design_notes": sum(len(s["design_notes"]) for s in specs),
            "needs": sum(len(s.get("needs") or []) for s in specs), "folded": sum(1 for s in specs if s.get("folds_into")),
            "contracts": len(books), "tables": sum(len(s["tables"]) for s in specs), "gaps": sum(s["gaps"] for s in specs),
            "questions": len({q["id"] or q["question"] for s in specs for q in s["questions"]}),
            "classes": {c: sum(1 for s in specs for r in s["rules"] if r["class"] == c) for c in CLASS_ORDER},
            "runs_as": {k: sum(1 for s in specs if s["runs_as"] == k) for k in ("online", "scheduled job", "online and scheduled job", "service", "library")}}


def main(argv: list[str] | None = None) -> int:
    import argparse
    from reframe.core.errors import Stop
    from reframe.core.runfolder import find_run
    from reframe.design import designpage
    from reframe.reconcile.pipeline import claude_code
    parser = argparse.ArgumentParser(prog="python -m reframe.design.specs", description="The final specifications (P4-07)")
    parser.add_argument("--run", help="the run (default: the latest run)")
    parser.add_argument("--stack", help='the target stack, "<front end>; <back end>; <data>"; recorded in the run')
    parser.add_argument("--auth", choices=("subscription", "api-key", "bedrock"), default="subscription")
    args = parser.parse_args(argv)
    folder = find_run(args.run)
    from reframe.claude import preflight
    report = preflight.check(args.auth)
    if not report.ok:
        print(report.problems())
        return 2
    try:
        value = run(folder, claude_code(folder, args.auth), args.stack)
    except Stop as stop:
        print(stop.message)
        return 3
    page = designpage.draw(folder, value)
    print(json.dumps({"counts": value["counts"], "stack": (value["stack"] or {}).get("stack"), "problems": value["problems"][:20],
                      "problem_count": len(value["problems"]), "steps": value["steps"], "cost_usd": value["cost_usd"], "page": str(page)}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
