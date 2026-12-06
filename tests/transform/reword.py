"""AWS Transform words its chat differently on every run. This checks that Reframe's decisions do not depend on the
wording: python -m tests.transform.reword [--variants N] [name ...].

For each recorded conversation, Claude rewords every message Reframe acts on (a question it answers, a notice it notes,
a question it leaves to the person) the way AWS's own assistant might on another run: the same meaning, facts, numbers
and options, in other sentences and layouts. Each reworded conversation is then replayed through today's driver with
Claude's fallback reading the new wordings for real, and every decision is compared with the one on the recorded words.

The rewordings and Claude's readings of them are kept in tests/transform/conversations/reworded/<name>.json, so
tests/transform/test_replay.py checks them offline afterwards, at no cost. Running this costs a little of the Claude
subscription's usage: one call per conversation to reword, and one short reading per reworded message no rule knows.
"""
from __future__ import annotations

import copy
import json
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from typing import Any

from reframe.core.runfolder import new_run
from reframe.transform import fallback
from tests.transform import replay

REWORDED = replay.CONVERSATIONS / "reworded"
ACTED_ON = ("sent", "noted", "person")
SCHEMA = {"type": "object", "required": ["messages"], "properties": {"messages": {"type": "array", "items": {
    "type": "object", "required": ["id", "variants"],
    "properties": {"id": {"type": "string"}, "variants": {"type": "array", "items": {"type": "string"}}}}}}}
PROMPT = """These are messages from AWS Transform's chat assistant, from one run of a mainframe modernization job. On every run the
assistant words its messages differently. Write {n} other versions of each message, as the same assistant might write it on
another run.

Each version must keep exactly what the message means: the same facts and numbers, the same question if it asks one, and the
same options if it offers any, each option doing the same thing (you may reorder the options, number or bullet them, bold their
labels or not, and word the labels differently). A message that asks nothing must still ask nothing. Change the sentences, their
order, the closing line and the layout freely, and make the {n} versions differ from each other. Never add an option, a question
or a fact, and never drop one.

Answer only with the JSON: for each message, its id and its {n} versions.

The messages:
{messages}"""


def acted_on(name: str) -> dict[str, str]:
    """The messages of a conversation that Reframe acts on today, with what it does, from the offline replay."""
    fixture = replay.load(name)
    plain = {m["messageId"]: m for m in fixture["messages"]}
    return {t.message: t.now for t in replay.replay(name, live=False).turns
            if t.now in ACTED_ON and not plain[t.message].get("interactions") and len(plain[t.message].get("text") or "") <= 3000}


def _claude(tmp: str):
    folder = new_run("reword", {"REFRAME_HOME": tmp})
    folder.update(project="reword")
    return folder, fallback._claude(folder, "subscription")


def reword(name: str, ids: list[str], n: int) -> dict[str, list[str]]:
    fixture = replay.load(name)
    texts = {m["messageId"]: m["text"] for m in fixture["messages"] if m["messageId"] in ids}
    listing = "\n\n".join(f"id: {i}\n<<<\n{t}\n>>>" for i, t in texts.items())
    with tempfile.TemporaryDirectory() as tmp:
        _, claude = _claude(tmp)
        step = claude.run(f"reword-{name}", PROMPT.format(n=n, messages=listing), timeout=1800, schema=SCHEMA)
        found = claude.structured(step) if step.ok else None
    if not isinstance(found, dict):
        raise SystemExit(f"{name}: the rewording step did not finish ({step.problem or step.text[-300:]})")
    return {m["id"]: list(m["variants"])[:n] for m in found["messages"] if m.get("id") in texts and m.get("variants")}


def live_reader(store: dict[str, Any]):
    """The fallback reading reworded messages for real, each reading kept for the offline test."""
    def make(folder, result):
        made: dict[str, Any] = {}

        def reading(question, messages, plan, texts, phase=None):
            if "claude" not in made:
                made["claude"] = fallback._claude(folder, "subscription")
            reply = fallback.ask(made["claude"], folder.root / "aws-fallback", question, messages, plan, phase)
            if reply is None:
                result.unread.append(question.id)
                return None, fallback.NotRead("the reading did not finish (Claude's usage limit, or a failure)"), ""
            store[question.id] = reply
            return fallback.check(reply, question, texts, phase[1] if phase else None)
        return reading
    return make


def recorded_reader(readings: dict[str, Any]):
    def make(folder, result):
        def reading(question, messages, plan, texts, phase=None):
            reply = readings.get(question.id)
            if reply is None:
                result.unread.append(question.id)
                return None, fallback.NotRead("no reading of this wording was recorded"), ""
            return fallback.check(reply, question, texts, phase[1] if phase else None)
        return reading
    return make


def variant_fixture(name: str, texts: dict[str, str]) -> dict[str, Any]:
    fixture = copy.deepcopy(replay.load(name))
    for m in fixture["messages"]:
        if m["messageId"] in texts:
            m["text"] = texts[m["messageId"]]
    fixture["readings"] = {k: v for k, v in fixture["readings"].items() if k not in texts}  # those read the recorded words
    return fixture


def differences(name: str, result: replay.Replay) -> list[str]:
    """Each message whose decision on the reworded words is not the one on the recorded words."""
    before = {t.message: t for t in replay.replay(name, live=False).turns}
    out = []
    for t in result.turns:
        was = before.get(t.message)
        # a stop the recorded words had and the reworded ones do not is no regression; anything else that changes is
        if was is not None and replay.quiet(was.now) != replay.quiet(t.now) and was.now != "person":
            out.append(f"{t.at[11:19]} recorded words: {was.now}; reworded: {t.now}  {t.asked}" + (f"  [{t.detail[:160]}]" if t.detail else ""))
    return out


def check(name: str, n: int) -> dict[str, Any]:
    ids = list(acted_on(name))
    variants = reword(name, ids, n)
    runs = []

    def one(k: int) -> dict[str, Any]:
        texts = {i: v[k] for i, v in variants.items() if len(v) > k}
        store: dict[str, Any] = {}
        result = replay.replay(name, fixture=variant_fixture(name, texts), reader=live_reader(store))
        return {"texts": texts, "readings": store, "differences": differences(name, result), "unread": result.unread}
    with ThreadPoolExecutor(max_workers=n) as pool:
        runs = list(pool.map(one, range(n)))
    REWORDED.mkdir(exist_ok=True)
    path = REWORDED / f"{name}.json"
    kept = json.loads(path.read_text())["variants"] if path.exists() else []  # earlier rounds stay, as tests
    path.write_text(json.dumps({"source": name, "variants": kept + [{"texts": r["texts"], "readings": r["readings"]} for r in runs]},
                               indent=1, ensure_ascii=False) + "\n")
    return {"name": name, "messages": len(variants), "runs": runs}


def main(argv: list[str]) -> int:
    n = int(argv[argv.index("--variants") + 1]) if "--variants" in argv else 3
    chosen = [a for a in argv if not a.startswith("--") and not a.isdigit()] or replay.names()
    total = 0
    for name in chosen:
        found = check(name, n)
        print(f"\n{name}: {found['messages']} messages reworded {n} ways")
        for k, run in enumerate(found["runs"], 1):
            total += len(run["differences"])
            print(f"  version {k}: {len(run['differences'])} decisions changed" + (f", {len(run['unread'])} not read" if run["unread"] else ""))
            for line in run["differences"]:
                print(f"    {line}")
    print(f"\n{total} decisions changed in all")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
