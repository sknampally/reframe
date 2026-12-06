"""`reframe design` and `reframe export` (pipeline 4 and the exports, docs/pipeline-4.md and docs/sharing.md)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from reframe.core import commands
from reframe.core.errors import Outcome, Stop
from reframe.core.runfolder import iso


def design(args) -> int:
    """`reframe design` (docs/pipeline-4.md): a design round in a background worker (or this terminal with --foreground),
    its plan, the package copied out, or a copy's readiness."""
    from reframe.core import ui
    from reframe.design import handover, package, pipeline
    if args.check:
        found = handover.readiness(Path(args.check).expanduser())
        ui.section(f"Package copy {args.check}")
        ui.table(["File", "Placeholders left"], [[k, str(len(v))] for k, v in found["files"].items()] or [["–", "0"]])
        if found["drafts"]:
            ui.hint(f"{len(found['drafts'])} draft capabilities: confirm them with the owner before building them")
        (ui.ok if found["ready"] else ui.hint)("ready for forward engineering" if found["ready"] else f"{found['placeholders']} placeholders to fill in; START-HERE.md says how")
        return 0 if found["ready"] else 1
    try:
        folder = commands.find_run(args.run)
        if getattr(args, "view", False):  # the latest design page, opened as it is: no round, no Claude step
            return _view(folder)
        if args.package:
            done = package.copy_out(folder, Path(args.package).expanduser().resolve(), args.form)
            if done["left"]:
                raise Stop(Outcome.REFUSED, "; ".join(done["left"][:5]))
            ui.ok(f"Package v{done['version']} copied to {done['path']}: {done['written']} files. Open START-HERE.md there.")
            return 0
        context = Path(args.context).expanduser().resolve() if args.context else None
        if args.plan:
            value = pipeline.run(folder, None, context, args.stack, True)
            _summary(folder, value, plan=True)
            return 0
        if context and not context.is_dir():
            raise Stop(Outcome.REFUSED, f"the context folder {args.context} does not exist")
        pid = folder.worker_pid("design")
        if pid:
            ui.ok(f"Run {folder.root.name}: a design round is already running (process {pid}). Follow it: reframe status")
            return 0
        from reframe.claude import preflight
        report = preflight.check(args.auth, aws_identity=preflight.run_identity(folder) if args.auth == "bedrock" else None)
        if not report.ok:
            raise Stop(Outcome.REFUSED, report.problems())
        request = {"auth": args.auth, "context": str(context) if context else None, "stack": args.stack, "open": bool(args.open), "at": iso()}
        folder.update(design={**(folder.state.get("design") or {}), "request": request})
    except (Stop, ValueError) as stop:
        return commands._fail(stop if isinstance(stop, Stop) else Stop(Outcome.REFUSED, str(stop)))
    if getattr(args, "foreground", False):
        return design_work(folder)
    pid = commands._start_worker(folder, "design")
    ui.panel(f"The design runs in the background (process {pid}). It needs no AWS resources.\n"
             "Follow it:  reframe status   ·   reframe events --follow" + ("\nThe design page opens when it is done." if args.open else ""),
             "Started", "green")
    return 0


def design_work(folder) -> int:
    """The design round a request recorded, in a background worker or with --foreground; one at a time (design.lock)."""
    import os
    from reframe.design import pipeline
    from reframe.reconcile.pipeline import claude_code
    request = (folder.state.get("design") or {}).get("request") or {}
    try:
        folder.lock("design")  # one round at a time: two at once write the same parts and pay Claude twice (26 November 2026)
    except Stop as stop:
        return commands._fail(stop)
    try:
        folder.event("worker_started", pid=os.getpid(), task="design")
        claude = claude_code(folder, request.get("auth") or "subscription")
        from reframe.claude.limits import until_reset
        value = until_reset(lambda: pipeline.run(folder, claude, Path(request["context"]) if request.get("context") else None, request.get("stack")),
                            lambda stop: _waiting(folder, stop), folder, "the design round")  # P2-19: a stopped round finishes when run again
        folder.event("design_done", round=value["round"], version=value["package"]["version"], problems=len(value.get("problems") or []))
        _summary(folder, value, open_page=bool(request.get("open")))
        return 0
    except (Stop, ValueError) as error:
        stopped = error if isinstance(error, Stop) else Stop(Outcome.REFUSED, str(error))
        _failed(folder, stopped)
        return commands._fail(stopped)
    except Exception as error:  # noqa: BLE001 - recorded so status can show it; the traceback is in worker.log
        failure = Stop(Outcome.FAILED, f"{type(error).__name__}: {str(error)[:400]}")
        _failed(folder, failure)
        import traceback
        traceback.print_exc()
        return commands._fail(failure)
    finally:
        folder.unlock("design")


def _view(folder) -> int:
    """`reframe design --view`: open the latest design page. A round's pages link the legacy and modern screens, the flow,
    the journeys and the prototype; `reframe publish --open` opens them together with the reviews."""
    from reframe.report.store import open_in_browser
    page = folder.path("outputs/design/index.html")
    if not page.is_file():
        raise Stop(Outcome.REFUSED, f"run {folder.root.name} has no design yet; reframe design makes one")
    running = folder.worker_pid("design")
    commands.say(f"The design: {page}\n" + (f"A design round is running (process {running}); this page is the last one finished.\n" if running else ""))
    open_in_browser(page)
    return 0


def _waiting(folder, stop: Stop) -> None:
    """A round waiting for Claude's usage limit to reset (P2-19): still running, with the wait as its message, so status
    does not call it failed while the worker sleeps and tries again by itself."""
    state = folder.state.get("design") or {}
    folder.update(design={**state, "outcome": stop.outcome.value, "message": stop.message, "waiting_since": iso()})


def _failed(folder, stop: Stop) -> None:
    state = folder.state.get("design") or {}
    folder.update(design={**state, "status": "failed" if state.get("status") == "running" else state.get("status"),
                          "outcome": stop.outcome.value, "message": stop.message, "stopped_at": iso()})
    folder.event("design_stopped", outcome=stop.outcome.value)


def _summary(folder, value, plan: bool = False, open_page: bool = False) -> None:
    from reframe.core import ui
    ui.section(f"Run {folder.root.name} · the design" + (" · plan" if plan else f" · round {value['round']}"))
    ui.table(["Stage", "Redone", "Kept"], [[k, "all of it (nothing made yet)" if v.get("not_made") else
                                             ", ".join(x["name"] or "No domain" for x in v["redone"]) or "–", str(len(v["kept"]))]
                                            for k, v in value["stages"].items()])
    if plan:
        ui.hint(value["note"])
        return
    ui.ok(f"What changed: {value['changes']}")
    ui.ok(f"Package v{value['package']['version']}" + (" (new)" if value["package"]["new"] else " (unchanged)") + f": {value['package']['path']}")
    page = folder.path("outputs/design/index.html")
    ui.ok(f"The design page: {page}")
    if value.get("problems"):
        ui.hint(f"{len(value['problems'])} problems the checks still found; they are on the design page")
    if open_page:
        subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(page)], check=False)


def export(args) -> int:
    """`reframe export --to xlsx` (docs/sharing.md, section 7): the reconciled results as one workbook; `--to jira` or
    `--to azure-devops` (section 8): the design's backlog as that tool's CSV import file. Runs nothing."""
    from reframe.core import ui
    from reframe.report import export as exporter
    if args.to in ("jira", "azure-devops"):
        return _export_backlog(args)
    try:
        folder = commands.find_run(args.run)
        given = args.context or (folder.state.get("reconcile") or {}).get("context")
        context = Path(given).expanduser().resolve() if given else None
        if context and not context.is_dir():
            raise Stop(Outcome.REFUSED, f"the context folder {given} does not exist")
        target = Path(args.out).expanduser().resolve() if args.out else None
        value = exporter.export(folder, target, context)
    except Stop as stop:
        return commands._fail(stop)
    ui.section(f"Run {folder.root.name} · export to Excel")
    ui.table(["Sheet", "Rows"], [[k, str(v)] for k, v in value["counts"].items()])
    if context:
        ui.hint(f"review downloads read from {context}: {len(value['read'])}, with marks on {value['marks']} item(s)")
        for i in value["ignored"]:
            ui.hint(f"ignored {i['file']}: {i['why']}")
    else:
        ui.hint("no context folder: the workbook has no reviewers' marks")
    ui.ok(f"Workbook: {value['path']}")
    if args.open:
        subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(value["path"])], check=False)
    return 0


def _export_backlog(args) -> int:
    from reframe.core import ui
    from reframe.report import backlog
    try:
        folder = commands.find_run(args.run)
        if args.context:
            raise Stop(Outcome.REFUSED, "--context adds reviewers' marks to the xlsx workbook; a backlog is built from the design's final specifications")
        value = backlog.export(folder, args.to, Path(args.out).expanduser().resolve() if args.out else None)
    except Stop as stop:
        return commands._fail(stop)
    c = value["counts"]
    ui.section(f"Run {folder.root.name} · backlog for {value['tool']}")
    rows = [["Epics", str(c["epics"])]] + ([["Features", str(c["features"])]] if args.to == "azure-devops" else []) + [
        ["Stories", f"{c['stories']} ({c['final']} final)"], ["Requirements", str(c["requirements"])], ["Acceptance criteria", str(c["criteria"])]]
    ui.table(["Item", "Count"], rows)
    ui.ok(f"Import file: {value['path']}")
    ui.hint("Import it with " + ("Jira's CSV import; map Issue ID and Parent so the stories join their epics, and Acceptance Criteria to your field "
                                 "for it (the description holds them too)." if args.to == "jira" else
                                 "Azure DevOps's Import work items (Boards, Queries); the Title 1 to 3 columns make the hierarchy."))
    if args.open:
        subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(value["path"])], check=False)
    return 0
