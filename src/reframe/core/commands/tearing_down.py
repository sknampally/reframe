"""`reframe teardown`: the run's AWS resources, deleted by their recorded IDs after consent (specification section 4, stage 9).

The consent is typed in the terminal. The deleting, which takes 15 to 35 minutes with a new Neptune graph, runs in a
background worker (or in the terminal with --foreground). The worker acts only on a consent the terminal recorded for
it and has not used before, and the stage checks again that the resources are still exactly the ones consented to.
"""

from __future__ import annotations

import os
import sys

from reframe.core import commands
from reframe.core.errors import EXIT_CODES, NotSent, Outcome, Stop
from reframe.core.runfolder import RunFolder, claude_only, iso


def teardown(args) -> int:
    from reframe.core import pipeline
    from reframe.core import teardown as stage
    try:
        folder = commands.find_run(args.run)
    except Stop as stop:
        return commands._fail(stop)
    if claude_only(folder.state):
        commands.say(f"Run {folder.root.name} is Claude-only: it created no AWS resources, so there is nothing to tear down.\n")
        return 0
    pid = folder.worker_pid("run") or folder.worker_pid("claude")
    if pid:
        return commands._fail(Stop(Outcome.REFUSED, f"a worker is still running this run (process {pid}); wait for it to stop, or stop it, first"))
    if not sys.stdin.isatty():
        return commands._fail(Stop(Outcome.REFUSED, "reframe teardown asks for consent, so it needs a terminal"))
    ctx = pipeline.Context.load(folder)
    try:
        folder.lock()
        try:
            consented = stage.ask(ctx, commands._prompt, commands.say)
        finally:
            folder.unlock()
    except Stop as stop:
        return commands._fail(stop)
    except NotSent as error:  # an expired AWS sign-in: said plainly, never as a traceback (3 December 2026)
        profile = folder.state.get("profile") or "<profile>"
        return commands._fail(Stop(Outcome.WAITING_SIGNIN, f"{error}. Sign in with aws sso login --profile {profile}, then run reframe teardown again"))
    if consented is None:
        return 0
    consent = folder.load("teardown/consents.json", [])[-1]
    folder.update(teardown={"status": "requested", "consent": consent["sha256"], "requested_at": iso()})
    if getattr(args, "foreground", False):
        return teardown_work(folder)
    pid = commands._start_worker(folder, "teardown")
    commands.say(f"\nThe teardown runs in the background (process {pid}): {_how_long(consented)}.\n"
                 "Follow it:  reframe status   ·   reframe events --follow\n")
    return 0


def _how_long(consented: list[dict]) -> str:
    return ("about 15 minutes with a new Neptune graph"
            + (", and about 20 more while AWS releases the graph loader's network interfaces" if any(i["kind"].startswith("Lambda") for i in consented) else ""))


def teardown_work(folder: RunFolder) -> int:
    """Delete what the latest consent lists, once: the consent the terminal recorded for this teardown, not used before."""
    from reframe.core import pipeline
    from reframe.core import teardown as stage
    request = folder.state.get("teardown") or {}
    consents = folder.load("teardown/consents.json", [])
    if request.get("status") != "requested" or not consents or consents[-1].get("sha256") != request.get("consent"):
        return commands._fail(Stop(Outcome.REFUSED, "no consent is waiting for this teardown; run reframe teardown to see the list and consent"))
    try:
        folder.lock()
    except Stop as stop:
        return commands._fail(stop)
    ctx = pipeline.Context.load(folder)
    folder.update(teardown={**request, "status": "running", "started_at": iso()})
    folder.event("worker_started", pid=os.getpid(), task="teardown")
    try:
        commands.say(f"Deleting, in order. This takes {_how_long(consents[-1]['resources'])}.\n")
        result = stage.delete(ctx, consents[-1]["resources"], commands.say)
    except NotSent as error:
        return _stopped(folder, Stop(Outcome.WAITING_SIGNIN, f"{error}. Sign in with aws sso login --profile {folder.state.get('profile')}, "
                                                             "then run reframe teardown again; nothing more was deleted"))
    except Stop as stop:
        return _stopped(folder, stop)
    except Exception as error:  # noqa: BLE001 - recorded so status can show it; the traceback is in worker.log
        import traceback
        traceback.print_exc()
        return _stopped(folder, Stop(Outcome.FAILED, f"{type(error).__name__}: {str(error)[:400]}"))
    finally:
        folder.unlock()
    left = result["leftovers"]
    folder.update(teardown={**(folder.state.get("teardown") or {}), "status": "done" if not left["exists"] else "incomplete",
                            "finished_at": iso(), "left": len(left["exists"])})
    commands.say("\n")
    if left["exists"]:
        commands.say("Still in AWS after teardown:\n" + "".join(f"  - {arn}\n" for arn in left["exists"]))
    if left["stale_index"]:
        commands.say(f"AWS's tag index still lists {len(left['stale_index'])} deleted resources; each is gone in its own service.\n")
    if left.get("unchecked"):
        commands.say("Tagged and not checked by Reframe:\n" + "".join(f"  - {arn}\n" for arn in left["unchecked"]))
    connector = [s for s in result["steps"] if s["step"] == "connector" and s["outcome"].startswith("left over")]
    if connector:
        commands.say(f"The connector {ctx.names()['connector']} is {connector[0]['outcome']}. Its IAM role is deleted, so it can reach nothing.\n")
    commands.say("Teardown finished.\n" if not left["exists"] else "Teardown finished with resources still in AWS; run reframe teardown again.\n")
    return 0 if not left["exists"] else EXIT_CODES[Outcome.FAILED]


def _stopped(folder: RunFolder, stop: Stop) -> int:
    folder.update(teardown={**(folder.state.get("teardown") or {}), "status": "stopped", "outcome": stop.outcome.value, "message": stop.message,
                            "stopped_at": iso()})
    folder.event("teardown_stopped", outcome=stop.outcome.value)
    return commands._fail(stop)
