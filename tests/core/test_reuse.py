"""P1-31: reframe run --reuse <run> makes its own AWS Transform job and reuses the other run's AWS Transform workspace and
connector, source bucket, Neptune graph and network. AWS Transform allows one reimagine connector per workspace (a live run
of 2 December 2026 was refused a second), and a connector names one bucket, so the bucket is shared too: the owner's choice
of 2 December 2026. The run's source goes under a key of its own."""
import re
import tempfile
import unittest
from importlib import resources
from pathlib import Path
from unittest import mock

from reframe.core import commands, pipeline, reuse, teardown
from reframe.core.errors import Outcome, Stop
from reframe.core.runfolder import Changes, find_run, new_run
from reframe.transform import workspace
from tests.core.test_commands import REFUSED, CommandsTest, ns
from tests.core.test_teardown import FakeTerraform
from tests.transform.fake_transform import FakeApi, FakeClient

ROLE = "arn:aws:iam::123456789012:role/reframe-demo-aaaaaa-kg-loader"
CLUSTER = "arn:aws:rds:us-east-1:123456789012:cluster:reframe-demo-aaaaaa-kg"
CONFIGURATION = {"s3BucketArn": "arn:aws:s3:::reframe-demo-aaaaaa-src", "neptuneClusterArn": CLUSTER, "neptuneClusterResourceId": "cluster-1",
                 "neptuneBulkUploadRoleArn": ROLE, "vpcSubnetIds": "subnet-1,subnet-2", "vpcSecurityGroupId": "sg-1"}


def lending_run(**state):
    folder = new_run("demo")
    folder.update(**{"project": "demo", "account": "123456789012", "region": "us-east-1", "graph": {"kind": "new"},
                     "transform": {"workspace_id": "ws-1", "connector_id": "con-1", "job_id": "job-1"}, **state})
    folder.save("changes/terraform-project-apply.receipt.json",
                {"created": [], "outputs": {"bucket": "reframe-demo-aaaaaa-src",
                                            "reimagine_connector": {"configuration": CONFIGURATION, "role_arn": "r", "graph": "new"}}})
    return folder


class Reader:
    def __init__(self, status="available"):
        self.status = status

    def clusters(self):
        return [{"DBClusterArn": CLUSTER, "DBClusterIdentifier": "reframe-demo-aaaaaa-kg", "Status": self.status}] if self.status else []


class LendTest(CommandsTest):
    def borrow(self, source, reader=None, workspaces=None, **k):
        values = {"account": "123456789012", "region": "us-east-1"}
        values.update(k)
        return reuse.borrow(source, values["account"], values["region"], reader or Reader(),
                            [{"id": "ws-1", "name": "reframe-demo-aaaaaa"}] if workspaces is None else workspaces)

    def test_the_workspace_connector_bucket_and_graph_are_borrowed_as_they_are(self):
        lent = self.borrow(reuse.lender(lending_run().root.name))
        graph = lent["graph"]
        self.assertEqual((graph["kind"], graph["name"]), ("existing", "reframe-demo-aaaaaa-kg"))
        self.assertEqual(graph["variables"]["existing_graph"]["configuration"], CONFIGURATION)  # the connector's own values, unchanged
        self.assertEqual(graph["variables"]["shared_bucket"], "reframe-demo-aaaaaa-src")  # Terraform makes no bucket or roles
        self.assertEqual(lent["reuse"], {"run": graph["from_run"], "workspace_id": "ws-1", "connector_id": "con-1",
                                         "bucket": "reframe-demo-aaaaaa-src"})
        self.assertEqual(reuse.shared({"reuse": lent["reuse"]}), lent["reuse"])
        self.assertIsNone(reuse.shared({"reuse": {"run": "aaaaaa", "workspace_id": "ws-1"}}))  # a run recorded before the bucket was shared

    def test_a_run_that_cannot_lend_is_refused(self):
        cases = {"torn down": ({"torn_down": "2026-12-01T00:00:00Z"}, "torn down"),
                 "itself borrowing": ({"reuse": {"run": "cccccc"}}, "use --reuse cccccc"),
                 "no workspace yet": ({"transform": {}}, "has not made"),
                 "no connector yet": ({"transform": {"workspace_id": "ws-1"}}, "has not made"),
                 "being torn down": ({"teardown": {"status": "running"}}, "being torn down"),
                 "teardown requested": ({"teardown": {"status": "requested"}}, "being torn down")}
        for name, (state, words) in cases.items():
            with self.assertRaises(Stop, msg=name) as raised:
                reuse.lender(lending_run(**state).root.name)
            self.assertIn(words, raised.exception.message, name)

    def test_its_resources_must_still_be_there_in_the_same_account_and_region(self):
        source = reuse.lender(lending_run().root.name)
        cases = {"another region": ({"region": "eu-west-1"}, "same ones"),
                 "another account": ({"account": "999999999999"}, "same ones"),
                 "graph gone": ({"reader": Reader(status=None)}, "not in this region any more"),
                 "graph stopped": ({"reader": Reader(status="stopped")}, "stopped, not available"),
                 "workspace gone": ({"workspaces": []}, "workspace is not there any more")}
        for name, (k, words) in cases.items():
            with self.assertRaises(Stop, msg=name) as raised:
                self.borrow(source, **k)
            self.assertEqual(raised.exception.outcome, Outcome.REFUSED)
            self.assertIn(words, raised.exception.message, name)


class PrepareTest(CommandsTest):
    def test_prepare_records_the_borrowed_resources_and_lists_no_clusters(self):
        source = lending_run()
        folder = new_run("demo")
        folder.update(project="demo", profile="p", region="us-east-1", terraform="terraform", source="/src", mode="autonomous",
                      reuse_arg=source.root.name)
        ctx = pipeline.Context(folder, mock.Mock(), Changes(folder, "test"))
        client = mock.Mock(call=lambda name, args: {"items": [{"id": "ws-1"}]})
        said = []
        with mock.patch.object(pipeline.Context, "client", return_value=client), \
                mock.patch("reframe.core.preflight.check", return_value=mock.Mock(account="123456789012", terraform="1.9.8", as_json=dict)), \
                mock.patch("reframe.core.preflight.require"), \
                mock.patch("reframe.infrastructure.neptune.Reader", return_value=Reader()), \
                mock.patch("reframe.infrastructure.neptune.candidates") as listed, \
                mock.patch("reframe.infrastructure.network.need_a_vpc") as vpc:
            pipeline.prepare(ctx, prompt=None, say=said.append)
        listed.assert_not_called()
        vpc.assert_not_called()  # the other run's VPC is used
        state = folder.state
        self.assertEqual(state["graph"]["from_run"], source.root.name)
        self.assertEqual((state["reuse"]["workspace_id"], state["reuse"]["connector_id"]), ("ws-1", "con-1"))
        self.assertIn(f"reuses run {source.root.name}", "".join(said))


class WorkspaceTest(unittest.TestCase):
    def set_up(self, client, folder):
        return workspace.set_up(client, folder, Changes(folder, "t"), workspace_name="reframe-demo-bbbbbb",
                                connector_name="reframe-demo-bbbbbb-reimagine", connector={"role_arn": None, "configuration": CONFIGURATION},
                                account="123456789012", project="demo", sleep=lambda s: None, workspace_id="ws-lent", connector_id="con-lent")

    def test_the_other_runs_workspace_and_connector_are_used_and_nothing_is_made(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = new_run("demo", {"REFRAME_HOME": tmp})
            client = FakeClient()
            client.status = "ACTIVE"
            ids = self.set_up(client, folder)
            self.assertEqual(folder.state["transform"], {"workspace_id": "ws-lent", "connector_id": "con-lent"})
        self.assertEqual(ids, {"workspace_id": "ws-lent", "connector_id": "con-lent"})
        for change in ("create_workspace", "create_connector", "accept_connector"):
            self.assertEqual(client.changed(change), [], change)

    def test_a_connector_that_is_not_active_is_not_accepted_for_the_other_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = new_run("demo", {"REFRAME_HOME": tmp})
            client = FakeClient()
            client.status = "PENDING"
            with self.assertRaises(Stop) as raised:
                self.set_up(client, folder)
        self.assertEqual(raised.exception.outcome, Outcome.REFUSED)
        self.assertIn("reused run's reimagine connector is PENDING", raised.exception.message)
        self.assertEqual(client.changed("accept_connector"), [])


class TeardownTest(CommandsTest):
    def ctx(self, folder):
        folder.save("terraform/bootstrap/terraform.tfstate", {})
        ctx = pipeline.Context.load(folder)
        tf = FakeTerraform()
        tf.project = [i for i in tf.project if i["type"] != "aws_vpc"]
        ctx.terraform = lambda: tf
        ctx.client = lambda: self.client
        ctx.api = lambda: FakeApi(connectors=[{"connectorId": "con-2"}])
        return ctx

    def setUp(self):
        super().setUp()
        self.client = FakeClient()
        patcher = mock.patch.multiple("reframe.infrastructure.network", transform_interfaces=lambda aws, vpc: [],
                                      delete_interfaces=lambda aws, changes, vpc: [],
                                      leftovers=lambda aws, run, project: {"exists": [], "stale_index": [], "unchecked": []})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.lender = lending_run(profile="p", terraform="terraform")
        self.borrower = new_run("demo")
        run = self.borrower.root.name
        self.borrower.update(project="demo", profile="p", region="us-east-1", terraform="terraform", account="123456789012",
                             reuse={"run": self.lender.root.name, "workspace_id": "ws-1", "connector_id": "con-1",
                                    "bucket": "reframe-demo-aaaaaa-src"},
                             graph={"kind": "existing", "name": "reframe-demo-aaaaaa-kg", "from_run": self.lender.root.name},
                             transform={"workspace_id": "ws-1", "connector_id": "con-1", "job_id": "job-2"})
        self.borrower.save("changes/terraform-project-apply.receipt.json", {})
        self.borrower.save("changes/source-upload.receipt.json", {"key": f"reframe/runs/{run}/source/abc.zip"})
        self.borrower.save("changes/claude-graph-upload.receipt.json", {})

    def test_the_borrowers_teardown_deletes_only_its_job_and_its_own_objects(self):
        ctx, said = self.ctx(self.borrower), []
        run = self.borrower.root.name
        versions = {f"reframe/runs/{run}/source/": [{"Key": f"reframe/runs/{run}/source/abc.zip", "VersionId": "v1"}],
                    f"reframe/claude-graph/{run}.nq": [{"Key": f"reframe/claude-graph/{run}.nq", "VersionId": "v2"},
                                                       {"Key": f"reframe/claude-graph/{run}.nq.bak", "VersionId": "v3"}],
                    "transform-output/job-2/": [{"Key": "transform-output/job-2/a.json", "VersionId": "v4"}]}
        consented = teardown.ask(ctx, lambda prompt: "yes", said.append)
        kinds = [i["kind"] for i in consented]
        self.assertIn("AWS Transform job", kinds)
        self.assertNotIn("AWS Transform connector", kinds)  # the other run's
        self.assertNotIn("AWS Transform workspace", kinds)
        objects = [i["name"] for i in consented if i["from"] == "the run's receipts"]
        self.assertEqual(objects, list(versions))
        self.assertIn(f"Run {self.lender.root.name}'s AWS Transform workspace and connector, source bucket, Neptune graph and network are reused",
                      "".join(said))
        with mock.patch("reframe.source.s3.versions", side_effect=lambda aws, bucket, prefix: versions[prefix]) as listed, \
                mock.patch("reframe.source.s3.delete_versions", side_effect=lambda aws, bucket, items: len(items)) as deleted:
            teardown.delete(ctx, consented, said.append)
        self.assertEqual({c.args[1].name for c in listed.call_args_list}, {"reframe-demo-aaaaaa-src"})
        self.assertEqual([v["VersionId"] for v in deleted.call_args.args[2]], ["v1", "v2", "v4"])  # never a key that only starts the same
        self.assertEqual([a["jobId"] for a in self.client.changed("delete_job")], ["job-2"])
        self.assertEqual(self.client.changed("delete_workspace"), [])
        self.assertEqual(ctx.api().deleted, [])

    def test_a_run_recorded_before_the_bucket_was_shared_deletes_its_own_connector(self):
        self.borrower.update(reuse={"run": self.lender.root.name, "workspace_id": "ws-1"},
                             transform={"workspace_id": "ws-1", "connector_id": "con-2", "job_id": "job-2"})
        said = []
        consented = teardown.ask(self.ctx(self.borrower), lambda prompt: "yes", said.append)
        kinds = [i["kind"] for i in consented]
        self.assertIn("AWS Transform connector", kinds)
        self.assertIn("AWS Transform workspace, Neptune graph and network are reused", "".join(said))
        self.assertNotIn("AWS Transform workspace", kinds)
        self.assertFalse(any(i["from"] == "the run's receipts" for i in consented))

    def test_the_lender_is_not_torn_down_while_a_run_reuses_it(self):
        with self.assertRaises(Stop) as raised:
            teardown.ask(self.ctx(self.lender), lambda prompt: "yes", lambda text: None)
        self.assertIn(f"run {self.borrower.root.name} reuses this run's", raised.exception.message)
        self.borrower.update(torn_down="2026-12-02T00:00:00Z")
        self.assertIsNotNone(teardown.ask(self.ctx(self.lender), lambda prompt: "yes", lambda text: None))

    def test_a_borrower_that_made_nothing_does_not_hold_the_lender(self):
        # it recorded the reuse, then stopped before any change: it uses nothing of the lender's
        idle = new_run("demo")
        idle.update(project="demo", reuse={"run": self.lender.root.name, "bucket": "reframe-demo-aaaaaa-src"})
        self.borrower.update(torn_down="2026-12-02T00:00:00Z")
        self.assertEqual(reuse.borrowers(self.lender), [])
        idle.save("changes/terraform-bootstrap-apply.receipt.json", {})
        self.assertEqual(reuse.borrowers(self.lender), [idle.root.name])

    def test_a_run_with_nothing_left_is_marked_torn_down(self):
        ctx = self.ctx(self.borrower)
        with mock.patch.object(teardown, "inventory", return_value=[]):
            self.assertIsNone(teardown.ask(ctx, lambda prompt: "yes", lambda text: None))
        self.assertTrue(self.borrower.state.get("torn_down"))
        self.assertEqual(reuse.borrowers(self.lender), [])


class RunCommandTest(CommandsTest):
    def args(self, **k):
        return ns(**{"source": "/src", "tools": "both", "profile": "p", "ref": None, "mode": "autonomous", "region": None, "project": None,
                     "graph": None, "terraform": None, "foreground": False, "reuse": None, **k})

    def test_reuse_is_checked_before_anything_is_made(self):
        lender = lending_run(torn_down="2026-12-01T00:00:00Z")
        with mock.patch.object(commands, "start") as start, mock.patch.object(commands, "claude_signin", return_value=None):
            self.assertEqual(self.call(commands.run, self.args(reuse=lender.root.name)), REFUSED)
            self.assertEqual(self.call(commands.run, self.args(reuse=lending_run().root.name, graph="new")), REFUSED)
            self.assertEqual(self.call(commands.run, self.args(reuse=lending_run().root.name, tools="claude")), REFUSED)
        start.assert_not_called()

    def test_the_run_records_what_it_reuses(self):
        lender = lending_run()
        with mock.patch("reframe.core.setup.load_config", return_value={}), \
                mock.patch.object(commands, "claude_signin", return_value=None), mock.patch.object(commands, "aws_signin", return_value=None), \
                mock.patch.object(commands, "start", return_value=0) as start:
            self.assertEqual(self.call(commands.run, self.args(reuse=lender.root.name)), 0)
        self.assertEqual(start.call_args.kwargs["reuse"], lender.root.name)
        source = Path(self.tmp.name) / "legacy-source"
        source.mkdir()
        (source / "A.cbl").write_text("       PROGRAM-ID. A.\n")
        def prepare(ctx, prompt, say):
            ctx.folder.update(graph={"kind": "existing", "name": "g", "from_run": lender.root.name, "variables": {}})
        with mock.patch("reframe.core.pipeline.prepare", side_effect=prepare), mock.patch.object(commands, "_start_worker", return_value=1):
            self.call(commands.start, source=str(source), profile="p", ref=None, mode="autonomous", region="us-east-1", project=None,
                      graph=None, terraform="terraform", foreground=False, reuse=lender.root.name)
        self.assertEqual(find_run(None).state["reuse_arg"], lender.root.name)


class ClaudeGraphTest(unittest.TestCase):
    def test_claude_graph_is_loaded_into_a_reused_graph_unless_told_not_to(self):
        from reframe.claude import load
        ctx = mock.Mock(state={"graph": {"kind": "existing", "from_run": "aaaaaa"}, "claude": {}})
        self.assertTrue(load.should_load(ctx)[0])
        ctx.state["claude"] = {"graph_load": "no"}
        self.assertFalse(load.should_load(ctx)[0])
        ctx.state = {"graph": {"kind": "existing", "name": "theirs"}, "claude": {}}
        self.assertFalse(load.should_load(ctx)[0])  # a client's cluster still needs the person's yes


class TerraformTest(unittest.TestCase):
    def test_a_shared_bucket_makes_no_bucket_or_roles_and_keeps_earlier_runs_addresses(self):
        root = resources.files("reframe.infrastructure") / "terraform"
        project, repo = (root / "project" / "main.tf").read_text(), (root / "modules" / "repo" / "main.tf").read_text()
        for module in ("repo", "reimagine_role"):
            block = re.search(rf'module "{module}" \{{.*?\n\}}', project, re.S).group(0)
            self.assertRegex(block, r"count\s+= var.shared_bucket == null \? 1 : 0")
            self.assertIn(f"from = module.{module}\n  to   = module.{module}[0]", project)  # a run made before keeps its resources
        self.assertIn("var.shared_bucket == null || var.existing_graph != null", project)
        self.assertNotIn("readers", repo)


if __name__ == "__main__":
    unittest.main()
