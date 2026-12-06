"""Opening what a run made, with no new round (the release review of 6 December 2026): `reframe design --view` opens the
latest design page, and `reframe publish --open` writes the cleaned copy to a folder (~/reframe-reports/<project> unless
--to names one) and opens its index, where the bar on every page links the reviews, the design and the prototype."""

import os
import unittest
from pathlib import Path
from unittest import mock

from reframe.core import commands
from reframe.core.runfolder import find_run
from tests.core.test_commands import CommandsTest, ns


class DesignViewTest(CommandsTest):
    def args(self, folder, **k):
        return ns(run=folder.root.name, check=None, package=None, plan=False, context=None, stack=None, open=False, view=True,
                  foreground=False, auth="subscription", form="all", **k)

    def test_it_opens_the_latest_design_page_and_starts_nothing(self):
        folder = self.claude_run(design={"status": "done", "round": 1})
        page = folder.path("outputs/design/index.html")
        page.parent.mkdir(parents=True)
        page.write_text("<html><body>The design</body></html>")
        with mock.patch("reframe.report.store.open_in_browser") as opened, mock.patch("reframe.core.commands._start_worker") as started, \
                mock.patch("reframe.claude.preflight.check") as checked:
            self.assertEqual(self.call(commands.design, self.args(folder)), 0)
        opened.assert_called_once_with(page)
        started.assert_not_called()
        checked.assert_not_called()  # no Claude step, so no Claude sign-in check
        self.assertEqual(find_run(folder.root.name).state["design"], {"status": "done", "round": 1})

    def test_a_run_with_no_design_is_told_how_to_make_one(self):
        folder = self.claude_run()
        with mock.patch("reframe.report.store.open_in_browser") as opened, mock.patch("reframe.core.commands._fail", side_effect=lambda s: s) as failed:
            self.call(commands.design, self.args(folder))
        opened.assert_not_called()
        self.assertIn("reframe design makes one", failed.call_args.args[0].message)


class PublishOpenTest(CommandsTest):
    def args(self, folder, **k):
        return ns(run=folder.root.name, to=None, open=True, with_source=False, repo=None, profile=None, region=None, **k)

    def test_with_no_folder_it_writes_to_reframe_reports_and_opens_the_index(self):
        folder = self.claude_run()
        home = Path(self.tmp.name) / "home"
        with mock.patch.dict(os.environ, {"HOME": str(home)}), \
                mock.patch("reframe.report.publish.publish", return_value={"files": ["index.html"], "project": "demo", "run": "x"}) as made, \
                mock.patch("reframe.report.store.open_in_browser") as opened:
            self.assertEqual(self.call(commands.publish, self.args(folder)), 0)
        self.assertEqual(made.call_args.args[1], (home / "reframe-reports" / "demo").resolve())
        opened.assert_called_once_with((home / "reframe-reports" / "demo").resolve() / "index.html")

    def test_open_is_for_a_folder_not_the_bucket(self):
        folder = self.claude_run()
        with mock.patch("reframe.report.publish.publish") as made, mock.patch("reframe.core.commands._fail", side_effect=lambda s: s) as failed:
            self.call(commands.publish, ns(**{**vars(self.args(folder)), "to": "aws"}))
        made.assert_not_called()
        self.assertIn("reframe reports open", failed.call_args.args[0].message)


class S3ClaudeOnlyTest(CommandsTest):
    """A Claude-only run reads an S3 source with the AWS sign-in, whatever signs Claude in (release review)."""

    def args(self, **k):
        values = dict(source="s3://client-code/carddemo.zip", tools="claude", auth="subscription", profile="team-dev", region=None, ref=None,
                      mode="autonomous", project=None, foreground=False, max_agents=None, legacy=None, graph=None, reuse=None, aws_plan="assess-and-reimagine",
                      brief=False, stack=None, terraform=None)
        values.update(k)
        return ns(**values)

    def test_the_profile_is_passed_with_subscription_sign_in(self):
        with mock.patch("reframe.core.commands.claude_signin", return_value=None), mock.patch("reframe.core.commands.aws_signin", return_value=None) as aws, \
                mock.patch("reframe.core.commands.start_claude_only", return_value=0) as start:
            self.assertEqual(self.call(commands.run, self.args()), 0)
        self.assertEqual((start.call_args.kwargs["profile"], start.call_args.kwargs["region"]), ("team-dev", "us-east-1"))
        aws.assert_called_once_with("team-dev", "us-east-1")

    def test_the_saved_profile_is_used_when_none_is_given(self):
        with mock.patch("reframe.core.setup.load_config", return_value={"profile": "saved", "region": "eu-west-1"}), \
                mock.patch("reframe.core.commands.claude_signin", return_value=None), mock.patch("reframe.core.commands.aws_signin", return_value=None), \
                mock.patch("reframe.core.commands.start_claude_only", return_value=0) as start:
            self.call(commands.run, self.args(profile=None))
        self.assertEqual((start.call_args.kwargs["profile"], start.call_args.kwargs["region"]), ("saved", "eu-west-1"))

    def test_a_local_source_still_passes_no_profile(self):
        with mock.patch("reframe.core.commands.claude_signin", return_value=None), mock.patch("reframe.core.commands.start_claude_only", return_value=0) as start:
            self.call(commands.run, self.args(source=self.tmp.name))
        self.assertIsNone(start.call_args.kwargs["profile"])


if __name__ == "__main__":
    unittest.main()
