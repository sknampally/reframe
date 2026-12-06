"""Turn a run's AWS Transform chat into a replay fixture: python -m tests.transform.conversations.extract <run folder> <name>.

The fixture keeps what the driver reads to decide a reply: every chat message in order (AWS's and the run's), the job's
status at each poll, the plan steps of the run's snapshots, Claude's recorded readings of the messages that reached the
fallback, and what the run did with each message. Everything that names the account, the run's resources, the machine
or the time zone is replaced with the publish cleaner's placeholders, so the fixture can be committed.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from reframe.core.runfolder import RunFolder
from reframe.report.publish import Cleaner

HERE = Path(__file__).parent
OTHER_RUNS = re.compile(r"\breframe-[a-z0-9-]*?-[0-9a-f]{6}(?:-[a-z0-9-]+)?\b")  # another run's resources (a reused run's bucket)
CONSOLE = re.compile(r"https://[a-z0-9.-]*console\.aws\.amazon\.com/[^\s)\]]*")


def utc(at: str) -> str:
    """AWS's local timestamps as UTC, so the fixture says nothing of where the run was made; the order is kept."""
    text = str(at or "")
    try:
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return text
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def extract(root: Path) -> dict[str, Any]:
    folder = RunFolder(root)
    cleaner = Cleaner(folder)

    def clean(value: Any) -> Any:
        if isinstance(value, str):
            return OTHER_RUNS.sub("<run resource>", CONSOLE.sub("<console link>", cleaner.clean(value)))
        if isinstance(value, list):
            return [clean(v) for v in value]
        if isinstance(value, dict):
            return {k: clean(v) for k, v in value.items()}
        return value

    latest = folder.load("snapshots/latest.json") or {}
    raw = (latest.get("messages") or {}).get("messages") or []
    messages = [{"messageId": clean(str(m.get("messageId"))), "messageOrigin": m.get("messageOrigin"), "createdAt": utc(m.get("createdAt")),
                 "processingInfo": {"messageType": (m.get("processingInfo") or {}).get("messageType")},
                 "text": clean(m.get("text") or ""), **({"interactions": clean(m["interactions"])} if m.get("interactions") else {})}
                for m in raw]
    messages.sort(key=lambda m: m["createdAt"])
    events = [json.loads(line) for line in folder.path("events.jsonl").read_text().splitlines() if line.strip()]
    polls = [{"at": e["at"], "status": e["status"]} for e in events if e.get("event") == "poll"]
    plans = []
    for path in sorted(folder.path("snapshots").glob("[0-9]*.json")) + [folder.path("snapshots/latest.json")]:
        snap = json.loads(path.read_text())
        steps = [{"stepName": s.get("stepName"), "status": s.get("status")} for s in (snap.get("plan") or {}).get("steps") or []]
        at = max((utc(m.get("createdAt")) for m in (snap.get("messages") or {}).get("messages") or []), default="")
        plans.append({"seen_after": at, "steps": steps})
    readings = {}
    for path in sorted(folder.path("aws-fallback").glob("*-*.json")):
        record = json.loads(path.read_text())
        if isinstance(record.get("reply"), dict):
            readings[clean(path.stem)] = record["reply"]
    did = {}
    for e in events:
        kind, message = e.get("event"), e.get("message") or e.get("id")
        if kind in ("chat_noted", "fallback_noted", "fallback_answered", "fallback_waited", "question_waiting", "answer_given") and message:
            did.setdefault(clean(str(message)), []).append(kind)
    return {"messages": messages, "polls": polls, "plans": plans, "readings": readings, "did": did}


def main(argv: list[str]) -> int:
    root, name = Path(argv[0]), argv[1]
    fixture = {"about": " ".join(argv[2:]) or name, **extract(root)}
    left = Cleaner(RunFolder(root)).left(json.dumps(fixture))
    target = HERE / f"{name}.json"
    target.write_text(json.dumps(fixture, indent=1, ensure_ascii=False) + "\n")
    print(f"{target}: {len(fixture['messages'])} messages, {len(fixture['polls'])} polls, {len(fixture['readings'])} readings"
          + (f"; check by hand, the cleaner still finds {', '.join(left)}" if left else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
