"""The guided `reframe run` and `reframe setup` (specification section 3, "The guided run").

Each step asks in the terminal and checks the answer before going on: prerequisites (installed only on a yes), the AWS
sign-in (the person signs in in their browser; Reframe never sees credentials), the source, the choices, a summary,
then one yes to start. The answers become the next run's defaults.
"""

from __future__ import annotations

import re
import shlex
import subprocess
import zipfile
from pathlib import Path
from typing import Any

from reframe.core import setup, ui
from reframe.core.shell import base_environment

REGION = re.compile(r"^[a-z]{2}(-[a-z]+)+-\d$")


# ---- 1. prerequisites ------------------------------------------------------------------------------


def _show(tools: list[setup.Tool]) -> None:
    rows = []
    for t in tools:
        status = "[green]✓ ready[/]" if t.ready else "[dim]optional[/]" if t.optional else "[red]✗ missing[/]"
        found = t.found or "—"
        rows.append((t.name, t.needed, found + (f"  [dim]{t.note}[/]" if t.note else ""), status))
    from rich.table import Table
    from rich import box
    grid = Table(box=box.SIMPLE, expand=True, show_edge=False)
    for name in ("Tool", "Needs", "Found", ""):
        grid.add_column(name, overflow="fold")
    for row in rows:
        grid.add_row(*row)
    ui.console.print(grid)


def _install(tool: setup.Tool, m: setup.Machine) -> None:
    if tool.install == "reframe-plugin":
        from reframe.claude import plugin
        ui.say(f"Reframe fetches Claude's code-modernization plugin {plugin.VERSION} from Anthropic's plugin repository at one pinned commit "
               "into ~/.reframe/tools, and loads it only for its own Claude runs. Nothing is installed into your Claude Code settings.")
        if not ui.yes(f"Fetch it now? ({tool.note})", default=True):
            return
        try:
            with ui.console.status("Fetching the plugin…"):
                plugin.fetch()
            ui.ok(f"code-modernization plugin {plugin.VERSION} ready")
        except Exception as error:  # noqa: BLE001 - shown to the person; nothing was changed
            ui.fail(f"The plugin was not fetched: {error}")
        return
    if tool.install == "reframe":
        ui.say(f"Reframe can install Terraform {setup.TERRAFORM_VERSION} for {m.name} from HashiCorp, check it against "
               "HashiCorp's SHA-256 sums, and keep it in ~/.reframe/tools. Your PATH and shell files are not changed.")
        if not ui.yes(f"Install Terraform {setup.TERRAFORM_VERSION} now?"):
            return
        try:
            with ui.console.status("Downloading and checking Terraform…"):
                path = setup.install_terraform(m)
            ui.ok(f"Terraform {setup.TERRAFORM_VERSION} installed at {path}")
        except (RuntimeError, OSError, subprocess.SubprocessError) as error:
            ui.fail(f"Terraform was not installed: {error}")
        return
    ui.say(f"To install {tool.name} on {m.name}, Reframe would run:")
    ui.command(tool.install or "")
    if tool.optional:
        prompt, default = f"Install {tool.name} now? ({tool.note})", False
    else:
        prompt, default = "Run it now?", True
    if ui.yes(prompt, default):
        if setup.run_in_terminal(tool.install or ""):
            ui.ok(f"{tool.name}: the install command finished")
        else:
            ui.fail(f"{tool.name}: the install command did not finish; see its output above")
        setup.use_saved_paths()


def prerequisites(m: setup.Machine, tools_wanted: str = "both") -> bool:
    ui.section("1  Prerequisites")
    pick = setup.for_claude_only if tools_wanted == "claude" else (lambda found: found)
    ui.hint(f"What a run needs, checked on {m.name}.")
    offered: set[str] = set()
    while True:
        with ui.console.status("Checking…"):
            tools = pick(setup.check(m))
        _show(tools)
        required = [t for t in tools if not t.ready and not t.optional]
        optional = [t for t in tools if not t.ready and t.optional and t.install and t.key not in offered]
        if not required and not optional:
            ui.ok("Everything a run needs is ready.")
            return True
        uv_missing = not next((t for t in tools if t.key == "uv"), setup.Tool("uv", "", "", ready=True)).ready  # a Claude-only run has no uv
        claude_missing = not next(t for t in tools if t.key == "claude").ready
        todo = [t for t in required + optional if t.key not in offered and not (t.key == "mcp" and uv_missing)
                and not (t.key == "plugin" and claude_missing)]
        if not todo:
            break  # every missing tool was offered once; what is left was declined, did not install, or waits for uv
        for tool in todo:
            offered.add(tool.key)
            ui.console.print()
            if not tool.install:
                ui.warn(f"{tool.name}: Reframe has no install command for {m.name}. Install it, then run reframe run again.")
                continue
            _install(tool, m)
        setup.use_saved_paths()
    missing = [t for t in pick(setup.check(m)) if not t.ready and not t.optional]
    if not missing:
        ui.ok("Everything a run needs is ready.")
        return True
    ui.console.print()
    ui.fail("Still missing: " + ", ".join(t.name for t in missing) + ".")
    for t in missing:
        if t.install == "reframe":
            ui.say(f"{t.name}: run reframe run again and answer yes to let Reframe install it, or point Reframe at your own "
                   f"{t.needed} build with REFRAME_TERRAFORM=/path/to/terraform.")
        elif t.install:
            ui.say(f"{t.name}:")
            ui.command(t.install)
    ui.hint("Then run reframe run again.")
    return False


# ---- 2. sign-in -------------------------------------------------------------------------------------


def sign_in() -> setup.SignIn | None:
    ui.section("2  AWS sign-in")
    config = setup.load_config()
    names = setup.profiles()
    if not names:
        ui.warn("The AWS CLI has no profiles yet.")
        ui.say("Reframe can start the AWS CLI's own set-up for IAM Identity Center (SSO), which asks for your start URL and region:")
        ui.command("aws configure sso")
        if not ui.yes("Run it now?"):
            return None
        setup.run_in_terminal("aws configure sso")
        names = setup.profiles()
        if not names:
            ui.fail("Still no AWS profile. Set one up, then run reframe run again.")
            return None
    saved = config.get("profile")
    default = names.index(saved) + 1 if saved in names else 1
    profile = names[ui.choose("Which AWS profile should Reframe use?", [(n, "last used" if n == saved else "") for n in names], default) - 1]
    region = ui.ask("AWS region", config.get("region") or "us-east-1",
                    check=lambda v: None if REGION.match(v) else "Enter a region such as us-east-1")
    for _ in range(3):
        with ui.console.status(f"Checking the sign-in for {profile}…"):
            state = setup.signed_in(profile, region)
        if state.account:
            ui.ok(f"Signed in with {profile} to account …{state.account[-4:]} in {region}")
            setup.save_config(profile=profile, region=region)
            return state
        if state.expired or state.sso:
            ui.warn(f"{profile} is not signed in.")
            ui.say("Reframe can run the sign-in for you. Your browser opens, and you sign in there; Reframe never sees your credentials:")
            ui.command(f"aws sso login --profile {shlex.quote(profile)}")
            if not ui.yes("Sign in now?"):
                return None
            setup.run_in_terminal(f"aws sso login --profile {shlex.quote(profile)}")
            continue
        ui.fail(f"{profile} could not be used: {state.problem}")
        ui.hint(f"Check the profile with aws configure list --profile {profile}, then run reframe run again.")
        return None
    ui.fail("The sign-in did not complete. Run reframe run again when you are signed in.")
    return None


# ---- 3. source ---------------------------------------------------------------------------------------


def _reachable(url: str) -> str | None:
    try:
        result = subprocess.run(["git", "ls-remote", "--heads", url], capture_output=True, text=True, timeout=120,
                                env={**base_environment(), "GIT_TERMINAL_PROMPT": "0"})
    except (OSError, subprocess.TimeoutExpired):
        return "Git could not reach it; check the URL and your network"
    return None if result.returncode == 0 else "Git cannot read that repository; check the URL and that you have access"


def source() -> tuple[str, str | None] | None:
    from reframe.source.snapshot import S3, URL
    ui.section("3  Source")
    form = ui.choose("Where is the legacy source?", [("A GitHub or Git URL", "https://github.com/<owner>/<repo>"),
                                                        ("A local folder", "a Git checkout or a plain folder"),
                                                        ("A local ZIP file", ""),
                                                        ("An S3 location", "s3://<bucket>/<key>.zip or s3://<bucket>/<prefix>/, read with your AWS sign-in")],
                     setup.load_config().get("source_form") or 1)
    if form == 4:
        location = ui.ask("S3 location", check=lambda v: None if S3.match(v or "") else "Enter s3://<bucket>/<key>.zip or s3://<bucket>/<prefix>/")
        setup.save_config(source_form=4)
        return location, None
    if form == 1:
        def check_url(value: str) -> str | None:
            if not URL.match(value):
                return "Enter a Git URL, such as https://github.com/owner/repo"
            with ui.console.status("Checking the repository…"):
                return _reachable(value)
        url = ui.ask("Repository URL", check=check_url)
        ref = ui.ask("Branch, tag or commit (Enter for the default branch)", "") or None
        setup.save_config(source_form=1)
        return url, ref
    if form == 2:
        folder = ui.ask("Folder", check=lambda v: None if v and Path(v).expanduser().is_dir() else "That is not a folder")
        path = str(Path(folder).expanduser().resolve())
        ref = None
        if (Path(path) / ".git").exists():
            ref = ui.ask("Branch, tag or commit to assess (Enter for what is checked out)", "") or None
        setup.save_config(source_form=2)
        return path, ref
    archive = ui.ask("ZIP file", check=lambda v: None if v and Path(v).expanduser().is_file() and zipfile.is_zipfile(Path(v).expanduser())
                     else "That is not a ZIP file")
    setup.save_config(source_form=3)
    return str(Path(archive).expanduser().resolve()), None


def stack(chosen_source: str) -> tuple[str | None, str | None]:
    """The stack profile of a local source (L1-01), shown before the run starts; asked only when no family carries most of
    the code. Returns the family (None when it is not known yet) and what the person chose (None to keep what was found).
    A Git URL is profiled after the snapshot."""
    from reframe.source import profile
    path = Path(chosen_source)
    if not path.exists():
        ui.hint("The stack profile is worked out after the snapshot; reframe status shows it.")
        return None, None
    with ui.console.status("Working out the stack…"):
        found = profile.profile_folder(path) if path.is_dir() else profile.profile_archive(path)
    ui.state("Stack", profile.summary(found), "")
    if found["found"] != "mixed":
        return found["found"], None
    families = list(profile.FAMILIES)
    picked = ui.choose("No family carries most of the code. Which is it?", [(f, "") for f in families], len(families))
    told = families[picked - 1]
    return told, None if told == "mixed" else told


# ---- 4 and 5. choices, summary, start ----------------------------------------------------------------


def choices(chosen_source: str) -> dict[str, Any]:
    from reframe.core.runfolder import PROJECT, project_name
    ui.section("4  Choices")
    mode = ("autonomous", "interactive")[ui.choose("How should AWS Transform's questions be answered?", [
        ("Autonomous", "Reframe answers them and records why (recommended)"),
        ("Interactive", "you answer each one with reframe answer")]) - 1]
    try:
        default = project_name(chosen_source.rstrip("/").removesuffix(".zip"))
    except Exception:  # noqa: BLE001 - a name Reframe cannot derive is simply asked for
        default = None
    project = ui.ask("Project name (lower-case letters, digits and hyphens; used in AWS resource names)", default,
                     check=lambda v: None if PROJECT.match(v) else "Use 1 to 30 lower-case letters, digits or hyphens, starting with a letter or digit")
    graph = ("new", "existing")[ui.choose("Neptune graph for AWS Transform", [
        ("A new graph for this run", "its own private network; billed until reframe teardown"),
        ("An existing Neptune cluster", "Reframe lists the clusters in the region and checks each; used as it is, never changed")]) - 1]
    picked: dict[str, Any] = {"mode": mode, "project": project, "graph": graph, "claude": None}
    picked["claude"] = claude_choice()
    return picked


def which_tools() -> str:
    """Asked first (docs/release-1.md, section 2): a Claude-only run needs no AWS account and asks nothing about AWS."""
    ui.section("Tools")
    return ("both", "claude")[ui.choose("Which assessments should this run use?", [
        ("AWS Transform and Claude", "both assessments, compared and reconciled against the code; needs an AWS account with AWS Transform"),
        ("Claude only", "Claude's code-modernization plugin, every rule checked against the code; no AWS at all")]) - 1]


def claude_only_choices(chosen_source: str) -> dict[str, Any]:
    from reframe.core.runfolder import PROJECT, project_name
    ui.section("4  Choices")
    mode = ("autonomous", "interactive")[ui.choose("How should the plugin's questions be answered?", [
        ("Autonomous", "Reframe answers them and records why (recommended)"),
        ("Interactive", "you answer each one with reframe answer")]) - 1]
    try:
        default = project_name(chosen_source.rstrip("/").removesuffix(".zip"))
    except Exception:  # noqa: BLE001 - a name Reframe cannot derive is simply asked for
        default = None
    project = ui.ask("Project name (lower-case letters, digits and hyphens)", default,
                     check=lambda v: None if PROJECT.match(v) else "Use 1 to 30 lower-case letters, digits or hyphens, starting with a letter or digit")
    return {"mode": mode, "project": project, "claude": claude_choice(alone=True)}


def claude_only_summary(chosen_source: str, ref: str | None, picked: dict[str, Any]) -> bool:
    ui.section("5  Summary")
    ui.table(("", ""), [("Source", chosen_source + (f" @ {ref}" if ref else "")), ("Tools", "Claude only, with your Claude subscription"),
                        ("Mode", picked["mode"]), ("Project", picked["project"]), ("Agent limit", str(picked["claude"]["max_agents"]))], ("bold", None))
    ui.say("Reframe creates nothing outside this computer: the snapshot and every result stay in the run folder. On CardDemo the assessment "
           "takes about two hours.")
    return ui.yes("Start the run?")


def claude_choice(alone: bool = False) -> dict[str, Any] | None:
    """Pipeline 2, offered with yes as the default: after AWS Transform finishes, the same snapshot is assessed with Claude.
    On a Claude-only run it is the run itself, signed in with the Claude subscription or an Anthropic API key (Amazon Bedrock
    on a Claude-only run is chosen with reframe run --tools claude --auth bedrock --profile <profile>)."""
    ui.section("Claude assessment")
    signins = [("Your Claude subscription", "Claude Code's own sign-in (claude auth login)"),
               ("An Anthropic API key", "ANTHROPIC_API_KEY in this shell, billed at API prices; passed to Claude Code and never written")]
    if alone:
        auth = ("subscription", "api-key")[ui.choose("How should Claude sign in?", signins) - 1]
    elif not _also_claude():
        ui.hint("Later, run: reframe claude")
        return None
    else:
        auth = ("subscription", "api-key", "bedrock")[ui.choose("How should Claude sign in?", signins + [
            ("Amazon Bedrock", "Claude models billed to the AWS account, with this AWS profile or AWS_BEARER_TOKEN_BEDROCK")]) - 1]
    return _claude_settings(auth)


def _also_claude() -> bool:
    ui.say("Reframe can also assess the same snapshot with Claude's code-modernization plugin, alongside AWS Transform: it starts as "
           "soon as the run's Neptune graph exists, shows its results in the same business review, and builds a page comparing the two.")
    return ui.yes("Assess the same snapshot with Claude as well?", default=True)


def _claude_settings(auth: str, limit_too: bool = True) -> dict[str, Any]:
    from reframe.claude import plugin, preflight
    from reframe.claude.pipeline import DEFAULT_MAX_AGENTS
    from reframe.claude.runner import environment
    if auth == "subscription":
        ok, found, _ = preflight.signin(preflight.auth_status(environment("subscription")))  # its expiry too (P2-17)
        if ok:
            ui.ok(f"Claude Code is signed in ({found}).")
        else:
            ui.warn(f"Claude Code: {found}.")
            if ui.yes("Run claude auth login now? You sign in in your browser.", default=True):
                setup.run_in_terminal("claude auth login")
    elif auth == "api-key":
        import os
        if os.environ.get("ANTHROPIC_API_KEY", "").strip():
            ui.ok("ANTHROPIC_API_KEY is set; Claude's steps are billed to it at API prices.")
        else:
            ui.warn("ANTHROPIC_API_KEY is not set in this shell. Export it, then start the run again; Reframe passes it to Claude Code "
                    "and never writes it.")
    if not plugin.fetched():
        ui.say(f"Reframe uses the code-modernization plugin {plugin.VERSION}, fetched from Anthropic's plugin repository at a pinned commit.")
        if ui.yes("Fetch it now?", default=True):
            with ui.console.status("Fetching the plugin…"):
                plugin.fetch()
            ui.ok(f"Plugin {plugin.VERSION} ready.")
    if not limit_too:
        return {"auth": auth}
    ui.hint("Rule extraction starts many agents at once: on CardDemo about 370 to 555, up to about 9 million tokens and an hour.")
    limit = ui.ask("Agent limit for rule extraction (Reframe stops and asks if the estimate is higher)", str(DEFAULT_MAX_AGENTS),
                   check=lambda v: None if v.isdigit() and int(v) > 0 else "Enter a whole number of agents")
    return {"auth": auth, "max_agents": int(limit)}


def summary(chosen_source: str, ref: str | None, sign: setup.SignIn, picked: dict[str, Any]) -> bool:
    ui.section("5  Summary")
    rows = [("Source", chosen_source + (f" @ {ref}" if ref else "")),
            ("AWS", f"{sign.profile} · {sign.region} · account …{(sign.account or '')[-4:]}"),
            ("Mode", picked["mode"]), ("Project", picked["project"]),
            ("Neptune", "a new graph, billed until reframe teardown" if picked["graph"] == "new" else "an existing cluster, chosen next"),
            ("Alongside", (f"Claude assessment of the same snapshot, from when Neptune is ready ({picked['claude']['auth']}, up to {picked['claude']['max_agents']} agents)"
                      if picked.get("claude") else "AWS Transform only; reframe claude adds the Claude assessment later"))]
    ui.table(("", ""), rows, ("bold", None))
    ui.say("Reframe will create S3 buckets, IAM roles" + (", a private network and a Neptune Serverless graph" if picked["graph"] == "new" else "") +
           ", and an AWS Transform workspace, connector and job. A run takes about an hour. Nothing is removed until you run reframe teardown.")
    return ui.yes("Start the run?")


def brief_options(args, legacy: str | None = None) -> dict[str, Any]:
    """--brief and --stack (and the family, for a Claude-only run), only when given: the plugin's brief is asked for,
    never offered by the guided run."""
    given = (("brief", bool(getattr(args, "brief", False))), ("stack", getattr(args, "stack", None)), ("legacy", legacy))
    return {key: value for key, value in given if value}


def _reader(sign: setup.SignIn | None) -> dict[str, Any]:
    """The AWS profile and region a Claude-only run reads its S3 source with, when it has one."""
    return {"profile": sign.profile, "region": sign.region} if sign else {}


def run(args) -> int:
    from reframe.core import commands
    if not ui.interactive():
        ui.fail("The guided reframe run asks questions, so it needs a terminal. Without one, pass --source (and --profile).")
        return 2
    ui.header()
    m = setup.machine()
    if m.system == "windows":
        ui.fail("Reframe runs on macOS and Linux. On Windows, install WSL2 and run Reframe inside it.")
        return 2
    try:
        if which_tools() == "claude":
            if not prerequisites(m, "claude"):
                return 1
            picked_source = source()
            if picked_source is None:
                return 1
            chosen, ref = picked_source
            reader = None
            if chosen.startswith("s3://"):  # read with the AWS sign-in; a Claude-only run still makes no AWS resources
                reader = sign_in()
                if reader is None:
                    return 1
            _, legacy = stack(chosen)
            picked = claude_only_choices(chosen)
            if not claude_only_summary(chosen, ref, picked):
                ui.hint("Nothing was started or created.")
                return 0
            return commands.start_claude_only(source=chosen, ref=ref, mode=picked["mode"], project=picked["project"],
                                              foreground=bool(getattr(args, "foreground", False)), max_agents=picked["claude"]["max_agents"],
                                              auth=picked["claude"]["auth"], **_reader(reader), **brief_options(args, legacy))
        if not prerequisites(m):
            return 1
        sign = sign_in()
        if sign is None:
            return 1
        picked_source = source()
        if picked_source is None:
            return 1
        chosen, ref = picked_source
        family, legacy = stack(chosen)
        if family and family != "mainframe":  # AWS Transform is not offered (docs/any-legacy.md, section 5.1)
            ui.warn("AWS Transform writes requirements only for mainframe code, so this run is Claude only, with no AWS.")
            picked = claude_only_choices(chosen)
            if not claude_only_summary(chosen, ref, picked):
                ui.hint("Nothing was started or created.")
                return 0
            return commands.start_claude_only(source=chosen, ref=ref, mode=picked["mode"], project=picked["project"],
                                              foreground=bool(getattr(args, "foreground", False)), max_agents=picked["claude"]["max_agents"],
                                              auth=picked["claude"]["auth"], **_reader(sign if chosen.startswith("s3://") else None),
                                              **brief_options(args, legacy))
        picked = choices(chosen)
        if not summary(chosen, ref, sign, picked):
            ui.hint("Nothing was started or created.")
            return 0
    except (EOFError, KeyboardInterrupt):
        ui.console.print()
        ui.hint("Stopped. Nothing was started or created.")
        return 130
    claude = {**picked["claude"], **brief_options(args)} if picked.get("claude") else None
    return commands.start(source=chosen, profile=sign.profile, ref=ref, mode=picked["mode"], region=sign.region, project=picked["project"],
                          graph=picked["graph"], terraform=None, foreground=bool(getattr(args, "foreground", False)), claude=claude,
                          **({"legacy": legacy} if legacy else {}),
                          **({"stack": args.stack} if getattr(args, "stack", None) and not claude else {}))  # P4-17


def setup_only(args) -> int:
    if not ui.interactive():
        ui.fail("reframe setup asks questions, so it needs a terminal.")
        return 2
    alone = getattr(args, "tools", "both") == "claude"
    ui.header("SETUP · prerequisites" + ("" if alone else " and AWS sign-in"))
    m = setup.machine()
    if m.system == "windows":
        ui.fail("Reframe runs on macOS and Linux. On Windows, install WSL2 and run Reframe inside it.")
        return 2
    try:
        if alone:
            if not prerequisites(m, "claude"):
                return 1
            _claude_settings("subscription", limit_too=False)  # Claude Code's sign-in and the plugin
            ui.console.print()
            ui.ok("Set up for Claude only. Start a run with:")
            ui.command("reframe run --tools claude --source <folder | file.zip | github-url>")
            return 0
        if not prerequisites(m) or sign_in() is None:
            return 1
    except (EOFError, KeyboardInterrupt):
        ui.console.print()
        ui.hint("Stopped.")
        return 130
    ui.console.print()
    ui.ok("Set up. Start a run with:")
    ui.command("reframe run")
    return 0
