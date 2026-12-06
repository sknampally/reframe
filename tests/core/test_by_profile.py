"""L1-02: pipelines 1 and 2 by the stack profile (docs/any-legacy.md, sections 5.1 and 5.2). AWS Transform is offered only
for mainframe code and refused before anything is made otherwise; program names follow the profile."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from reframe.claude import requirements, retrieve
from reframe.core import cli, commands, guide, pipeline, setup
from reframe.core.errors import EXIT_CODES, Outcome, Stop
from reframe.core.runfolder import RunFolder
from reframe.source import profile
from tests import stacks
from tests.core.test_setup import MAC

JAVA_RULE = """# Business rules: shop

## Orders

### RULE-001: An order over 100 is discounted
**Category:** Calculation
**Priority:** P1
**Source:** `src/main/java/org/demo/shop/service/OrderService.java:13-15`
**Plain English:** Orders over 100 get ten percent off.
**Confidence:** High

### RULE-002: Same name, another folder
**Category:** Validation
**Priority:** P2
**Source:** `src/main/java/org/demo/admin/OrderService.java:4`
**Confidence:** High
"""


class Pipeline1Test(unittest.TestCase):
    def setUp(self):
        signin = mock.patch.object(commands, "claude_signin", return_value=None)  # P2-17: as signed in, whatever this machine is
        signin.start()
        self.addCleanup(signin.stop)
        aws = mock.patch.object(commands, "aws_signin", return_value=None)  # P2-18: the same for the AWS profile
        aws.start()
        self.addCleanup(aws.stop)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = RunFolder(Path(self.tmp.name) / "run")
        self.folder.update(source="/src/shop", project="shop", mode="autonomous", status="RUNNING", stage="snapshot")

    def profiled(self, name):
        root = stacks.write(Path(self.tmp.name) / name, stacks.FIXTURES[name])
        self.folder.save(profile.FILE, profile.profile_folder(root))

    def test_refused_after_the_snapshot_before_anything_is_made(self):
        self.profiled("java")
        with self.assertRaises(Stop) as stop:
            pipeline.refuse_unless_mainframe(self.folder)
        self.assertEqual(stop.exception.outcome.value, "REFUSED")
        self.assertIn("this codebase's stack profile is java", stop.exception.message)
        self.assertIn("Nothing was created in AWS", stop.exception.message)
        self.assertIn("reframe run --tools claude --source /src/shop", stop.exception.message)

    def test_the_stage_order(self):
        """Stage 1 ends with the check, and stage 2 makes the first AWS resource: nothing is made before the refusal."""
        import inspect
        work = inspect.getsource(pipeline.work)
        self.assertLess(work.index("snapshot.take"), work.index("refuse_unless_mainframe"))
        self.assertLess(work.index("refuse_unless_mainframe"), work.index('ctx.stage("infrastructure")'))

    def test_mainframe_and_runs_from_before_the_profile_go_on(self):
        pipeline.refuse_unless_mainframe(self.folder)  # no profile: a run from before release 1.1
        self.profiled("mainframe")
        pipeline.refuse_unless_mainframe(self.folder)

    def test_legacy_other_than_mainframe_with_aws_is_refused_at_once(self):
        for tools in ("both", "aws"):
            args = cli.parser().parse_args(["run", "--source", "/src/shop", "--tools", tools, "--legacy", "dotnet"])
            with mock.patch.object(commands, "start") as start, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(commands.run(args), EXIT_CODES[Outcome.REFUSED])
            start.assert_not_called()
        args = cli.parser().parse_args(["run", "--source", "/src/shop", "--tools", "both", "--legacy", "mainframe", "--profile", "p"])
        with mock.patch.object(commands, "start", return_value=0) as start:
            commands.run(args)
        self.assertEqual(start.call_args.kwargs["legacy"], "mainframe")

    def test_the_guided_run_does_not_offer_aws_transform(self):
        source = str(stacks.write(Path(self.tmp.name) / "web", stacks.PHP))
        picked = {"mode": "autonomous", "project": "web", "claude": {"auth": "subscription", "max_agents": 600}}
        with mock.patch("reframe.core.ui.interactive", return_value=True), mock.patch.object(setup, "machine", return_value=MAC), \
                mock.patch.object(guide, "which_tools", return_value="both"), mock.patch.object(guide, "prerequisites", return_value=True), \
                mock.patch.object(guide, "sign_in", return_value=type("S", (), {"profile": "p", "region": "r"})()), \
                mock.patch.object(guide, "source", return_value=(source, None)), mock.patch.object(guide, "choices") as aws_choices, \
                mock.patch.object(guide, "claude_only_choices", return_value=picked), mock.patch.object(guide, "claude_only_summary", return_value=True), \
                mock.patch.object(commands, "start") as start, mock.patch.object(commands, "start_claude_only", return_value=0) as alone, \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(guide.run(type("Args", (), {})()), 0)
        aws_choices.assert_not_called()
        start.assert_not_called()
        alone.assert_called_once()
        self.assertIn("Claude only", out.getvalue())


class Pipeline2Test(unittest.TestCase):
    def test_program_names_follow_the_profile(self):
        self.assertEqual(retrieve.program_of("app/cbl/PROG1.cbl"), "PROG1")
        self.assertEqual(retrieve.program_of("./src/main/java/org/x/OrderService.java", "java"), "src/main/java/org/x/OrderService.java")
        cards = retrieve.parse_rules(JAVA_RULE, "java")
        self.assertEqual([c["program"] for c in cards],
                         ["src/main/java/org/demo/shop/service/OrderService.java", "src/main/java/org/demo/admin/OrderService.java"])
        self.assertEqual([c["program"] for c in retrieve.parse_rules(JAVA_RULE)], ["ORDERSERVICE", "ORDERSERVICE"])  # the mainframe rule

    def test_a_rule_joins_its_module_by_file_outside_the_mainframe(self):
        model = {"modules": [{"id": "m1", "name": "OrderService", "domain": "dom:orders", "file": "src/main/java/org/demo/shop/service/OrderService.java"}],
                 "rules": [{"id": "RULE-001", "program": "src/main/java/org/demo/shop/service/OrderService.java", "domain": ""},
                           {"id": "RULE-002", "program": "src/main/java/org/demo/admin/OrderService.java", "domain": ""}],
                 "flows": []}
        given = requirements.domain_input(model, {"id": "dom:orders", "name": "Orders", "members": ["m1"]})
        self.assertEqual([r["id"] for r in given["rules"]], ["RULE-001"])  # the other OrderService stays apart
        self.assertEqual(retrieve.module_keys(model["modules"][0]), {"ORDERSERVICE", "SRC/MAIN/JAVA/ORG/DEMO/SHOP/SERVICE/ORDERSERVICE.JAVA"})


if __name__ == "__main__":
    unittest.main()
