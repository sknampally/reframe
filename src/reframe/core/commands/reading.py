"""Reading a run: `reframe status`, `events`, `report` and `compare`."""

from __future__ import annotations

import json
import subprocess
import sys
import time
from typing import Any

from reframe.core import commands
from reframe.core.errors import Outcome, Stop
from reframe.core.runfolder import RunFolder, claude_only

NEXT = {Outcome.WAITING_SIGNIN.value: "sign in with aws sso login --profile {profile}, then run reframe resume",
        Outcome.WAITING_HUMAN.value: "answer with reframe answer, or fix what the message says, then reframe resume",
        Outcome.REFUSED.value: "fix what the message says, then reframe resume",
        Outcome.UNCERTAIN.value: "run reframe resume; it settles the change from AWS's state",
        Outcome.FAILED.value: "read the message and worker.log; reframe resume tries again, reframe teardown removes the resources"}


STATUS_STYLE = {"DONE": "bold green", "RUNNING": "bold bright_cyan", "WAITING_HUMAN": "bold yellow", "WAITING_SIGNIN": "bold yellow",
                "UNCERTAIN": "bold yellow", "REFUSED": "bold red", "FAILED": "bold red"}
STEP_STYLE = {"SUCCEEDED": "[green]✓ succeeded[/]", "IN_PROGRESS": "[bright_cyan]● in progress[/]", "PENDING_HUMAN_INPUT": "[yellow]? waiting for input[/]",
              "FAILED": "[red]✗ failed[/]", "NOT_STARTED": "[dim]not started[/]"}


def status(args) -> int:
    from reframe.core import ui
    try:
        folder = commands.find_run(args.run)
    except Stop as stop:
        return commands._fail(stop)
    state, pid = folder.state, folder.worker_pid()
    ui.section(f"Run {folder.root.name} · {state.get('project')}")
    alone = claude_only(state)
    ui.hint(f"{state.get('source')} · {state.get('mode')} mode" + (" · Claude only, no AWS" if alone else "")
            + (f" · worker running (process {pid})" if pid else ""))
    ui.state("Status", f"{state.get('status')} · stage {state.get('stage')}", STATUS_STYLE.get(str(state.get("status")), "bold yellow"))
    from reframe.source import package_check, profile
    stack = folder.load(profile.FILE)
    if stack:
        ui.state("Stack", profile.summary(stack), "")
    checked = folder.load(package_check.FILE)
    if checked and (not stack or stack.get("family") == "mainframe"):  # what AWS Transform makes of it: mainframe code only
        ui.state("Package check", package_check.summary(checked), "")
        for note in checked.get("notes", [])[1:]:
            ui.hint(note)
    if state.get("graph"):
        graph = state["graph"]
        if graph.get("from_run"):  # P1-31
            ui.state("Reuses", f"run {graph['from_run']}'s AWS Transform workspace" + (" and connector, source bucket," if state.get("reuse", {}).get("bucket") else ",")
                     + f" Neptune graph ({graph['name']}) and network", "")
        else:
            ui.state("Neptune", "existing cluster " + graph["name"] if graph["kind"] == "existing" else "a new graph", "")
    job = state.get("job")
    if job:
        ui.state("AWS Transform job", f"{job['status']} (poll {job['poll']} at {job['at']})", "")
        steps = job.get("steps") or []
        if steps:
            ui.table(("Plan step", ""), [(step["name"], STEP_STYLE.get(step["status"], step["status"])) for step in steps])
    chose = state.get("aws_fallback")  # P1-29: the last reply Reframe's fallback chose for AWS, as it happens
    if chose:
        ui.state("Last AWS question Reframe answered by its fallback" if chose.get("replied") else
                 "Last AWS message Reframe read as a notice" if chose.get("noted") else "Fallback did not answer",
                 f"{chose.get('at', '')[:19]}: AWS asked \"{str(chose.get('asked', ''))[:160]}\""
                 + (f"; replied \"{str(chose['replied'])[:160]}\"" if chose.get("replied") else "")
                 + f" ({str(chose.get('why', ''))[:200]})", "")
    question = folder.load("question.json")
    if question:
        ui.warn(f"AWS is waiting for an answer ({question['kind']}). See it with: reframe answer")
    if state.get("message") and not state.get("torn_down"):  # the run's last message predates the teardown
        ui.say(state["message"])
    if state.get("report"):
        ui.state("Report", str(folder.path(state["report"])), "bright_cyan")
    hint = NEXT.get(str(state.get("status")))
    claude_state = state.get("claude") or {}
    if hint and not pid and not alone:  # a Claude-only run's next step is the Claude assessment's, below
        ui.state("Next", hint.format(profile=state.get("profile")), "bright_cyan")
    elif state.get("status") == Outcome.DONE.value and not state.get("torn_down") and not claude_state and not alone:
        ui.state("Next", "open the report with reframe report --open; assess the same snapshot with Claude: reframe claude; "
                         "remove the AWS resources with reframe teardown", "bright_cyan")
    _claude_status(folder, state)
    _reconcile_status(folder, state)
    _design_status(folder, state)
    _teardown_status(folder, state)
    if state.get("torn_down"):
        ui.ok(f"Torn down at {state['torn_down']}.")
    return 0


CLAUDE_NEXT = {Outcome.WAITING_SIGNIN.value: "sign in (claude auth login, or the AWS sign-in for Bedrock), then reframe resume",
               Outcome.WAITING_HUMAN.value: "answer with reframe answer, or after Claude's usage limit resets run reframe resume",
               Outcome.REFUSED.value: "fix what the message says, then reframe claude",
               Outcome.FAILED.value: "read the message and worker.log, then reframe resume",
               Outcome.UNCERTAIN.value: "run reframe resume; it settles the change from AWS's state"}


def _reconcile_status(folder: RunFolder, state: dict[str, Any]) -> None:
    from reframe.core import ui
    rec = state.get("reconcile") or {}
    if not rec:
        return
    ui.section("Reconciliation")
    status = str(rec.get("status"))
    pid = folder.worker_pid("reconcile")
    ui.state("Status", f"{status} · stage {rec.get('stage', 'not started')} · round {rec.get('round')}", STATUS_STYLE.get(status, "bold yellow"))
    ui.hint(f"sign-in {rec.get('auth')} · batch limit {rec.get('max_batches')}" + (f" · context {rec['context']}" if rec.get("context") else "")
            + (f" · worker running (process {pid})" if pid else ""))
    if rec.get("estimate"):
        e = rec["estimate"]
        ui.state("Estimate", f"{e['batches']} batches for {sum(e['units'].values())} units; about {e['minutes_low']} to {e['minutes_high']} "
                             f"minutes, ${e['usd_low']} to ${e['usd_high']} at API prices", "")
    if rec.get("progress") and status == "RUNNING":
        ui.state("Progress", f"{rec['progress']['batches_done']} of {rec['progress']['batches']} batches", "")
    if rec.get("decisions"):
        ui.state("Decisions", ", ".join(f"{k} {v}" for k, v in rec["decisions"].items()) + f"; possible defects {rec.get('defects', 0)}", "")
    if rec.get("questions"):
        q = rec["questions"]
        ui.state("SME list", f"{q.get('questions', 0)} questions ({q.get('answered', 0)} answered, {q.get('settled', 0)} settled), {q.get('defects', 0)} possible defects", "")
    if rec.get("requirements"):
        r = rec["requirements"]
        ui.state("Requirements", f"{r['requirements']} recommended, citing {r['rules_cited']} of {r['rules_total']} rules; {r['dropped']} dropped", "")
    if rec.get("signoffs"):
        ui.state("Signed off", f"{len({(x['page'], x['function']) for x in rec['signoffs']})} function(s) in the review downloads read", "")
        for x in rec["signoffs"]:
            ui.hint(f"{x['page'] or 'a review'}: {x['name'] or x['function']}, by {x['reviewer'] or 'an unnamed reviewer'}"
                    + (f" on {str(x['at'])[:10]}" if x.get("at") else ""))
    if rec.get("message"):
        ui.say(rec["message"])
    if status == "DONE" and rec.get("page"):
        ui.state("Next", "reframe reconcile --open shows the reconciliation page; reframe export --to xlsx writes it as a workbook; answer the "
                         "SME list (reconcile/questions.csv) and run reframe reconcile --context <folder> again; reframe publish includes it", "bright_cyan")
    if status not in ("DONE", "RUNNING", "REQUESTED") and not pid:
        ui.state("Next", "fix what the message says, then reframe resume (or reframe reconcile with what it asks for)", "bright_cyan")


def _design_status(folder: RunFolder, state: dict[str, Any]) -> None:
    from reframe.core import ui
    design = state.get("design") or {}
    if not design:
        return
    ui.section("Design")
    pid = folder.worker_pid("design")
    status = str(design.get("status") or ("requested" if design.get("request") else "not started"))
    if status == "running" and not pid:
        status = "stopped"  # a round whose worker is gone; reframe design finishes it
    ui.state("Status", f"{status}" + (f" · stage {design['stage']}" if design.get("stage") and status == "running" else "")
             + f" · round {design.get('round', 0)}", {"done": "bold green", "running": "bold yellow"}.get(status, "bold red"))
    ui.hint((f"started {str(design.get('started_at'))[:16].replace('T', ' ')} UTC" if design.get("started_at") else "not started")
            + (f" · context {design['context']}" if design.get("context") else "") + (f" · worker running (process {pid})" if pid else ""))
    if design.get("message") and status != "done":
        ui.say(design["message"])
    if status == "done":
        ui.state("Next", f"the design page: {folder.path('outputs/design/index.html')}; reframe design --package <folder> copies the package "
                         "out; reframe export --to jira or azure-devops writes the backlog", "bright_cyan")
    elif not pid and status in ("failed", "stopped"):
        ui.state("Next", "fix what the message says, then reframe resume (or reframe design): it finishes this round", "bright_cyan")


def _teardown_status(folder: RunFolder, state: dict[str, Any]) -> None:
    from reframe.core import ui
    tear = state.get("teardown") or {}
    status = tear.get("status")
    if not status or status == "done":
        return
    pid = folder.worker_pid("run")
    if status in ("requested", "running") and pid:
        steps = (folder.load("teardown/result.json") or {}).get("steps") or []
        ui.state("Teardown", f"deleting (process {pid})" + (f"; last: {steps[-1]['step']}, {steps[-1]['outcome']}" if steps else ""), "bold yellow")
    elif status == "incomplete":
        ui.state("Teardown", f"finished with {tear.get('left')} resources still in AWS; run reframe teardown again", "bold red")
    elif status in ("stopped", "running"):
        ui.state("Teardown", f"stopped: {tear.get('message') or 'its worker is gone'}", "bold red")
        ui.state("Next", "fix what the message says, then reframe teardown again: it lists what is left and asks for consent", "bright_cyan")


def claude_next(state: dict[str, Any]) -> str:
    """What to do once both assessments are done. The reconciliation needs no AWS resources, so the teardown comes first
    (found on a test run, 25 November 2026, where status named every next step but the reconciliation)."""
    torn_down, reconciled = bool(state.get("torn_down")), bool(state.get("reconcile"))
    if claude_only(state):
        return "; ".join((["reframe reconcile checks every rule against the code"] if not reconciled else
                          ["reframe design designs the modern application", "reframe reconcile --open shows the reconciliation"])
                         + ["reframe report --open shows Claude's business review"])
    steps = []
    if not reconciled:
        steps.append("reframe reconcile reconciles the two assessments" if torn_down else
                     "reframe teardown removes the AWS resources, which the reconciliation does not need; then reframe reconcile "
                     "reconciles the two assessments")
    steps += ["reframe compare --open shows the comparison", "reframe report --open each business review"]
    if reconciled and not torn_down:
        steps.append("reframe teardown removes the AWS resources")
    return "; ".join(steps)


def _claude_status(folder: RunFolder, state: dict[str, Any]) -> None:
    from reframe.core import ui
    claude_state = state.get("claude") or {}
    if not claude_state:
        return
    ui.section("Claude assessment")
    status = str(claude_state.get("status"))
    ui.state("Status", f"{status} · stage {claude_state.get('stage', 'not started')}", STATUS_STYLE.get(status, "bold yellow"))
    claude_pid = folder.worker_pid("claude")
    ui.hint(f"sign-in {claude_state.get('auth')} · agent limit {claude_state.get('max_agents')} · {claude_state.get('mode')} mode"
            + (f" · worker running (process {claude_pid})" if claude_pid else ""))
    if folder.load("claude-question.json"):
        ui.warn("The Claude assessment is waiting for an answer. See it with: reframe answer")
    from reframe.claude.steps import receipts
    rows = []
    order = {"preflight": 0, "assess": 1, "map": 2, "extract-rules": 3, "brief": 4}
    for name, value in sorted(receipts(folder).items(), key=lambda item: order.get(item[0], 9)):
        rows.append((name, "[green]✓ done[/]" if value.get("ok") else f"[yellow]{value.get('problem') or 'running'}[/]",
                     (f"{value.get('seconds', 0) // 60} min" if value.get("seconds") else "") + (" (from the spike)" if value.get("seeded_from") else ""),
                     f"{sum((value.get('tokens') or {}).values()) / 1e6:.1f}M tokens" if value.get("tokens") else ""))
    if rows:
        ui.table(("Plugin step", "", "", ""), rows)
    if claude_state.get("message"):
        ui.say(claude_state["message"])
    if claude_state.get("graph", {}).get("loaded_at"):
        g = claude_state["graph"]
        ui.state("Neptune", f"Claude's graph loaded: {g.get('quads')} quads; {g.get('rules_joined_to_aws_programs')} rules join AWS's programs", "")
    if status == Outcome.DONE.value:
        ui.state("Next", claude_next(state), "bright_cyan")
    elif status in CLAUDE_NEXT and not folder.worker_pid("claude"):
        ui.state("Next", CLAUDE_NEXT[status], "bright_cyan")


def events(args) -> int:
    try:
        folder = commands.find_run(args.run)
    except Stop as stop:
        return commands._fail(stop)
    path, seen = folder.path("events.jsonl"), 0
    while True:
        lines = path.read_text().splitlines() if path.exists() else []
        for line in lines[seen:]:
            event = json.loads(line)
            detail = " ".join(f"{k}={v}" for k, v in event.items() if k not in ("at", "event"))
            commands.say(f"{event['at']}  {event['event']}  {detail}\n")
        seen = len(lines)
        if not args.follow:
            return 0
        sys.stdout.flush()
        time.sleep(5)


def report(args) -> int:
    from reframe.report import build
    try:
        folder = commands.find_run(args.run)
        alone = claude_only(folder.state)
        if alone and not folder.exists("outputs/claude/model.json"):
            raise Stop(Outcome.REFUSED, "this run has no Claude results yet; reframe status shows where the Claude assessment is")
        if not alone and not folder.exists("outputs/requirements"):
            raise Stop(Outcome.REFUSED, "this run has no downloaded results yet")
    except Stop as stop:
        return commands._fail(stop)
    if alone:
        path = build.build_claude(folder)
        commands.say(f"Claude's report: {path}\n")
        if args.open:
            subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(path)], check=False)
        return 0
    path = build.build(folder)
    commands.say(f"Report: {path}\n")
    if folder.exists("outputs/claude/model.json"):
        commands.say(f"Claude's report: {build.build_claude(folder)}\n")
    if args.open:
        subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(path)], check=False)
    return 0


def compare(args) -> int:
    from reframe.report import build as builder
    from reframe.report import compare as comparison
    try:
        folder = commands.find_run(args.run)
        if claude_only(folder.state):
            raise Stop(Outcome.REFUSED, "this run is Claude-only, so there is nothing to compare; reframe report --open shows Claude's review")
        if not folder.exists("outputs/claude/model.json"):
            raise Stop(Outcome.REFUSED, "this run has no Claude results yet; run reframe claude first")
    except Stop as stop:
        return commands._fail(stop)
    builder.build_claude(folder)
    path = comparison.build(folder)
    commands.say(f"Comparison: {path}\n")
    if args.open:
        subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(path)], check=False)
    return 0
