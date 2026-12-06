"""The command handlers behind reframe's CLI (specification section 3), one module per command group:

| Module         | Commands                                   |
|----------------|--------------------------------------------|
| `starting`     | run, resume, claude and the worker         |
| `reading`      | status, events, report, compare            |
| `answering`    | answer                                     |
| `reconciling`  | reconcile, review                          |
| `designing`    | design, export                             |
| `sharing`      | publish, reports                           |
| `tearing_down` | teardown                                   |

The helpers every command shares are here. The command modules look them up through this package
(`commands.say`, `commands.find_run`, `commands._start_worker`, and the commands that start others), never by
importing them, so `reframe.core.commands.<name>` is the one place each is found and replaced in a test.
"""

from __future__ import annotations

import subprocess
import sys

from reframe.core.errors import EXIT_CODES, Stop
from reframe.core.runfolder import RunFolder, find_run


def say(text: str) -> None:
    sys.stdout.write(text)  # the current stdout, so output can be redirected


def _fail(stop: Stop) -> int:
    from reframe.core import ui
    ui.error(f"{stop.outcome.value}: {stop.message}")
    return EXIT_CODES[stop.outcome]


def _prompt(text: str) -> str:
    if not sys.stdin.isatty():
        raise EOFError
    return input(text)


def _start_worker(folder: RunFolder, task: str = "run") -> int:
    log = folder.path("worker.log").open("a")
    process = subprocess.Popen([sys.executable, "-m", "reframe", "worker", str(folder.root), "--task", task], stdin=subprocess.DEVNULL,
                               stdout=log, stderr=log, start_new_session=True, cwd=str(folder.root))
    return process.pid


# the commands, after the helpers they look up here
from reframe.core.commands.starting import (  # noqa: E402
    _claude_wanted as _claude_wanted, aws_signin, claude, claude_signin, resume, run, start, start_claude_if_ready, start_claude_only, worker)
from reframe.core.commands.reconciling import reconcile, review  # noqa: E402
from reframe.core.commands.designing import design, design_work, export  # noqa: E402
from reframe.core.commands.sharing import publish, reports  # noqa: E402
from reframe.core.commands.reading import (  # noqa: E402
    CLAUDE_NEXT, NEXT, STATUS_STYLE, STEP_STYLE, _claude_status as _claude_status, _reconcile_status as _reconcile_status,
    claude_next, compare, events, report, status)
from reframe.core.commands.answering import answer  # noqa: E402
from reframe.core.commands.tearing_down import teardown, teardown_work  # noqa: E402

__all__ = ["say", "find_run",
           "run", "start", "start_claude_only", "start_claude_if_ready", "resume", "worker", "claude", "claude_signin", "aws_signin",
           "status", "events", "report", "compare", "claude_next", "NEXT", "STATUS_STYLE", "STEP_STYLE", "CLAUDE_NEXT",
           "answer", "reconcile", "review", "design", "design_work", "export", "publish", "reports", "teardown", "teardown_work"]
