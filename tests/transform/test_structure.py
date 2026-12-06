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


    def test_a_choice_offered_in_a_sentence_is_a_listed_option(self):
        text = "The workflow is ready. Should I check which specific input is needed, or resume execution of the next phase?"
        self.assertEqual(fallback.prose_choices(text), ["check which specific input is needed", "resume execution of the next phase"])
        answer = fallback.check(reply("option", option="resume execution of the next phase", effect="keeps everything"),
                                Question("m", "chat", text), fallback.FIXED)[0]
        self.assertEqual(answer.text, "resume execution of the next phase")
        self.assertEqual(fallback.prose_choices("Do you want to proceed?"), [])

    def test_a_risk_word_right_after_a_negation_is_no_risk(self):
        self.assertFalse(fallback.risky("Some files are unsupported, but this won't stop the workflow from proceeding."))
        self.assertFalse(fallback.risky("Nothing will not be excluded."[8:]))  # "will not be excluded"
        self.assertTrue(fallback.risky("Not all programs: 14 will be skipped."))
        self.assertTrue(fallback.risky("I will stop the job."))

    def test_a_menu_label_ends_at_its_dash(self):
        menu = "Pick one:\n\n1. **Assess and reimagine** \u2014 Identify boundaries\n\n2. **Reimagine** \u2014 Scoped application\n\nHow would you like to proceed?"
        self.assertEqual(answers.menu_options(menu), (("1", "Assess and reimagine"), ("2", "Reimagine")))
        self.assertEqual(answers.autonomous(answers.chat_question({"messageId": "m", "text": menu})).text[:24], "1. Assess and reimagine.")

    def test_a_status_question_answers_only_a_question(self):
        offer = Question("m", "chat", "While it proceeds you can track progress. Tell me if you need a status check.")
        answer, why, _ = fallback.check(reply("status"), offer, fallback.FIXED)
        self.assertIsNone(answer)
        self.assertIsInstance(why, fallback.Noted)
        asked = Question("m", "chat", "You've submitted this same request again. What would you like to do?")
        self.assertEqual(fallback.check(reply("status"), asked, fallback.FIXED)[0].text, fallback.FIXED["status"])

    def test_bold_labels_in_a_choice_sentence_are_options(self):
        text = "Should I **resume execution** of the next phase, or **check what specific input** is needed first?"
        answer = fallback.check(reply("option", option="resume execution", effect="keeps everything"), Question("m", "chat", text), fallback.FIXED)[0]
        self.assertEqual(answer.text, "resume execution")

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
        self.step(d, waiting, system("m1", "The extraction is running. Shall I keep it running while it finishes?", "2026-12-05T04:11:13"))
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


class RewordedTest(unittest.TestCase):
    """Gaps the reworded check of 5 December 2026 found (tests/transform/reword.py)."""

    def test_the_objective_is_answered_however_aws_asks_it(self):
        numbered = "What would you like to do?\n\n1. Assess only\n2. Assess and reimagine: generate requirements\n3. Custom plan"
        self.assertTrue(answers.objective_reply(numbered).startswith("2. Assess and reimagine."))
        self.assertTrue(answers.objective_reply("Pick a goal: assess and reimagine, or a custom plan.").startswith("Assess and reimagine."))
        self.assertIsNone(answers.objective_reply("What would you like to do?"))
        q = Question("m", "chat", numbered)
        answer = fallback.check(reply("objective"), q, {**fallback.FIXED, "objective": answers.objective_reply(numbered)}, module.ALLOWED["setup"])[0]
        self.assertTrue(answer.text.endswith(answers.SETUP_END))
        self.assertIsNone(fallback.check(reply("objective"), q, {"objective": "x"}, module.ALLOWED["selection"])[0])

    def test_a_yes_is_judged_without_the_no_it_is_offered_beside(self):
        for text in ("Answer **yes** to continue or **no** to cancel.", 'Reply "yes" to proceed, or "no" to stop the workflow.',
                     "Shall I go on? Reply yes to continue; reply no if you want to cancel."):
            self.assertIsNotNone(fallback.check(reply("proceed"), Question("m", "chat", text), fallback.FIXED)[0], text)
        dropped = "I will leave out the 14 programs that failed. Answer yes to continue or no to cancel."
        self.assertIsNone(fallback.check(reply("proceed"), Question("m", "chat", dropped), fallback.FIXED)[0])

    def test_a_reply_claude_says_narrows_is_not_sent_whatever_the_words(self):
        q = Question("m", "chat", "Do you want to proceed?")
        self.assertIsNone(fallback.check(reply("proceed", effect="narrows or drops"), q, fallback.FIXED)[0])


class RewordedDriverTest(DriverStructureTest):
    def test_a_recorded_shape_that_cannot_answer_goes_to_claude(self):
        d, waiting = self.awaiting()
        seen = []
        d.fallback = lambda q, messages, plan, texts, phase=None: seen.append(q.kind) or fallback.check(reply("status"), q, texts)
        readiness = "Ready.\n\n1. Switch selection\n2. Keep waiting\n\nPlease reply with your choice."  # no choice that proceeds
        self.step(d, waiting, system("m1", readiness, "2026-12-05T16:02:42"))
        self.assertEqual(seen, ["choice"])
        self.assertEqual(self.api.sent[-1]["text"], fallback.FIXED["status"])

    def test_the_first_message_naming_the_plan_gets_the_setup_whatever_its_closing(self):
        d = self.driver()
        d._ensure_job()
        menu = ("Let's begin. Pick a goal:\n\n1. **Assess and reimagine** \u2014 find business functions, generate requirements\n"
                "2. **Custom job plan** \u2014 build your own\n\nWhat would you like to do next?")
        self.step(d, snapshot("EXECUTING", [("Kickoff", "IN_PROGRESS")]), system("m1", menu, "2026-12-05T15:33:45"))
        self.assertTrue(self.api.sent[-1]["text"].startswith("1. Assess and reimagine."))
        self.assertTrue(self.api.sent[-1]["text"].endswith(answers.SETUP_END))
        self.step(d, snapshot("EXECUTING", [("Kickoff", "IN_PROGRESS")]), system("m2", "Your assess and reimagine plan is executing.", "2026-12-05T15:35:01"))
        self.assertEqual(len(self.api.sent), 1)  # given once


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for case in (PhaseTest, EffectTest, SelectionWordingTest, RewordedTest, DriverStructureTest, RewordedDriverTest):
        suite.addTests(case(name) for name in vars(case) if name.startswith("test_"))
    return suite
