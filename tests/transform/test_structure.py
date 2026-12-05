"""P1-35 steps 2 to 6: AWS Transform's chat answered by the job's structure rather than by its wordings (the owner's
decision of 5 December 2026). Step 1, the replay of recorded conversations, is tests/transform/test_replay.py."""
import unittest

from reframe.transform import answers, driver as module, fallback
from reframe.transform.answers import Question
from tests.transform.test_driver import CATALOG, DriverTest, snapshot, system

BUILD = ("Requirements generation is complete. Do you want to continue to Build, which transforms your code using the generated "
         "requirements?")
MENU = "What would you like to do?\n\n- **Proceed** — keep everything\n- **Check status** — see progress"


def reply(intent, **more):
    return {"intent": intent, "reason": "r", "sure": True, **more}


class PhaseTest(unittest.TestCase):
    """Step 3: the phase comes from the job's plan, and each phase allows only some replies."""

    def test_the_phase_is_read_from_the_plan(self):
        steps = lambda *pairs: [{"name": n, "status": s} for n, s in pairs]  # noqa: E731
        self.assertEqual(module.job_phase(steps(("Kickoff", "IN_PROGRESS")), False), "setup")
        self.assertEqual(module.job_phase(steps(("Discover business functions", "PENDING_HUMAN_INPUT")), False), "selection")
        self.assertEqual(module.job_phase(steps(("Analyze code", "SUCCEEDED")), True), "selection")  # the catalog was seen
        self.assertEqual(module.job_phase(steps(("Discover business functions", "SUCCEEDED"), ("Reimagine", "IN_PROGRESS")), True),
                         "requirements")

    def test_a_reply_the_phase_does_not_allow_is_never_sent(self):
        q = Question("m", "chat", "Shall I continue?")
        answer, why, _ = fallback.check(reply("proceed"), q, fallback.FIXED, module.ALLOWED["requirements"])
        self.assertIsNone(answer)
        self.assertIn("this phase of the job never sends", why)
        self.assertIsNotNone(fallback.check(reply("proceed"), q, fallback.FIXED, module.ALLOWED["selection"])[0])

    def test_the_prompt_names_the_phase_and_its_replies(self):
        seen = {}
        claude = type("C", (), {"run": lambda self, name, prompt, **k: seen.setdefault("prompt", prompt) and type("S", (), {"ok": False})(),
                                "structured": lambda self, step: None})()
        fallback.ask(claude, None, Question("m", "chat", "?"), [], {}, ("requirements", module.ALLOWED["requirements"]))
        self.assertIn('In this phase of the job (requirements), choose only from: "status", "notice"', seen["prompt"])


class EffectTest(unittest.TestCase):
    """Step 4: an option is sent only when Claude says it keeps everything, as well as by its words."""

    def test_an_option_needs_claudes_word_that_it_keeps_everything(self):
        q = Question("m", "chat", MENU)
        self.assertEqual(fallback.check(reply("option", option="Proceed", effect="keeps everything"), q, fallback.FIXED)[0].text, "Proceed")
        for effect in ("narrows or drops", "cancels or restarts", "unclear"):
            answer, why, _ = fallback.check(reply("option", option="Proceed", effect=effect), q, fallback.FIXED)
            self.assertIsNone(answer, effect)
            self.assertIn(effect, why)
        self.assertIn("effect", fallback.SCHEMA["required"])


class SelectionWordingTest(unittest.TestCase):
    """Step 2: the selection says what "unassigned programs" means, so AWS has nothing to clarify."""

    def test_the_selection_names_both_readings_only_when_both_exist(self):
        self.assertEqual(answers.everything_reply(CATALOG), 'Reimagine business domain "Payments", business domain "Accounts", and the '
                                                            "unassigned programs (the programs not in any business function)")
        grouped = CATALOG + '\n\n2 business functions were placed in the "No domain" group.'
        self.assertIn('the business functions in the "No domain" group, and the unassigned programs', answers.everything_reply(grouped))


class DriverStructureTest(DriverTest):
    def awaiting(self, steps=(("Discover business functions", "PENDING_HUMAN_INPUT"),)):
        d = self.driver()
        d._ensure_job()
        return d, snapshot("AWAITING_HUMAN_INPUT", list(steps))

    def test_continue_to_build_is_never_answered_yes_once_requirements_run(self):
        d, waiting = self.awaiting((("Reimagine", "IN_PROGRESS"), ("Generate requirements", "IN_PROGRESS")))
        self.step(d, waiting, system("m1", BUILD, "2026-12-05T16:23:51"))
        self.assertEqual(self.api.sent, [])
        self.assertEqual(self.folder.load("question.json")["id"], "m1")
        # a wording Reframe does recognise as a yes/no question is held too, in this phase
        self.step(d, waiting, system("m2", "The requirements are ready.\n\nDo you want to proceed?", "2026-12-05T16:24:51"))
        self.assertEqual(self.api.sent, [])
        self.assertIn("requirements phase, where the run never answers 'proceed' by itself", self.folder.load("question.json")["text"])

    def test_a_message_claude_could_not_read_is_asked_again_after_the_limit(self):
        d, waiting = self.awaiting()
        calls = []

        def limited(q, messages, plan, texts, phase=None):
            calls.append(q.id)
            if len(calls) == 1:
                return None, fallback.NotRead("the fallback step did not finish (Claude's sign-in or usage limit, or a failure)"), ""
            return fallback.check(reply("status"), q, texts, phase[1] if phase else None)
        d.fallback = limited
        self.step(d, waiting, system("m1", "The results will be ready when the extraction completes.", "2026-12-05T04:11:13"))
        self.assertIn("Reframe asks Claude again at", self.folder.load("question.json")["text"])  # the person may answer meanwhile
        self.step(d, waiting)
        self.assertEqual(calls, ["m1"])  # not before the retry time
        self.clock[0] += module.FALLBACK_RETRY_SECONDS
        self.step(d, waiting)
        self.assertEqual(calls, ["m1", "m1"])
        self.assertEqual(self.api.sent[-1]["text"], fallback.FIXED["status"])
        self.assertIsNone(self.folder.load("question.json"))

    def test_a_quiet_wait_asks_aws_once_then_the_person(self):
        d, waiting = self.awaiting()
        d.fallback = lambda q, messages, plan, texts, phase=None: fallback.check(reply("notice"), q, texts)
        self.step(d, waiting, system("m1", "Plan execution resumed. You'll receive updates as each phase completes.", "2026-12-05T04:04:47"))
        for _ in range(module.STALL_POLLS - 2):  # the poll that noted the notice was the first quiet one
            self.step(d, waiting)
        self.assertEqual(self.api.sent, [])
        self.step(d, waiting)
        self.assertEqual([m["text"] for m in self.api.sent], [fallback.FIXED["status"]])
        self.assertIn("stall_nudge", self.folder.path("events.jsonl").read_text())

    def test_no_nudge_while_a_question_waits_for_the_person(self):
        d, waiting = self.awaiting()
        d.fallback = lambda q, messages, plan, texts, phase=None: fallback.check(reply("wait"), q, texts)
        self.step(d, waiting, system("m1", "Should I include the 3 copybooks?", "2026-12-05T04:04:47"))
        for _ in range(2 * module.STALL_POLLS):
            self.step(d, waiting)
        self.assertEqual(self.api.sent, [])


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for case in (PhaseTest, EffectTest, SelectionWordingTest, DriverStructureTest):
        suite.addTests(case(name) for name in vars(case) if name.startswith("test_"))
    return suite
