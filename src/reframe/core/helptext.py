"""`reframe --help` and each command's help, in the look of the first console (specification section 3).

The header panel, then a table of commands or options with what each does, then common examples. Errors in the
arguments keep argparse's short usage message on standard error.
"""

from __future__ import annotations

import argparse

from reframe.core import ui

EXAMPLES = {
    "reframe": [
        ("reframe", "the home screen: your runs, the next step and a menu"),
        ("reframe run", "a guided run: checks the prerequisites, the AWS sign-in and the source, then starts"),
        ("reframe run --source <folder | file.zip | github-url>", "start straight away, with no questions"),
        ("reframe run --tools claude --source <source>", "Claude only: no AWS account, nothing to tear down"),
        ("reframe status", "where the latest run is, and what to do next"),
        ("reframe answer", "AWS's waiting question, in interactive mode"),
        ("reframe report --open", "open the business review in the browser"),
        ("reframe claude", "the Claude assessment: the same snapshot, assessed with Claude as well"),
        ("reframe compare --open", "open the page comparing AWS Transform and Claude"),
        ("reframe export --to xlsx", "the reconciled requirements and business rules as an Excel workbook"),
        ("reframe design --open", "the design: screens, journeys, the prototype, final specifications and the AI-DLC package"),
        ("reframe publish --to aws", "upload the run's source, results and cleaned reports to your account's private bucket"),
        ("reframe reports", "list the published reports; reframe reports open <project> opens the latest"),
        ("reframe teardown", "remove the AWS resources the run created"),
    ],
    "run": [
        ("reframe run", "guided: asks for everything it needs"),
        ("reframe run --source https://github.com/<owner>/<repo>", "a GitHub repository, latest commit"),
        ("reframe run --tools claude --source app.zip", "Claude only, with no AWS: the assessment, then reframe reconcile and reframe design"),
        ("reframe run --source ~/code/app --ref release-1", "a local Git checkout, at a branch, tag or commit"),
        ("reframe run --source app.zip --mode interactive", "a ZIP file; you answer AWS's questions with reframe answer"),
    ],
    "answer": [
        ("reframe answer", "show the waiting question and its numbered options"),
        ("reframe answer 1 3", "choose options 1 and 3"),
        ('reframe answer --text "Yes, proceed"', "answer a question that has no options"),
    ],
    "status": [("reframe status", "the latest run"), ("reframe status --run <id>", "another run, by the ID the home screen shows")],
    "events": [("reframe events --follow", "keep printing new events until Ctrl+C")],
    "report": [("reframe report --open", "build the report again and open it")],
    "claude": [("reframe claude", "start the Claude assessment on the latest run, now or as soon as its AWS resources exist"),
               ("reframe claude --max-agents 650", "a higher agent limit, so a larger estimate does not stop to ask"),
               ("reframe claude --brief", "add the plugin's brief; with no --stack, the plugin recommends one")],
    "compare": [("reframe compare --open", "build the comparison page again and open it")],
    "reconcile": [("reframe reconcile", "reconcile the latest run: Reframe shows the estimate and stops above the batch limit"),
                  ("reframe reconcile --context ~/carddemo-context", "with documents, review exports and answered questions"),
                  ("reframe reconcile --max-batches 120", "go ahead with a larger estimate"),
                  ("reframe reconcile --open", "open the reconciliation page")],
    "review": [("reframe review --context ~/carddemo-context", "each reviewer's coverage, sign-offs and disagreements in the folder's review downloads")],
    "export": [("reframe export --to xlsx", "the latest run's reconciled results as an Excel workbook in its run folder"),
               ("reframe export --to xlsx --out ~/Desktop --open", "write it to a folder and open it"),
               ("reframe export --to xlsx --context ~/carddemo-context", "with the reviewers' marks from the downloads in a folder")],
    "design": [("reframe design", "a design round on the latest run: only what new context touches is redone"),
               ("reframe design --plan", "what a round would redo, and why, with no Claude step"),
               ('reframe design --stack "React; Java 21 with Spring Boot; PostgreSQL"', "give the target stack: the data contracts get its types"),
               ("reframe design --package ~/handover/app", "copy the AI-DLC package, cleaned, into an empty folder"),
               ("reframe design --check ~/handover/app", "the placeholders still to fill in a copy of the package"),
               ("reframe design --open", "open the design page, with the prototype")],
    "publish": [("reframe publish --to aws", "upload the run's source, results and reports to the private bucket in your AWS account"),
                ("reframe publish --to reports/my-system", "write the copy into a folder"),
                ("reframe publish --to pages --repo my-org/reports", "publish the copy to a public GitHub Pages site, after you type yes")],
    "reports": [("reframe reports", "list the published reports"),
                ("reframe reports open <project>", "download the project's latest report with your AWS sign-in and open it"),
                ("reframe reports open <project> --run <run>", "an older run of the project"),
                ("reframe reports download <project> --to <folder>", "save the latest report in a folder, to keep or send on"),
                ("reframe reports teardown", "remove the bucket and every report in it, after your consent")],
    "setup": [("reframe setup", "everything a run with both tools needs, and the AWS sign-in"),
              ("reframe setup --tools claude", "only Git, Claude Code and the plugin, for a Claude-only run")],
    "resume": [("reframe resume", "continue the latest run, and its Claude assessment or reconciliation if they stopped too")],
    "teardown": [("reframe teardown", "list the latest run's AWS resources, then remove them after you type yes")],
}


def _commands(parser: argparse.ArgumentParser) -> list[tuple[str, str]]:
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            return [(choice.dest, choice.help or "") for choice in action._choices_actions]
    return []


def _option(action: argparse.Action) -> str:
    if not action.option_strings:
        return f"<{action.dest}>" + (" ..." if action.nargs in ("*", "+") else "")
    names = ", ".join(action.option_strings)
    if action.nargs == 0:
        return names
    if action.choices:
        return f"{names} {'|'.join(map(str, action.choices))}"
    metavar = action.metavar if isinstance(action.metavar, str) and action.metavar else action.dest
    return f"{names} <{metavar.lower()}>"


def _options(parser: argparse.ArgumentParser) -> list[tuple[str, str]]:
    rows = []
    for action in parser._actions:
        if isinstance(action, (argparse._HelpAction, argparse._SubParsersAction)) or action.help == argparse.SUPPRESS:
            continue
        rows.append((_option(action), action.help or ""))
    return rows


def _examples(name: str) -> None:
    examples = EXAMPLES.get(name)
    if examples:
        ui.section("Examples")
        ui.table(("", ""), examples, ("bright_cyan", "dim"))


def show(parser: argparse.ArgumentParser) -> None:
    name = parser.prog.split()[-1]
    if name == "reframe":
        ui.header()
        ui.section("Commands")
        ui.table(("Command", "What it does"), [("reframe " + c, h) for c, h in _commands(parser)], ("bold bright_cyan", None))
        _examples(name)
        ui.section("Options")
        ui.table(("", ""), _options(parser) + [("-h, --help", "this help")], ("bright_cyan", None))
        ui.hint("reframe <command> --help shows a command's options.")
        return
    ui.section(parser.prog)
    if parser.description:
        ui.say(parser.description)
    rows = _options(parser)
    if rows:
        ui.section("Options")
        ui.table(("Option", "What it does"), rows, ("bright_cyan", None))
    _examples(name)


class Parser(argparse.ArgumentParser):
    """An argument parser whose --help is drawn in Reframe's console look."""

    def print_help(self, file=None) -> None:  # noqa: ARG002 - help goes to Reframe's console
        show(self)
