"""P2-19: wait for Claude's usage limit to reset, then try again, instead of stopping for a person.

On the CardDemo run of 1 December 2026, rule extraction reached the subscription's usage limit at 06:55 UTC and the run
waited about six hours, until the owner typed reframe resume. Every Claude step already continues where it stopped when it
runs again (a step's receipt, its session, the plugin's resumable workflow), so a background worker that meets the limit
now records that it is waiting, sleeps, and runs its stage again: every WAIT_MINUTES, for up to WAIT_HOURS from the first
try that met the limit. A try that ran for a while before meeting the limit again made progress, so the clock starts again.
After WAIT_HOURS (a weekly limit, say) the run stops as before, and reframe resume continues it.

The wait follows the clock, not the time the computer is awake. On the CardDemo reconciliation of 2 December 2026 a laptop
slept with its lid closed, and one sleep of 30 minutes, which counts only awake time on macOS, ended 2 hours 21 minutes
later. Sleeping in steps of STEP_SECONDS and checking the clock after each one tries again within a minute of waking.

reframe status shows the wait and the time of the next try, from the stage's own message.
"""

from __future__ import annotations

import time
from datetime import datetime, timezone
from typing import Callable, TypeVar

from reframe.core.errors import Outcome, Stop

WAIT_MINUTES = 30
WAIT_HOURS = 6
PROGRESS_MINUTES = 10  # a try that ran this long before meeting the limit again did some work
STEP_SECONDS = 60  # the longest single sleep: a computer that slept through the retry time tries again this soon after waking

T = TypeVar("T")


class LimitReached(Stop):
    """A Claude step ended on Claude's usage limit; running the stage again after the limit resets continues it."""

    def __init__(self, reason: str, then: str) -> None:
        super().__init__(Outcome.WAITING_HUMAN, f"{reason}. {then}")
        self.reason = reason  # without what to do: a worker that waits says that instead


def _clock(seconds: float) -> str:
    return datetime.fromtimestamp(seconds, timezone.utc).strftime("%H:%M UTC")


def until_reset(work: Callable[[], T], waiting: Callable[[Stop], None], folder, what: str, *,
                sleep: Callable[[float], None] | None = None, now: Callable[[], float] | None = None) -> T:
    """work(), run again after Claude's usage limit resets. `waiting` records the stage's waiting status, as a stop would."""
    sleep, now = sleep or time.sleep, now or time.time
    first: float | None = None
    while True:
        started = now()
        try:
            return work()
        except LimitReached as stop:
            ended = now()
            if first is None or ended - started >= PROGRESS_MINUTES * 60:
                first = started
            if ended - first + WAIT_MINUTES * 60 > WAIT_HOURS * 3600:
                raise Stop(Outcome.WAITING_HUMAN, f"{stop.reason}. Reframe tried again every {WAIT_MINUTES} minutes for {WAIT_HOURS} "
                                                  "hours and the limit has not reset (a weekly limit, perhaps): when it has, run "
                                                  "reframe resume") from stop
            retry = ended + WAIT_MINUTES * 60
            waiting(Stop(Outcome.WAITING_HUMAN, f"{stop.reason}. Reframe waits for the limit to reset and tries again by itself at "
                                                f"{_clock(retry)} (every {WAIT_MINUTES} minutes, until {_clock(first + WAIT_HOURS * 3600)}); "
                                                "nothing to do meanwhile"))
            folder.event("claude_limit_wait", what=what, retry_at=_clock(retry))
            while (left := retry - now()) > 0:
                sleep(min(left, STEP_SECONDS))
            folder.event("claude_limit_retry", what=what)
