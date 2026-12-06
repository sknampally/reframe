"""P2-16: the plugin's brief after the rules, asked for with --brief (docs/pipeline-2.md, stage C4b).

Offline, against a recorded brief made up for these tests (fixtures/MODERNIZATION_BRIEF.md): no real run wrote it.
"""
import contextlib
import io
import os
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from reframe.claude import pipeline as claude_pipeline
from reframe.claude import retrieve, steps, workspace
from reframe.claude.runner import StepResult
from reframe.core import cli, commands, pipeline
from reframe.core.errors import Outcome, Stop
from reframe.report import build
from tests.claude.test_pipeline_flow import ClaudeDriverTest
from tests.claude.test_workspace_steps import Base, FakeClaude

RECORDED = (Path(__file__).parent / "fixtures" / "MODERNIZATION_BRIEF.md").read_text()
STACK = "React with TypeScript; Java 21 with Spring Boot; PostgreSQL"
BUILD_STEPS = ("transform", "reimagine", "uplift", "harden", "verify")


def load_tests(loader, tests, pattern):  # only this module's own tests, not those of the classes it builds on
    cases = (BriefDriverTest, BriefStepTest, BriefReviewTest, BriefCommandTest)
    return unittest.TestSuite(case(name) for case in cases for name in vars(case) if name.startswith("test_"))


class BriefDriverTest(ClaudeDriverTest):
    """The brief in pipeline 2's order: after rule extraction, only when asked for, never a build step."""

    def setUp(self):
        super().setUp()
        self.prompts: dict[str, str] = {}

    def fakes(self):
        stack = super().fakes()
        record = self.prompts

        def run_step(folder_, claude, analysis, name, prompt, **kw):
            self.steps_run.append(name)
            record[name] = prompt
        stack.enter_context(mock.patch("reframe.claude.steps.run_step", side_effect=run_step))
        return stack

    def decisions(self):
        return [d for d in self.folder.load("decisions.json", []) if d["question"] == "claude-brief-stack"]

    def test_off_by_default(self):
        self.assertEqual(self.work(), Outcome.DONE)
        self.assertNotIn("brief", self.steps_run)
        self.assertNotIn("brief", self.stages)
        self.assertEqual(self.decisions(), [])

    def test_asked_for_it_runs_after_the_rules_and_never_builds(self):
        claude_pipeline.request(self.ctx, brief=True)
        self.assertEqual(self.work(), Outcome.DONE)
        self.assertEqual(self.steps_run, ["preflight", "assess", "map", "extract-rules", "brief"])
        self.assertEqual(self.stages[self.stages.index("extract rules") + 1], "brief")
        self.assertLess(self.stages.index("brief"), self.stages.index("retrieve"))
        self.assertTrue(set(self.steps_run) <= set(steps.EXPECTED))
        for step in BUILD_STEPS:
            self.assertNotIn(f"{steps.PREFIX}{step}", self.prompts["brief"])
        self.assertTrue(self.folder.state["claude"]["source_unchanged"])  # the snapshot is checked after the brief too

    def test_with_no_stack_the_plugin_recommends_one_and_that_is_a_decision(self):
        claude_pipeline.request(self.ctx, brief=True)
        self.work()
        self.assertEqual(self.prompts["brief"].splitlines()[0], "/code-modernization:modernize-brief genapp")
        self.assertIn("recommend one", self.prompts["brief"])
        [decision] = self.decisions()
        self.assertEqual((decision["answer"], decision["step"]), ("the plugin's recommendation", "claude brief"))
        self.assertIsNone(self.folder.state["claude"]["brief_stack"])
        self.assertFalse(self.folder.exists("design/stack.json"))  # the recommendation is never the run's target stack

    def test_the_persons_stack_is_the_runs_one_target_stack(self):
        claude_pipeline.request(self.ctx, brief=True, stack=STACK)
        recorded = self.folder.load("design/stack.json")  # where the design (pipeline 4) reads it
        self.assertEqual((recorded["stack"], recorded["back_end"], recorded["given_by"]), (STACK, "Java 21 with Spring Boot", "the engineer (--stack)"))
        self.work()
        self.assertEqual(self.prompts["brief"].splitlines()[0], f'/code-modernization:modernize-brief genapp "{STACK}"')
        [decision] = self.decisions()
        self.assertEqual(decision["answer"], STACK)
        self.assertEqual(self.folder.state["claude"]["brief_stack"], STACK)

    def test_the_decision_is_recorded_once_when_the_step_runs_again(self):
        claude_pipeline.request(self.ctx, brief=True)
        self.work()
        self.work()  # a resumed run: the fake leaves no receipt, so the step is due again
        self.assertEqual(len(self.decisions()), 1)

    def test_once_asked_for_it_stays_asked_for(self):
        claude_pipeline.request(self.ctx, brief=True)
        claude_pipeline.request(self.ctx, auth="api-key")
        self.assertTrue(self.folder.state["claude"]["brief"])
        self.assertTrue(claude_pipeline.brief_due(self.ctx))
        self.folder.save("claude-steps/brief.json", {"ok": True})
        self.assertFalse(claude_pipeline.brief_due(self.ctx))


class BriefStepTest(Base):
    def test_the_step_keeps_the_brief_the_plugin_wrote(self):
        workspace.create(self.folder)
        analysis = workspace.paths(self.folder)["analysis"]

        class Claude(FakeClaude):
            def run(self, name, prompt, timeout=0, resume=None, schema=None):
                self.calls.append({"name": name, "prompt": prompt, "resume": resume})
                (self.analysis / "MODERNIZATION_BRIEF.md").write_text(RECORDED)
                return StepResult(name, True, session_id="s", seconds=300, cost_usd=0.5)
        claude = Claude(analysis, [])
        record = steps.run_step(self.folder, claude, analysis, "brief", steps.brief_prompt("demo", None))
        self.assertTrue(record["ok"])
        self.assertEqual(self.folder.load("claude-steps/brief.json")["step"], "brief")
        self.assertEqual((analysis / "MODERNIZATION_BRIEF.md").read_text(), RECORDED)
        self.assertEqual(claude.calls[0]["name"], "brief-1")

    def test_no_brief_written_fails_the_step(self):
        workspace.create(self.folder)
        analysis = workspace.paths(self.folder)["analysis"]
        claude = FakeClaude(analysis, [(StepResult("brief-1", True), [])])
        with self.assertRaises(Stop) as stop:
            steps.run_step(self.folder, claude, analysis, "brief", steps.brief_prompt("demo", None))
        self.assertEqual(stop.exception.outcome, Outcome.FAILED)
        self.assertIn("MODERNIZATION_BRIEF.md was not written", stop.exception.message)

    def test_the_prompt_asks_for_nothing_and_builds_nothing(self):
        prompt = steps.brief_prompt("demo", 'Java "21"')
        self.assertEqual(prompt.splitlines()[0], "/code-modernization:modernize-brief demo \"Java '21'\"")
        self.assertIn("do not ask", prompt)
        self.assertIn("Build nothing", prompt)


class BriefReviewTest(Base):
    """The brief read into Claude's review, linked from it, and in a published copy, as the plugin wrote it."""

    def setUp(self):
        super().setUp()
        workspace.create(self.folder)
        self.analysis = workspace.paths(self.folder)["analysis"]
        (self.analysis / "MODERNIZATION_BRIEF.md").write_text(RECORDED)
        (self.analysis / "REPORT.html").write_text("<html><head><title>Report</title></head><body>Brief: done</body></html>")

    def test_retrieval_keeps_the_brief_as_written(self):
        model = retrieve.read(self.folder)
        self.assertEqual(model["brief"], RECORDED)
        self.assertEqual(model["links"]["MODERNIZATION_BRIEF.md"], "claude/analysis/demo/MODERNIZATION_BRIEF.md")
        (self.analysis / "MODERNIZATION_BRIEF.md").unlink()
        model = retrieve.read(self.folder)
        self.assertEqual(model["brief"], "")
        self.assertNotIn("MODERNIZATION_BRIEF.md", model["links"])

    def test_the_review_shows_the_brief_and_links_to_it(self):
        self.folder.merge("claude", brief=True, brief_stack=None)
        retrieve.save(self.folder)
        data = build.collect_claude(self.folder)
        [section] = [s for s in data["sections"] if s["title"] == "The plugin's brief"]
        self.assertIn("the plugin&#x27;s recommendation", section["html"])
        self.assertIn("never overrides it", section["html"])
        self.assertIn("Phase 1 — Credit limit", section["html"])
        self.assertIn("<pre><code>C4Container", section["html"])  # the Mermaid diagram as written, not run together
        self.assertIn(["The plugin's brief", "../../../claude/analysis/demo/MODERNIZATION_BRIEF.md", "MODERNIZATION_BRIEF.md"], data["links"]["pages"])

    def test_a_brief_for_another_stack_says_so(self):
        self.folder.merge("claude", brief=True, brief_stack="Java 17")
        self.folder.save("design/stack.json", {"stack": STACK})
        retrieve.save(self.folder)
        [section] = [s for s in build.collect_claude(self.folder)["sections"] if s["title"] == "The plugin's brief"]
        self.assertIn("for the target stack the person gave: Java 17.", section["html"])
        self.assertIn(f"The run&#x27;s target stack is now {STACK}", section["html"])

    def test_no_brief_no_section_and_no_link(self):
        (self.analysis / "MODERNIZATION_BRIEF.md").unlink()
        retrieve.save(self.folder)
        data = build.collect_claude(self.folder)
        self.assertFalse([s for s in data["sections"] if s["title"] == "The plugin's brief"])
        self.assertNotIn("MODERNIZATION_BRIEF.md", [p[2] for p in data["links"]["pages"]])

    def test_a_published_copy_has_the_brief_as_written(self):
        from reframe.report import publish
        self.folder.update(tools="claude")
        retrieve.save(self.folder)
        self.folder.save("outputs/claude/requirements.json", {})
        target = self.folder.root.parent / "copy"
        manifest = publish.publish(self.folder, target)
        self.assertIn("claude/plugin/MODERNIZATION_BRIEF.md", manifest["files"])
        self.assertEqual((target / "claude" / "plugin" / "MODERNIZATION_BRIEF.md").read_text(), RECORDED)
        review = (target / "claude" / "index.html").read_text()
        self.assertIn("plugin/MODERNIZATION_BRIEF.md", review)
        self.assertIn("The plugin's brief", review)  # shown in the review's data, as well as linked
        self.assertIn("C4Container", review)

    def test_markdown_fences_are_kept_as_written(self):
        html = build.render_markdown("Before\n\n```\na <b>\n  b\n```\nAfter")
        self.assertEqual(html, "<p>Before</p>\n<pre><code>a &lt;b&gt;\n  b</code></pre>\n<p>After</p>")


def claude_args(**values):
    base = {"run": None, "auth": None, "max_agents": None, "mode": None, "graph_load": None, "foreground": False, "brief": False, "stack": None}
    return types.SimpleNamespace(**{**base, **values})


class BriefCommandTest(unittest.TestCase):
    def setUp(self):
        signin = mock.patch.object(commands, "claude_signin", return_value=None)  # P2-17: as signed in, whatever this machine is
        signin.start()
        self.addCleanup(signin.stop)
        aws = mock.patch.object(commands, "aws_signin", return_value=None)  # P2-18: the same for the AWS profile
        aws.start()
        self.addCleanup(aws.stop)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        env = mock.patch.dict(os.environ, {"REFRAME_HOME": self.tmp.name})
        env.start()
        self.addCleanup(env.stop)
        source = Path(self.tmp.name) / "genapp"
        (source / "cbl").mkdir(parents=True)
        (source / "cbl" / "LGACUS01.cbl").write_text("       IDENTIFICATION DIVISION.\n")
        self.source = source

    def start(self, **values):
        base = {"source": str(self.source), "profile": None, "ref": None, "mode": "autonomous", "region": None, "project": None, "graph": None,
                "terraform": None, "foreground": False, "tools": "claude", "max_agents": None, "run": None}
        with mock.patch.object(commands, "_start_worker", return_value=4242), contextlib.redirect_stdout(io.StringIO()):
            return commands.run(types.SimpleNamespace(**{**base, **values}))

    def test_the_options_are_on_run_and_claude(self):
        parsed = cli.parser().parse_args(["run", "--brief", "--stack", STACK])
        self.assertEqual((parsed.brief, parsed.stack), (True, STACK))
        parsed = cli.parser().parse_args(["claude", "--brief"])
        self.assertEqual((parsed.brief, parsed.stack), (True, None))
        self.assertFalse(cli.parser().parse_args(["claude"]).brief)

    def test_reframe_run_records_the_brief_and_the_stack(self):
        self.assertEqual(self.start(brief=True, stack=STACK), 0)
        folder = commands.find_run(None)
        self.assertTrue(folder.state["claude"]["brief"])
        self.assertEqual(folder.load("design/stack.json")["stack"], STACK)

    def test_the_brief_needs_claude(self):
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            self.assertNotEqual(self.start(tools="aws", brief=True), 0)

    def test_a_run_without_claude_still_records_the_stack(self):  # P4-17 (#543): it was dropped without a word
        from reframe.core import pipeline as core_pipeline
        stopped = Stop(Outcome.REFUSED, "stopped here for the test")
        with mock.patch.object(core_pipeline, "prepare", side_effect=stopped), contextlib.redirect_stderr(io.StringIO()):
            self.assertNotEqual(self.start(tools="aws", stack=STACK, profile="test"), 0)
        folder = commands.find_run(None)
        self.assertEqual(folder.load("design/stack.json")["stack"], STACK)
        self.assertNotIn("claude", folder.state)

    def test_on_a_finished_assessment_it_runs_just_the_brief(self):
        self.assertEqual(self.start(), 0)
        folder = commands.find_run(None)
        folder.merge("claude", status=Outcome.DONE.value)
        with mock.patch.object(commands, "_start_worker", return_value=4343) as worker, contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(commands.claude(claude_args()), 0)
            worker.assert_not_called()
            self.assertIn("already done", out.getvalue())
            self.assertEqual(commands.claude(claude_args(brief=True)), 0)
        self.assertEqual(worker.call_args.args[1], "claude")
        self.assertIn("The plugin's brief runs in the background", out.getvalue())
        self.assertTrue(claude_pipeline.brief_due(pipeline.Context.load(folder)))


if __name__ == "__main__":
    unittest.main()
