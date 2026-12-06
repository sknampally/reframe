"""P2-17 (#545) and P2-18 (#547): Claude's sign-in is checked before a run creates anything, and a login that runs out before the Claude
assessment can finish does not pass. Found on 30 November 2026: a CardDemo run started with --source got as far as the
plugin's preflight, hours of AWS Transform under way, before "this login reached its time limit and cannot be renewed"."""
import contextlib
import io
import os
import tempfile
import types
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

from reframe.claude import preflight
from reframe.core import commands, setup, ui
from reframe.core.errors import Outcome

NOW = datetime(2026, 11, 30, 20, 0, tzinfo=timezone.utc)
SIGNED = {"loggedIn": True, "authMethod": "claude.ai", "apiProvider": "firstParty", "subscriptionType": "max"}


def status(hours_left=None, **extra):
    return {**SIGNED, **({"loginExpiresAt": (NOW + timedelta(hours=hours_left)).isoformat()} if hours_left is not None else {}), **extra}


class ExpiryTest(unittest.TestCase):
    def test_the_expiry_is_read_in_any_of_its_forms(self):
        when = NOW + timedelta(hours=5)
        for value in (when.isoformat(), when.isoformat().replace("+00:00", "Z"), when.timestamp(), when.timestamp() * 1000,
                      str(int(when.timestamp() * 1000))):
            self.assertEqual(preflight.login_expires({"loginExpiresAt": value}), when.replace(microsecond=0), value)
        for value in (None, "", "soon", [], -1e30):
            self.assertIsNone(preflight.login_expires({"loginExpiresAt": value}), value)

    def test_a_login_must_last_the_assessment(self):
        cases = {"not signed in": ({"loggedIn": False, "authMethod": "none"}, False, "sign in with: claude auth login"),
                 "another provider": ({**SIGNED, "apiProvider": "bedrock"}, False, "sign in with"),
                 "no expiry given": (status(), True, ""),
                 "long enough": (status(hours_left=10), True, ""),
                 "runs out first": (status(hours_left=1), False, "sign in again with: claude auth login")}
        for name, (given, ok, fix) in cases.items():
            found = preflight.signin(given, now=NOW)
            self.assertEqual(found[0], ok, name)
            self.assertIn(fix, found[2], name)
        self.assertIn("runs out at 2026-11-30 21:00 UTC", preflight.signin(status(hours_left=1), now=NOW)[1])
        self.assertIn("until 2026-12-01 06:00 UTC", preflight.signin(status(hours_left=10), now=NOW)[1])

    def test_the_workers_preflight_refuses_a_login_that_runs_out(self):
        with mock.patch.object(preflight, "claude_version", return_value="2.9.0"), mock.patch.object(preflight, "python_version", return_value=(3, 12)), \
                mock.patch("reframe.claude.plugin.fetched", return_value=True), \
                mock.patch.object(preflight, "auth_status", return_value=status(hours_left=0.5, loginExpiresAt=(datetime.now(timezone.utc) + timedelta(minutes=30)).isoformat())):
            report = preflight.check("subscription", which=lambda name: "/usr/local/bin/claude", parent={})
        check = next(c for c in report.checks if "sign-in" in c.name)
        self.assertFalse(check.ok)
        self.assertIn("then run reframe resume", check.fix)


class UpFrontTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        env = mock.patch.dict(os.environ, {"REFRAME_HOME": self.tmp.name})
        env.start()
        self.addCleanup(env.stop)
        which = mock.patch("shutil.which", return_value="/usr/local/bin/claude")
        which.start()
        self.addCleanup(which.stop)

    def test_a_login_that_runs_out_stops_the_run_before_anything_is_created(self):
        expiring = status(loginExpiresAt=(datetime.now(timezone.utc) + timedelta(minutes=40)).isoformat())
        args = types.SimpleNamespace(source=self.tmp.name, tools="both", auth=None, brief=False, stack=None, profile="test", ref=None, mode="autonomous",
                                     region=None, project=None, graph=None, terraform=None, foreground=False, max_agents=None, legacy=None)
        with mock.patch.object(preflight, "auth_status", return_value=expiring), mock.patch.object(ui, "interactive", return_value=False), \
                mock.patch.object(commands, "start") as start, contextlib.redirect_stderr(io.StringIO()) as err, contextlib.redirect_stdout(io.StringIO()):
            code = commands.run(args)
        self.assertNotEqual(code, 0)
        start.assert_not_called()  # no run folder, no AWS resources, no worker
        self.assertIn("claude auth login", err.getvalue())
        self.assertIn("Nothing was started", err.getvalue())

    def test_in_a_terminal_it_offers_to_sign_in_and_checks_again(self):
        answers = iter([{"loggedIn": False, "authMethod": "none"}, status()])
        with mock.patch.object(preflight, "auth_status", side_effect=lambda env: next(answers)), mock.patch.object(ui, "interactive", return_value=True), \
                mock.patch.object(ui, "yes", return_value=True) as asked, mock.patch.object(setup, "run_in_terminal", return_value=True) as login, \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertIsNone(commands.claude_signin("subscription"))
        asked.assert_called_once()
        login.assert_called_once_with("claude auth login")

    def test_a_sign_in_still_missing_after_the_offer_stops_it(self):
        with mock.patch.object(preflight, "auth_status", return_value={"loggedIn": False, "authMethod": "none"}), \
                mock.patch.object(ui, "interactive", return_value=True), mock.patch.object(ui, "yes", return_value=True), \
                mock.patch.object(setup, "run_in_terminal", return_value=False), contextlib.redirect_stdout(io.StringIO()):
            stop = commands.claude_signin("subscription")
        self.assertEqual(stop.outcome, Outcome.REFUSED)

    def test_an_api_key_that_is_not_set_stops_it_and_bedrock_is_the_workers(self):
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": ""}):
            self.assertIn("ANTHROPIC_API_KEY", str(commands.claude_signin("api-key")))
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": "sk-ant-test"}):
            self.assertIsNone(commands.claude_signin("api-key"))
        self.assertIsNone(commands.claude_signin("bedrock"))

    def test_resume_checks_before_it_starts_anything(self):
        folder = types.SimpleNamespace(state={"claude": {"auth": "subscription", "status": "FAILED"}}, worker_pid=lambda task="run": None,
                                       root=types.SimpleNamespace(name="e22168"))
        expiring = status(loginExpiresAt=(datetime.now(timezone.utc) + timedelta(minutes=20)).isoformat())
        with mock.patch.object(commands, "find_run", return_value=folder), mock.patch.object(commands, "_claude_wanted", return_value=True), \
                mock.patch.object(preflight, "auth_status", return_value=expiring), mock.patch.object(ui, "interactive", return_value=False), \
                mock.patch.object(commands, "_start_worker") as worker, contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertNotEqual(commands.resume(types.SimpleNamespace(run=None, foreground=False)), 0)
        worker.assert_not_called()
        self.assertIn("then run reframe resume again", err.getvalue())

    def test_claude_code_not_installed_is_left_to_the_workers_preflight(self):
        with mock.patch("shutil.which", return_value=None), mock.patch.object(preflight, "auth_status") as asked:
            self.assertIsNone(commands.claude_signin("subscription"))
        asked.assert_not_called()


class AwsSignInTest(unittest.TestCase):
    """P2-18 (#547): reframe run --source and reframe resume offer the AWS sign-in, as the guided run does."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        env = mock.patch.dict(os.environ, {"REFRAME_HOME": self.tmp.name})
        env.start()
        self.addCleanup(env.stop)

    @staticmethod
    def state(account=None, expired=False, sso=True, problem=None):
        return setup.SignIn("test", "us-east-1", account=account, expired=expired, problem=problem, sso=sso)

    def test_a_profile_not_signed_in_stops_the_run_before_anything_is_created(self):
        args = types.SimpleNamespace(source=self.tmp.name, tools="aws", auth=None, brief=False, stack=None, profile="test", ref=None, mode="autonomous",
                                     region=None, project=None, graph=None, terraform=None, foreground=False, max_agents=None, legacy=None)
        with mock.patch.object(setup, "signed_in", return_value=self.state(expired=True)), mock.patch.object(ui, "interactive", return_value=False), \
                mock.patch.object(commands, "start") as start, contextlib.redirect_stderr(io.StringIO()) as err, contextlib.redirect_stdout(io.StringIO()):
            code = commands.run(args)
        self.assertNotEqual(code, 0)
        start.assert_not_called()
        said = " ".join(err.getvalue().split())  # as the terminal wraps it
        self.assertIn("aws sso login --profile test", said)
        self.assertIn("Nothing was started", said)

    def test_in_a_terminal_it_offers_to_sign_in_and_checks_again(self):
        answers = iter([self.state(expired=True), self.state(account="123456789012")])
        with mock.patch.object(setup, "signed_in", side_effect=lambda profile, region: next(answers)), mock.patch.object(ui, "interactive", return_value=True), \
                mock.patch.object(ui, "yes", return_value=True), mock.patch.object(setup, "run_in_terminal", return_value=True) as login, \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertIsNone(commands.aws_signin("test", "us-east-1"))
        login.assert_called_once_with("aws sso login --profile test")

    def test_a_profile_that_cannot_be_used_is_named(self):
        with mock.patch.object(setup, "signed_in", return_value=self.state(sso=False, problem="The config profile (test) could not be found")):
            stop = commands.aws_signin("test", "us-east-1")
        self.assertEqual(stop.outcome, Outcome.REFUSED)
        self.assertIn("aws configure list --profile test", str(stop))

    def test_resume_offers_it_before_it_restarts_aws_transforms_side(self):
        folder = types.SimpleNamespace(state={"status": "WAITING_SIGNIN", "profile": "test", "region": "us-east-1"}, worker_pid=lambda task="run": None,
                                       root=types.SimpleNamespace(name="e22168"))
        with mock.patch.object(commands, "find_run", return_value=folder), mock.patch.object(commands, "_claude_wanted", return_value=False), \
                mock.patch.object(setup, "signed_in", return_value=self.state(expired=True)), mock.patch.object(ui, "interactive", return_value=False), \
                mock.patch.object(commands, "_start_worker") as worker, contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertNotEqual(commands.resume(types.SimpleNamespace(run=None, foreground=False)), 0)
        worker.assert_not_called()
        self.assertIn("then run reframe resume again", err.getvalue())


if __name__ == "__main__":
    unittest.main()
