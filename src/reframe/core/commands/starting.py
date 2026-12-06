"""`reframe run`, `resume`, `claude` and the background worker (specification section 3)."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from reframe.core import commands
from reframe.core.errors import NotSent, Outcome, ReframeError, Stop
from reframe.core.runfolder import RunFolder, claude_only, iso, new_run, project_name


ASSESS_ONLY = ("--aws-plan assess is not available yet. AWS Transform's opening menu lists \"Assess and reimagine\", \"Reimagine\" and "
               "\"See list of all capabilities to create a custom job plan\"; no plan of the assessment alone has been recorded, and Reframe "
               "does not guess one. A spike (P1-30, #554) records what AWS offers, on the owner's yes. Until then a run uses "
               "--aws-plan assess-and-reimagine, the default. Nothing was started.")


def run(args) -> int:
    """With --source, start at once and ask nothing; without it, the guided run (reframe.core.guide)."""
    from reframe.core.guide import brief_options
    asked = brief_options(args)  # the plugin's brief and the target stack, only when given
    if asked.get("brief") and getattr(args, "tools", "both") == "aws":
        return commands._fail(Stop(Outcome.REFUSED, "--brief is a step of Claude's code-modernization plugin, so it needs Claude: "
                                                    "use --tools both or --tools claude"))
    if getattr(args, "aws_plan", None) == "assess":  # P1-30: nothing guessed about AWS's menu before the spike records it
        return commands._fail(Stop(Outcome.REFUSED, ASSESS_ONLY))
    reuse = getattr(args, "reuse", None)
    if reuse:  # P1-31: refused here, before anything is made, when the other run cannot lend its resources
        if not args.source or getattr(args, "tools", "both") == "claude" or args.graph:
            return commands._fail(Stop(Outcome.REFUSED, "--reuse needs --source and the AWS Transform assessment, and replaces --graph: the "
                                                        "graph is the other run's"))
        from reframe.core import reuse as reusing
        try:
            reusing.lender(reuse)
        except Stop as stop:
            return commands._fail(stop)
    if not args.source:
        from reframe.core import guide
        return guide.run(args)
    auth = getattr(args, "auth", None) or "subscription"
    if getattr(args, "tools", "both") != "aws":  # P2-17: before anything is created, not hours in, when no one can be asked
        problem = commands.claude_signin(auth)
        if problem:
            return commands._fail(problem)
    if getattr(args, "tools", "both") == "claude":
        profile, region = args.profile if auth == "bedrock" else None, args.region if auth == "bedrock" else None
        if str(args.source).startswith("s3://"):  # an S3 source is read with the AWS sign-in, whatever signs Claude in
            from reframe.core import setup
            saved = setup.load_config()
            profile, region = args.profile or saved.get("profile"), args.region or saved.get("region") or "us-east-1"
            problem = commands.aws_signin(profile, region) if profile else None
            if problem:
                return commands._fail(problem)
        return commands.start_claude_only(source=args.source, ref=args.ref, mode=args.mode, project=args.project, foreground=args.foreground,
                                 max_agents=getattr(args, "max_agents", None), auth=auth, profile=profile, region=region,
                                 legacy=getattr(args, "legacy", None), **asked)
    legacy = getattr(args, "legacy", None)
    if legacy and legacy != "mainframe":  # AWS Transform is offered only for the mainframe (docs/any-legacy.md, section 5.1)
        return commands._fail(Stop(Outcome.REFUSED, f"--legacy {legacy}: AWS Transform writes requirements only for mainframe code, so "
                                                    f"this run is Claude only: reframe run --tools claude --legacy {legacy} --source {args.source}"))
    from reframe.core.setup import load_config
    saved = load_config()
    profile = args.profile or saved.get("profile")
    if not profile:
        return commands._fail(Stop(Outcome.REFUSED, "no AWS profile: pass --profile, or run reframe setup once to choose and save one"))
    region = args.region or saved.get("region") or "us-east-1"
    problem = commands.aws_signin(profile, region)  # P2-18: before anything is created, as the guided run does
    if problem:
        return commands._fail(problem)
    both = getattr(args, "tools", "both") == "both"  # the Claude assessment alongside, as the guided run offers by default
    return commands.start(source=args.source, profile=profile, ref=args.ref, mode=args.mode, region=region,
                 project=args.project, graph=args.graph, terraform=args.terraform, foreground=args.foreground,
                 claude={"auth": auth, "max_agents": getattr(args, "max_agents", None), **asked} if both else None, legacy=legacy, reuse=reuse,
                 **({"stack": asked["stack"]} if asked.get("stack") and not both else {}))


def claude_signin(auth: str, then: str = "start the run again") -> Stop | None:
    """Claude's sign-in, checked before a run creates anything (P2-17): a missing login, or one that runs out before the
    Claude assessment can finish, is offered `claude auth login` in a terminal that can ask, and otherwise stops the run
    with what to run. An API key that is not set stops it too. Claude Code that is not installed is the worker's preflight's
    to say."""
    import shutil
    from reframe.core import setup, ui
    if auth == "api-key":
        return None if os.environ.get("ANTHROPIC_API_KEY", "").strip() else Stop(
            Outcome.REFUSED, f"ANTHROPIC_API_KEY is not set in this shell: export it, then {then}. Nothing was started.")
    if auth != "subscription":
        return None
    from reframe.claude import preflight
    from reframe.claude.runner import environment
    env = environment("subscription")
    if not (shutil.which("claude") or shutil.which("claude", path=env["PATH"])):
        return None
    found, fix = "", ""
    for second in (False, True):
        ok, found, fix = preflight.signin(preflight.auth_status(env))
        if ok:
            return None
        if second or not ui.interactive():
            break
        ui.warn(f"Claude Code: {found}.")
        if not ui.yes("Run claude auth login now? You sign in in your browser.", default=True):
            break
        setup.run_in_terminal("claude auth login")
    return Stop(Outcome.REFUSED, f"Claude's sign-in: {found}. {fix[0].upper()}{fix[1:]}, then {then}. Nothing was started.")


def aws_signin(profile: str, region: str, then: str = "start the run again") -> Stop | None:
    """The AWS profile's sign-in, checked before a run creates anything or a worker starts (P2-18), as the guided run checks
    it. A profile that is not signed in is offered `aws sso login` in a terminal that can ask, then checked again; the
    person signs in in their browser, and Reframe never sees the credentials. Otherwise the command stops with what to run."""
    import shlex
    from reframe.core import setup, ui
    login = f"aws sso login --profile {shlex.quote(profile)}"
    for second in (False, True):
        state = setup.signed_in(profile, region)
        if state.account:
            return None
        if state.problem and not (state.expired or state.sso):
            return Stop(Outcome.REFUSED, f"the AWS profile {profile} could not be used: {state.problem}. Check it with "
                                         f"aws configure list --profile {shlex.quote(profile)}, then {then}. Nothing was started.")
        if second or not ui.interactive():
            break
        ui.warn(f"{profile} is not signed in.")
        ui.say("Reframe can run the sign-in for you. Your browser opens, and you sign in there; Reframe never sees your credentials:")
        ui.command(login)
        if not ui.yes("Sign in now?", default=True):
            break
        setup.run_in_terminal(login)
    return Stop(Outcome.WAITING_SIGNIN, f"the AWS profile {profile} is not signed in. Sign in with {login}, then {then}. Nothing was started.")


def start(*, source: str, profile: str, ref: str | None, mode: str, region: str, project: str | None, graph: str | None,
          terraform: str | None, foreground: bool, claude: dict[str, Any] | None = None, legacy: str | None = None,
          stack: str | None = None, reuse: str | None = None) -> int:
    """Stage 0 and the Neptune choice here, then stages 1 to 8 in a background worker (or this terminal). `stack`, on a run
    without Claude, is recorded as the run's target stack, where the design reads it; with Claude, request() records it."""
    from reframe.core import pipeline, ui
    from reframe.source.snapshot import kind
    try:
        kind(source)
        source = source if kind(source) in ("git-url", "s3") else str(Path(source).expanduser().resolve())
        project = project or project_name(source.rstrip("/").removesuffix(".zip"))
        folder = new_run(project)
    except (Stop, ReframeError) as error:
        return commands._fail(error if isinstance(error, Stop) else Stop(Outcome.REFUSED, str(error)))
    folder.update(project=project, source=source, ref=ref, mode=mode, graph_arg=graph, profile=profile, aws_plan="assess-and-reimagine",
                  region=region, terraform=pipeline.terraform_binary(terraform), started_at=iso(), stage="preflight", status="RUNNING",
                  **({"legacy": legacy} if legacy else {}), **({"reuse_arg": reuse} if reuse else {}))
    ui.section(f"Run {folder.root.name}")
    ui.hint(f"{project} · {mode} mode · run folder {folder.root}")
    ctx = pipeline.Context.load(folder)
    if claude:
        from reframe.claude import pipeline as claude_pipeline
        claude_pipeline.request(ctx, auth=claude.get("auth", "subscription"), max_agents=claude.get("max_agents"), mode=mode,
                                brief=bool(claude.get("brief")), stack=claude.get("stack"))
        folder.update(claude_after=True)
    elif stack:  # an AWS-only run: the run's target stack is still the design's (P4-17)
        from reframe.design import specs
        specs.stack_of(folder, stack)
    try:
        ui.hint("Checking everything the run needs (preflight)…")
        pipeline.prepare(ctx, commands._prompt, commands.say)
    except Stop as stop:
        pipeline.record_stop(ctx, stop)
        return commands._fail(stop)
    graph_state = ctx.state["graph"]
    ui.ok("Preflight passed")
    ui.ok("Neptune: " + ("existing cluster " + graph_state["name"] if graph_state["kind"] == "existing" else "a new graph for this run"))
    if foreground:
        return commands.worker(type("Args", (), {"folder": str(folder.root), "task": "run"})())
    pid = commands._start_worker(folder)
    ui.console.print()
    ui.panel(f"The run continues in the background (process {pid}); it takes about an hour"
             + ("; the Claude assessment runs alongside it from when the Neptune graph exists, about two hours" if claude else "") + ".\n"
             "Follow it:        reframe status   ·   reframe events --follow\n"
             + ("Answer AWS:       reframe answer\n" if mode == "interactive" else "")
             + "When it is done:  reframe report --open   ·   reframe teardown", "Started", "green")
    return 0


def start_claude_only(*, source: str, ref: str | None, mode: str, project: str | None, foreground: bool,
                      max_agents: int | None = None, auth: str = "subscription", profile: str | None = None, region: str | None = None,
                      legacy: str | None = None, brief: bool = False, stack: str | None = None) -> int:
    """A Claude-only run (docs/release-1.md, section 2): the snapshot and the Claude assessment, in one commands.worker, with no AWS resources.
    With Amazon Bedrock, the AWS profile (or a Bedrock API key) is used to sign Claude in, and for nothing else."""
    from reframe.claude import pipeline as claude_pipeline
    from reframe.core import pipeline, ui
    from reframe.source.snapshot import kind
    try:
        kind(source)
        if kind(source) == "s3" and not profile:
            raise Stop(Outcome.REFUSED, "an S3 source is read with your AWS sign-in: give --profile (and --region); a Claude-only run still makes no AWS resources")
        source = source if kind(source) in ("git-url", "s3") else str(Path(source).expanduser().resolve())
        project = project or project_name(source.rstrip("/").removesuffix(".zip"))
        folder = new_run(project)
    except (Stop, ReframeError) as error:
        return commands._fail(error if isinstance(error, Stop) else Stop(Outcome.REFUSED, str(error)))
    folder.update(tools="claude", project=project, source=source, ref=ref, mode=mode, started_at=iso(), stage="snapshot", status="RUNNING",
                  **({"profile": profile, "region": region or "us-east-1"} if profile else {}), **({"legacy": legacy} if legacy else {}))
    claude_pipeline.request(pipeline.Context.load(folder), auth=auth, max_agents=max_agents, mode=mode, brief=brief, stack=stack)
    ui.section(f"Run {folder.root.name} · Claude only")
    signin = {"subscription": "your Claude subscription", "api-key": "your Anthropic API key",
              "bedrock": f"Amazon Bedrock{' with profile ' + profile if profile else ''}"}[auth]
    ui.hint(f"{project} · {mode} mode · Claude signs in with {signin} · no AWS resources · run folder {folder.root}")
    if foreground:
        return commands.worker(type("Args", (), {"folder": str(folder.root), "task": "claude"})())
    pid = commands._start_worker(folder, "claude")
    folder.event("claude_worker_started", pid=pid)
    ui.console.print()
    ui.panel(f"The Claude assessment runs in the background (process {pid}): about two hours on CardDemo, about 40 minutes on a small web "
             "application; reframe status shows this run's estimate once Claude has mapped the code.\n"
             "It uses no AWS, so there is nothing to tear down.\n"
             "Follow it:        reframe status   ·   reframe events --follow\n"
             + ("Answer Claude:    reframe answer\n" if mode == "interactive" else "")
             + "When it is done:  reframe report --open   ·   then reframe reconcile", "Started", "green")
    return 0


def _claude_wanted(folder: RunFolder) -> bool:
    claude_state = folder.state.get("claude") or {}
    return bool(claude_state.get("requested_at")) and claude_state.get("status") != Outcome.DONE.value


def start_claude_if_ready(folder: RunFolder) -> int | None:
    """Pipeline 2 runs alongside pipeline 1 (docs/pipeline-2.md): its commands.worker starts once the run's snapshot and AWS
    resources exist, if pipeline 2 is wanted and its commands.worker is not already running. Returns the new commands.worker's process."""
    from reframe.claude import pipeline as claude_pipeline
    from reframe.core import pipeline
    if not commands._claude_wanted(folder) or folder.worker_pid("claude") or folder.state.get("torn_down"):
        return None
    if not claude_pipeline.ready(pipeline.Context.load(folder)):
        return None
    pid = commands._start_worker(folder, "claude")
    folder.event("claude_worker_started", pid=pid)
    return pid


def resume(args) -> int:
    try:
        folder = commands.find_run(args.run)
    except Stop as stop:
        return commands._fail(stop)
    state = folder.state
    started = []
    claude_state = state.get("claude") or {}
    if commands._claude_wanted(folder) and not folder.worker_pid("claude") and claude_state.get("status") != Outcome.DONE.value:
        problem = commands.claude_signin(claude_state.get("auth") or "subscription", "run reframe resume again")  # P2-17, before anything starts
        if problem:
            return commands._fail(problem)
    if state.get("status") != Outcome.DONE.value and not claude_only(state):
        pid = folder.worker_pid("run")
        if pid:
            commands.say(f"Run {folder.root.name}: the AWS Transform assessment is already running (process {pid}).\n")
        else:
            problem = commands.aws_signin(state.get("profile") or "", state.get("region") or "us-east-1", "run reframe resume again")  # P2-18
            if problem:
                return commands._fail(problem)
            if state.get("graph") is None:
                from reframe.core import pipeline
                ctx = pipeline.Context.load(folder)
                try:
                    pipeline.prepare(ctx, commands._prompt, commands.say)
                except Stop as stop:
                    pipeline.record_stop(ctx, stop)
                    return commands._fail(stop)
            if args.foreground:
                return commands.worker(type("Args", (), {"folder": str(folder.root), "task": "run"})())
            started.append(f"the AWS Transform assessment (process {commands._start_worker(folder)})")
    if commands._claude_wanted(folder):
        pid = folder.worker_pid("claude")
        if pid:
            commands.say(f"Run {folder.root.name}: the Claude assessment is already running (process {pid}).\n")
        elif args.foreground and (state.get("status") == Outcome.DONE.value or claude_only(state)):
            return commands.worker(type("Args", (), {"folder": str(folder.root), "task": "claude"})())
        else:
            new = commands.start_claude_if_ready(folder)
            if new:
                started.append(f"the Claude assessment (process {new})")
    reconciling = state.get("reconcile") or {}
    if reconciling.get("status") not in (None, Outcome.DONE.value):
        pid = folder.worker_pid("reconcile")
        if pid:
            commands.say(f"Run {folder.root.name}: the reconciliation is already running (process {pid}).\n")
        elif args.foreground:
            return commands.worker(type("Args", (), {"folder": str(folder.root), "task": "reconcile"})())
        else:
            started.append(f"the reconciliation (process {commands._start_worker(folder, 'reconcile')})")
    designing = state.get("design") or {}
    if designing.get("status") in ("running", "failed"):  # a design round that stopped part-way; the round finishes it
        pid = folder.worker_pid("design")
        if pid:
            commands.say(f"Run {folder.root.name}: the design round is already running (process {pid}).\n")
        elif args.foreground:
            return commands.design_work(folder)
        else:
            started.append(f"the design round {designing.get('round', '')} (process {commands._start_worker(folder, 'design')})")
    if started:
        commands.say(f"Run {folder.root.name} resumed in the background: {' and '.join(started)}. Follow it with reframe status.\n")
    elif (state.get("status") == Outcome.DONE.value or claude_only(state)) and not commands._claude_wanted(folder):
        commands.say(f"Run {folder.root.name} is done. {state.get('message', '')}\n")
    return 0


def worker(args) -> int:
    from reframe.core import pipeline
    folder = RunFolder(Path(args.folder))
    ctx = pipeline.Context.load(folder)
    task = getattr(args, "task", "run")
    if task == "teardown":  # deletes what the terminal's consent lists; it takes the run's lock itself
        return commands.teardown_work(folder)
    if task == "reconcile":  # needs no AWS: the run's profile is not loaded
        return _reconcile_work(folder)
    if task == "design":  # needs no AWS either
        return commands.design_work(folder)
    lock = "claude" if task == "claude" else "run"
    try:
        folder.lock(lock)
    except Stop as stop:
        return commands._fail(stop)
    try:
        folder.event("worker_started", pid=os.getpid(), task=task)
        if task == "claude":
            return _claude_work(ctx)
        if task == "run" and claude_only(folder.state):
            raise Stop(Outcome.REFUSED, "this run is Claude-only: it has no AWS Transform assessment; reframe resume continues the Claude assessment")
        if task == "run" and folder.state.get("status") != Outcome.DONE.value:
            outcome = pipeline.work(ctx, on_resources=lambda: commands.start_claude_if_ready(folder))
            commands.say(f"{outcome.value}: {folder.state.get('message', '')}\n")
        # pipeline 2 asked for after pipeline 1's resources existed, and not running: start it now
        commands.start_claude_if_ready(folder)
        return 0
    except Stop as stop:
        pipeline.record_stop(ctx, stop)
        return commands._fail(stop)
    except Exception as error:  # noqa: BLE001 - recorded so status can show it; the traceback is in worker.log
        failure = Stop(Outcome.FAILED, f"{type(error).__name__}: {str(error)[:400]}")
        pipeline.record_stop(ctx, failure)
        import traceback
        traceback.print_exc()
        return commands._fail(failure)
    finally:
        folder.unlock(lock)


def _reconcile_work(folder: RunFolder) -> int:
    from reframe.reconcile import pipeline as reconcile_pipeline
    try:
        folder.lock("reconcile")
    except Stop as stop:
        return commands._fail(stop)
    try:
        folder.event("worker_started", pid=os.getpid(), task="reconcile")
        from reframe.claude.limits import until_reset
        outcome = until_reset(lambda: reconcile_pipeline.work(folder), lambda stop: reconcile_pipeline.record_stop(folder, stop), folder,
                              "the reconciliation")  # P2-19
        commands.say(f"reconciliation {outcome.value}: {(folder.state.get('reconcile') or {}).get('message', '')}\n")
        return 0
    except Stop as stop:
        reconcile_pipeline.record_stop(folder, stop)
        return commands._fail(stop)
    except Exception as error:  # noqa: BLE001 - recorded so status can show it; the traceback is in worker.log
        failure = Stop(Outcome.FAILED, f"{type(error).__name__}: {str(error)[:400]}")
        reconcile_pipeline.record_stop(folder, failure)
        import traceback
        traceback.print_exc()
        return commands._fail(failure)
    finally:
        folder.unlock("reconcile")


def _claude_work(ctx) -> int:
    from reframe.claude import pipeline as claude_pipeline
    try:
        from reframe.claude.limits import until_reset
        outcome = until_reset(lambda: claude_pipeline.work(ctx), lambda stop: claude_pipeline.record_stop(ctx, stop), ctx.folder,
                              "the Claude assessment")  # P2-19: waits for Claude's usage limit to reset, then continues
        commands.say(f"Claude assessment {outcome.value}: {(ctx.state.get('claude') or {}).get('message', '')}\n")
        return 0
    except Stop as stop:
        claude_pipeline.record_stop(ctx, stop)
        return commands._fail(stop)
    except NotSent as error:  # an expired AWS sign-in (graph stage) waits for the person, like pipeline 1; a Claude-only run makes no AWS call
        failure = Stop(Outcome.WAITING_SIGNIN, f"{error}. Sign in with aws sso login --profile {ctx.state.get('profile')}, then run reframe resume")
        claude_pipeline.record_stop(ctx, failure)
        return commands._fail(failure)
    except Exception as error:  # noqa: BLE001 - recorded so status can show it; the traceback is in worker.log
        failure = Stop(Outcome.FAILED, f"{type(error).__name__}: {str(error)[:400]}")
        claude_pipeline.record_stop(ctx, failure)
        import traceback
        traceback.print_exc()
        return commands._fail(failure)


def claude(args) -> int:
    """Pipeline 2 on a run whose pipeline 1 is done: record the request, then the worker runs stages C0 to C8."""
    from reframe.claude import pipeline as claude_pipeline
    from reframe.core import pipeline, ui
    try:
        folder = commands.find_run(args.run)
    except Stop as stop:
        return commands._fail(stop)
    state = folder.state
    if state.get("torn_down"):
        return commands._fail(Stop(Outcome.REFUSED, f"run {folder.root.name} is torn down; the Claude assessment needs a run whose resources are still there"))
    ctx = pipeline.Context.load(folder)
    settings = claude_pipeline.request(ctx, auth=args.auth, max_agents=args.max_agents, mode=args.mode, graph_load=args.graph_load,
                                       brief=bool(getattr(args, "brief", False)), stack=getattr(args, "stack", None))
    done = (folder.state.get("claude") or {}).get("status") == Outcome.DONE.value
    if done and not claude_pipeline.brief_due(ctx):
        ui.ok(f"The Claude assessment is already done for run {folder.root.name}. reframe compare --open shows the comparison.")
        return 0
    pid = folder.worker_pid("claude")
    if pid:
        ui.ok(f"Run {folder.root.name}: the Claude assessment is already running (process {pid}).")
        return 0
    problem = commands.claude_signin(settings["auth"], "run reframe claude again")  # P2-17: before the worker, not hours into it
    if problem:
        return commands._fail(problem)
    if not claude_pipeline.ready(ctx):
        if folder.worker_pid("run"):
            ui.ok(f"Recorded. Run {folder.root.name}'s AWS Transform assessment starts the Claude assessment as soon as its AWS resources exist.")
            return 0
        return commands._fail(Stop(Outcome.REFUSED, f"run {folder.root.name} has no AWS resources yet and the AWS Transform assessment is not running; the Claude assessment is "
                                           "recorded and starts when reframe resume has made them"))
    ui.section(f"Run {folder.root.name} · Claude assessment")
    ui.hint(f"{settings['mode']} mode · sign-in: {settings['auth']} · agent limit {settings['max_agents']}")
    if args.foreground:
        return commands.worker(type("Args", (), {"folder": str(folder.root), "task": "claude"})())
    pid = commands._start_worker(folder, "claude")
    if done:  # only the brief is left: the steps with receipts are not run again
        ui.panel(f"The plugin's brief runs in the background (process {pid}), after the finished assessment; the plugin puts it at about "
                 "five minutes. Claude's review is built again with the brief in it.\n"
                 "Follow it:        reframe status   ·   reframe events --follow\n"
                 "When it is done:  reframe report --open", "Started", "green")
        return 0
    ui.panel(f"The Claude assessment runs in the background (process {pid}), alongside the AWS Transform assessment if it is still running; on CardDemo it "
             "takes about two hours.\n"
             "Follow it:        reframe status   ·   reframe events --follow\n"
             "When it is done:  reframe compare --open   ·   reframe teardown", "Started", "green")
    return 0
