"""P2-19: a background worker that meets Claude's usage limit waits for it to reset and continues, instead of stopping for a
person. On the CardDemo run of 1 December 2026 the limit stopped rule extraction at 06:55 UTC and the run waited about six
hours for reframe resume."""
import types
import unittest
from unittest import mock

from reframe.claude import limits, steps
from reframe.claude.runner import StepResult
from reframe.core import commands
from reframe.core.errors import Outcome, Stop
from reframe.core.runfolder import find_run
from tests.core.test_commands import CommandsTest, ns

LIMIT = limits.LimitReached("Claude's usage limit was reached during extract-rules", "When it resets, run reframe resume")


class Clock:
    """A clock that a try moves forward by `took` minutes and a sleep by its own length. `lid` seconds pass during the first
    sleep as well: a laptop closed then, whose sleep counts only the time it is awake."""

    def __init__(self, took=1, lid=0):
        self.t, self.took, self.slept, self.lid = 1_764_571_200.0, took, [], lid  # 1 December 2026, 06:40 UTC

    def now(self):
        return self.t

    def sleep(self, seconds):
        self.slept.append(seconds)
        self.t += seconds + self.lid
        self.lid = 0

    def work(self, *results):
        tries = list(results)

        def work():
            self.t += self.took * 60
            result = tries.pop(0)
            if isinstance(result, Exception):
                raise result
            return result
        return work


class Folder:
    def __init__(self):
        self.events = []

    def event(self, name, **values):
        self.events.append((name, values))


class UntilResetTest(unittest.TestCase):
    def wait(self, clock, *results):
        waited, folder = [], Folder()
        value = limits.until_reset(clock.work(*results), waited.append, folder, "the Claude assessment", sleep=clock.sleep, now=clock.now)
        return value, waited, folder

    def test_it_waits_and_tries_again_until_the_limit_resets(self):
        clock = Clock()
        value, waited, folder = self.wait(clock, LIMIT, LIMIT, Outcome.DONE)
        self.assertEqual(value, Outcome.DONE)
        self.assertEqual(sum(clock.slept), limits.WAIT_MINUTES * 60 * 2)
        self.assertLessEqual(max(clock.slept), limits.STEP_SECONDS)  # in short sleeps, each followed by a look at the clock
        self.assertEqual(waited[0].outcome, Outcome.WAITING_HUMAN)
        self.assertIn("reached during extract-rules. Reframe waits for the limit to reset and tries again by itself at 07:11 UTC",
                      waited[0].message)
        self.assertIn("until 12:40 UTC", waited[0].message)
        self.assertNotIn("run reframe resume", waited[0].message)  # nothing for the person to do while it waits
        self.assertEqual([name for name, _ in folder.events], ["claude_limit_wait", "claude_limit_retry"] * 2)

    def test_after_six_hours_it_stops_for_reframe_resume(self):
        clock = Clock()
        with self.assertRaises(Stop) as raised:
            self.wait(clock, *[LIMIT] * 20)
        self.assertNotIsInstance(raised.exception, limits.LimitReached)  # it stops; the worker does not wait again
        self.assertIn("tried again every 30 minutes for 6 hours", raised.exception.message)
        self.assertIn("run reframe resume", raised.exception.message)
        self.assertLessEqual(sum(clock.slept), limits.WAIT_HOURS * 3600)
        self.assertEqual(sum(clock.slept), 11 * limits.WAIT_MINUTES * 60)  # a try (1 minute) and a wait (30 minutes), until the next would pass 6 hours

    def test_a_try_that_made_progress_starts_the_clock_again(self):
        clock = Clock(took=limits.PROGRESS_MINUTES + 50)  # each try works an hour before the limit stops it again
        value, waited, _ = self.wait(clock, *[LIMIT] * 8, Outcome.DONE)
        self.assertEqual(value, Outcome.DONE)
        self.assertEqual(len(waited), 8)

    def test_a_computer_that_slept_through_the_retry_time_tries_again_soon_after_waking(self):
        clock = Clock(lid=2 * 3600)  # the lid closed for two hours during the first sleep, as on 2 December 2026
        value, waited, folder = self.wait(clock, LIMIT, Outcome.DONE)
        self.assertEqual(value, Outcome.DONE)
        self.assertEqual(clock.slept, [limits.STEP_SECONDS])  # not a further 29 minutes after waking
        self.assertEqual([name for name, _ in folder.events], ["claude_limit_wait", "claude_limit_retry"])

    def test_any_other_stop_is_not_waited_on(self):
        for stop in (Stop(Outcome.WAITING_HUMAN, "waiting for reframe answer"), Stop(Outcome.WAITING_SIGNIN, "sign in")):
            clock = Clock()
            with self.assertRaises(Stop) as raised:
                self.wait(clock, stop)
            self.assertIs(raised.exception, stop)
            self.assertEqual(clock.slept, [])


class StopsTest(unittest.TestCase):
    def test_the_limit_and_missing_extraction_are_waited_on_and_a_sign_in_is_not(self):
        limit = steps.stop_for(StepResult("map", False, problem="limit"), "map")
        self.assertIsInstance(limit, limits.LimitReached)
        self.assertEqual(limit.outcome, Outcome.WAITING_HUMAN)
        self.assertIn("run reframe resume", limit.message)  # what a stop outside a waiting worker says, as before
        self.assertEqual(limit.reason, "Claude's usage limit was reached during map")
        self.assertNotIsInstance(steps.stop_for(StepResult("map", False, text="x", problem="signin"), "map"), limits.LimitReached)
        gaps = steps.gaps_stop({"rerun": ["CBTRN02C"], "failed": [], "skipped_phases": [], "refused_phases": []})
        self.assertIsInstance(gaps, limits.LimitReached)
        self.assertIn("1 modules missing", gaps.reason)
        self.assertIn("follow-up for just those modules", gaps.message)


class WorkersTest(CommandsTest):
    def setUp(self):
        super().setUp()
        self.clock = Clock()
        self.sleep = mock.Mock(side_effect=self.clock.sleep)
        timing = mock.patch("reframe.claude.limits.time", types.SimpleNamespace(time=self.clock.now, sleep=self.sleep))
        timing.start()
        self.addCleanup(timing.stop)

    def slept(self):
        return sum(call.args[0] for call in self.sleep.call_args_list)

    def worker(self, folder, task):
        return self.call(commands.worker, ns(folder=str(folder.root), task=task))

    def test_the_claude_worker_waits_and_continues(self):
        folder = self.aws_run()
        seen = []

        def work(ctx):
            if not seen:
                seen.append(1)
                raise LIMIT
            seen.append(dict(find_run(folder.root.name).state["claude"]))
            return Outcome.DONE
        with mock.patch("reframe.claude.pipeline.work", side_effect=work):
            self.assertEqual(self.worker(folder, "claude"), 0)
        self.assertEqual(self.slept(), limits.WAIT_MINUTES * 60)
        self.assertEqual(seen[1]["status"], Outcome.WAITING_HUMAN.value)  # what reframe status showed during the wait
        self.assertIn("tries again by itself", seen[1]["message"])
        self.assertIn("claude_limit_wait", [e["event"] for e in folder.events()])
        self.assertFalse(folder.path("claude.lock").exists())

    def test_the_reconcile_and_design_workers_wait_too(self):
        folder = self.claude_run(design={"round": 2, "status": "running", "request": {"auth": "subscription"}})
        with mock.patch("reframe.reconcile.pipeline.work", side_effect=[LIMIT, Outcome.DONE]) as work:
            self.assertEqual(self.worker(folder, "reconcile"), 0)
        self.assertEqual(work.call_count, 2)
        value = {"round": 2, "package": {"version": 1}, "problems": []}
        during = []

        def design_round(*a, **k):
            if not during:
                during.append(None)
                raise LIMIT
            during.append(dict(find_run(folder.root.name).state["design"]))
            return value
        with mock.patch("reframe.reconcile.pipeline.claude_code"), mock.patch("reframe.design.pipeline.run", side_effect=design_round), \
                mock.patch("reframe.core.commands.designing._summary"):
            self.assertEqual(self.call(commands.design_work, folder), 0)
        self.assertEqual(len(during), 2)
        self.assertEqual(self.slept(), 2 * limits.WAIT_MINUTES * 60)
        self.assertEqual(during[1]["outcome"], Outcome.WAITING_HUMAN.value)  # recorded during the wait
        self.assertEqual(during[1]["status"], "running")  # waiting, not failed: the worker tries again by itself
        self.assertIn("tries again by itself", during[1]["message"])
        self.assertNotIn("design_stopped", [e["event"] for e in folder.events()])

    def test_after_the_wait_the_stop_is_recorded_as_before(self):
        folder = self.aws_run()
        with mock.patch("reframe.claude.pipeline.work", side_effect=LIMIT):
            self.assertNotEqual(self.worker(folder, "claude"), 0)
        claude = find_run(folder.root.name).state["claude"]
        self.assertEqual(claude["status"], Outcome.WAITING_HUMAN.value)
        self.assertIn("for 6 hours", claude["message"])
        self.assertEqual(self.slept(), 12 * limits.WAIT_MINUTES * 60)


if __name__ == "__main__":
    unittest.main()
