"""P1-28 (#551): the CardDemo run of 30 November to 1 December 2026, in autonomous mode. AWS asked what "unassigned programs"
means, which no recorded shape covered, and a read of the job's messages stopped the run on "Not configured. Call configure
first." four minutes after the job's status was read without trouble."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from reframe.core.errors import NotSent, Outcome, Rejected, Stop, Uncertain
from reframe.transform import answers
from reframe.transform.api import TransformApi
from reframe.transform.client import ServerConfig

# AWS's message, as the run recorded it in question.json
ASKED = ('Before proceeding, I need to clarify one thing: **"Unassigned programs"** can mean either:\n\n'
         "1. **Programs not in any business function** – standalone programs outside the discovery structure\n"
         '2. **Business functions in the "No domain" / "Unclassified" group** – functions that have been discovered but are not '
         "assigned to a business domain\n\nWhich did you intend?")


class ClarificationTest(unittest.TestCase):
    def test_it_is_recognised_and_answered_both(self):
        question = answers.chat_question({"messageId": "m-1", "text": ASKED}, awaiting=True)
        self.assertEqual(question.kind, "unassigned")
        self.assertEqual(len(question.options), 3)
        answer = answers.autonomous(question)
        self.assertEqual(answer.text, answers.UNASSIGNED_BOTH)
        self.assertIn("No domain", answer.text)
        self.assertIn("not in any business function", answer.text)
        self.assertIn("owner's decision", answer.reason)

    def test_interactive_mode_offers_each_reading(self):
        question = answers.chat_question({"messageId": "m-1", "text": ASKED}, awaiting=True)
        self.assertEqual(answers.interactive(question, [2], None).text, "The programs not in any business function.")

    def test_other_messages_naming_unassigned_programs_are_not_it(self):
        menu = ("Here is the readiness summary:\n\n1. Proceed with reimagining all 15 business functions and 25 unassigned programs\n"
                "2. Drop unassigned programs\n\nPlease reply with your choice.")
        self.assertEqual(answers.chat_question({"messageId": "m-2", "text": menu}).kind, "choice")


def helper_reply(*replies):
    """A runner that answers each helper call in turn, as the pinned server's interpreter would print it."""
    calls = []

    def run(argv, env, timeout, stdin):
        calls.append(json.loads(stdin)["op"])
        return subprocess.CompletedProcess(argv, 0, stdout=json.dumps(replies[len(calls) - 1]) + "\n", stderr="")
    return run, calls


class NotConfiguredTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.config = ServerConfig("test", "us-east-1", Path(self.tmp.name))

    def api(self, *replies):
        runner, calls = helper_reply(*replies)
        api = TransformApi(self.config, runner=runner)
        api.sleep = lambda seconds: None
        return api, calls

    def test_a_read_is_tried_again_when_the_servers_start_fails(self):
        failed = {"ok": False, "error": "Not configured. Call configure first."}
        api, calls = self.api(failed, failed, {"ok": True, "value": [{"messageId": "m-1", "createdAt": "1"}]})
        self.assertEqual([m["messageId"] for m in api.messages("ws", "job")], ["m-1"])
        self.assertEqual(calls, ["messages"] * 3)

    def test_it_gives_up_after_a_minute_and_never_retries_a_send(self):
        failed = {"ok": False, "error": "Not configured. Call configure first."}
        api, calls = self.api(*[failed] * 4)
        with self.assertRaises(NotSent):
            api.messages("ws", "job")
        self.assertEqual(len(calls), 4)  # the first try and three more, as load_instructions
        api, calls = self.api(failed)
        with self.assertRaises(Uncertain):
            api.send("ws", "job", "yes")
        self.assertEqual(calls, ["send"])  # a change is never sent twice on this

    def test_another_failure_is_not_tried_again(self):
        api, calls = self.api({"ok": False, "error": "HTTP 400: ValidationException"})
        with self.assertRaises(Rejected):
            api.messages("ws", "job")
        self.assertEqual(calls, ["messages"])

    def test_the_stop_names_the_connection_not_the_sign_in(self):
        from reframe.transform.driver import Driver
        driver = Driver.__new__(Driver)
        with self.assertRaises(Stop) as raised:
            driver._read(lambda: (_ for _ in ()).throw(NotSent("messages: Not configured. Call configure first.")), "list messages")
        self.assertEqual(raised.exception.outcome, Outcome.WAITING_SIGNIN)
        self.assertIn("AWS Transform's connection could not be set up", str(raised.exception))
        self.assertIn("checks the AWS sign-in first", str(raised.exception))


if __name__ == "__main__":
    unittest.main()
