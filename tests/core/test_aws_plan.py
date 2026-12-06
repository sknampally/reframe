"""P1-30 (#554): a run chooses AWS Transform's plan with --aws-plan. Until a spike records what AWS offers for an assessment
alone, assess-and-reimagine is the default and the only plan Reframe chooses; assess is refused, with why, before anything
starts."""
import contextlib
import io
import types
import unittest
from unittest import mock

from reframe.core import cli, commands
from reframe.transform import answers


class AwsPlanTest(unittest.TestCase):
    def test_the_option_and_its_default(self):
        self.assertEqual(cli.parser().parse_args(["run"]).aws_plan, "assess-and-reimagine")
        self.assertEqual(cli.parser().parse_args(["run", "--aws-plan", "assess"]).aws_plan, "assess")
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            cli.parser().parse_args(["run", "--aws-plan", "reimagine-only"])
        self.assertEqual(answers.PLAN, "Assess and reimagine")  # what Reframe answers AWS's plan menu with, as before

    def test_assess_alone_is_refused_before_anything_starts(self):
        args = types.SimpleNamespace(source="/src/app", aws_plan="assess", tools="both", brief=False, stack=None)
        with mock.patch.object(commands, "start") as start, mock.patch.object(commands, "claude_signin") as signin, \
                contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertNotEqual(commands.run(args), 0)
        start.assert_not_called()
        signin.assert_not_called()
        said = " ".join(err.getvalue().split())
        for words in ("not available yet", "Assess and reimagine", "custom job plan", "#554", "Nothing was started"):
            self.assertIn(words, said)


if __name__ == "__main__":
    unittest.main()
