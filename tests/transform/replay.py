"""Replay recorded AWS Transform conversations through today's driver: python -m tests.transform.replay [--live] [name ...].

Each fixture in tests/transform/conversations/ is one run's chat as AWS wrote it. For every message AWS finished, the
replay shows the driver the conversation up to that message, with the job's status and plan as the run saw them, polls
once, and records what the driver does now: sends a reply, notes a notice, or stops for the person. Beside it is what
the run did then. A run that needed a person is a run that could not go on alone, so the count to watch is "person".

Messages that reach the Claude fallback use Claude's reading recorded on the run, put through today's checks, so the
replay is free and the same every time. A message the run never asked Claude about counts as "unread": it needs a
reading. With --live (or REFRAME_REPLAY_LIVE=1) those, and every other fallback question, are asked of Claude for real,
which costs a little of the subscription's usage.

What it does not replay: the review forms (tasks), and AWS's replies to what the driver sends now when that differs
from what the run sent then (the recorded conversation goes on as it happened).
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from reframe.core.runfolder import Changes, new_run
from reframe.transform import fallback
from reframe.transform.answers import Question
from reframe.transform.driver import Driver
from tests.transform.fake_transform import FakeApi, FakeClient

CONVERSATIONS = Path(__file__).parent / "conversations"


@dataclass
class Turn:
    message: str
    at: str
    asked: str
    then: str
    now: str
    detail: str = ""


@dataclass
class Replay:
    name: str
    turns: list[Turn] = field(default_factory=list)
    unread: list[str] = field(default_factory=list)

    def count(self, which: str, outcome: str) -> int:
        return sum(1 for t in self.turns if getattr(t, which) == outcome)


def names() -> list[str]:
    return sorted(p.stem for p in CONVERSATIONS.glob("*.json"))


def load(name: str) -> dict[str, Any]:
    return json.loads((CONVERSATIONS / f"{name}.json").read_text())


def seconds(at: str) -> float:
    return datetime.fromisoformat(at.replace("Z", "+00:00")).timestamp()


def _final(m: dict[str, Any]) -> bool:
    return m.get("messageOrigin") == "SYSTEM" and (m.get("processingInfo") or {}).get("messageType") in ("FINAL_RESPONSE", None) \
        and bool(m.get("text") or m.get("interactions"))


def _then(fixture: dict[str, Any], index: int) -> tuple[str, str]:
    """What the run did with the message at `index`: the run's own reply before AWS's next message, or its record."""
    messages = fixture["messages"]
    message = messages[index]
    for later in messages[index + 1:]:
        if later.get("messageOrigin") == "USER":
            how = fixture["did"].get(message["messageId"], [])
            return ("person" if "answer_given" in how else "sent"), later.get("text", "")
        if _final(later):
            break
    how = fixture["did"].get(message["messageId"], [])
    if "question_waiting" in how:
        return "person", ""
    if "chat_noted" in how or "fallback_noted" in how:
        return "noted", ""
    return "nothing", ""


def replay(name: str, live: bool | None = None, fixture: dict[str, Any] | None = None, reader=None) -> Replay:
    """`fixture` replaces the recorded one (a reworded copy); `reader(folder, result)` makes the fallback's reader."""
    fixture = fixture if fixture is not None else load(name)
    live = bool(os.environ.get("REFRAME_REPLAY_LIVE")) if live is None else live
    result = Replay(name)
    with tempfile.TemporaryDirectory() as tmp:
        folder = new_run("replay", {"REFRAME_HOME": tmp})
        folder.update(project="replay")
        clock = [seconds(fixture["messages"][0]["createdAt"]) - 60]
        client, api = FakeClient(), FakeApi()
        driver = Driver(client, api, folder, Changes(folder, "replay"), workspace_id="ws-1", job_name="reframe-replay",
                        source_uri="s3://<bucket>/source/x.zip", mode="autonomous", clock=lambda: clock[0],
                        sleep=lambda s: clock.__setitem__(0, clock[0] + s))
        driver.fallback = reader(folder, result) if reader else fallback.for_run(folder) if live else _recorded(fixture, result)
        client.snapshots = [_snapshot("CREATED", [])]
        driver._ensure_job()
        for index, message in enumerate(fixture["messages"]):
            if not _final(message):
                continue
            at = message["createdAt"]
            clock[0] = max(clock[0], seconds(at)) + 30
            status = next((p["status"] for p in fixture["polls"] if p["at"] >= at), fixture["polls"][-1]["status"] if fixture["polls"] else "EXECUTING")
            steps = next((p["steps"] for p in reversed(fixture["plans"]) if p["seen_after"] and p["seen_after"] <= at),
                         fixture["plans"][0]["steps"] if fixture["plans"] else [])
            client.snapshots = [_snapshot(status, steps)]
            api._messages = [m for m in fixture["messages"][: index + 1]]
            sent_before = len(api.sent)
            driver.poll_once()
            then, then_text = _then(fixture, index)
            pending = folder.load("question.json") or {}
            if len(api.sent) > sent_before:
                now, detail = "sent", api.sent[-1]["text"]
            elif pending.get("id") == message["messageId"]:
                now, detail = "person", pending.get("text", "").rsplit("(Reframe's fallback sent nothing: ", 1)[-1].rstrip(")")
            elif any(e in _events(folder, message["messageId"]) for e in ("chat_noted", "fallback_noted")):
                now, detail = "noted", ""
            else:
                now, detail = "nothing", ""
            result.turns.append(Turn(message["messageId"], at, _headline(message), then, now, detail if now != "sent" or detail != then_text else "same as then"))
    return result


def _recorded(fixture: dict[str, Any], result: Replay):
    def reading(question: Question, messages: list[dict[str, Any]], plan: Any, texts: dict[str, str], phase=None):
        reply = fixture["readings"].get(question.id)
        if reply is None:
            result.unread.append(question.id)
            return None, "no reading of this message was recorded (replay with --live to ask Claude)", ""
        return fallback.check(reply, question, texts, phase[1] if phase else None)
    return reading


def _snapshot(status: str, steps: list[dict[str, Any]]) -> dict[str, Any]:
    return {"job": {"job": {"statusDetails": {"status": status}}}, "plan": {"steps": steps}, "tasks": {"hitlTasks": []}}


def _events(folder, message_id: str) -> list[str]:
    path = folder.path("events.jsonl")
    if not path.exists():
        return []
    return [e.get("event") for e in map(json.loads, path.read_text().splitlines()) if e.get("message") == message_id or e.get("id") == message_id]


def _headline(message: dict[str, Any]) -> str:
    lines = [line.strip() for line in str(message.get("text") or "").splitlines() if line.strip()]
    return (lines[-1] if lines else "(choices)")[:110]


def quiet(outcome: str) -> str:
    """Noted and nothing are the same to the job: no reply, and no one asked."""
    return "quiet" if outcome in ("noted", "nothing") else outcome


def main(argv: list[str]) -> int:
    live = "--live" in argv
    chosen = [a for a in argv if not a.startswith("--")] or names()
    for name in chosen:
        result = replay(name, live)
        print(f"\n{name}: person stops then {result.count('then', 'person')}, now {result.count('now', 'person')}"
              + (f"; {len(result.unread)} messages need a reading (--live)" if result.unread else ""))
        for t in result.turns:
            mark = "  " if quiet(t.then) == quiet(t.now) else "* "
            print(f"{mark}{t.at[11:19]}  then {t.then:7} now {t.now:7}  {t.asked}" + (f"\n{'':31}{t.detail[:140]}" if t.detail and t.detail != "same as then" else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
