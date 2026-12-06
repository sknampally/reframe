import json
from pathlib import Path
import tempfile
import unittest

from reframe.infrastructure import terraform_runner as terraform
from reframe.core.errors import Outcome, Stop
from reframe.core.runfolder import Changes, new_run
from reframe.core.shell import Aws, Result

from tests.fakes import FakeRunner

CREDENTIALS = {"AccessKeyId": "AKIAEXAMPLE", "SecretAccessKey": "secret", "SessionToken": "token"}


def plan(*changes):
    return {"resource_changes": [{"address": a, "mode": "managed", "change": {"actions": list(acts)}} for a, acts in changes]
            + [{"address": "data.aws_caller_identity.current", "mode": "data", "change": {"actions": ["read"]}}]}


class PlanCheckTest(unittest.TestCase):
    def test_only_creates(self):
        self.assertEqual(terraform.only_creates(plan(("a", ["create"]), ("b", ["no-op"]))), ["a"])
        with self.assertRaises(Stop) as stop:
            terraform.only_creates(plan(("a", ["create"]), ("b", ["delete", "create"])))
        self.assertEqual(stop.exception.outcome, Outcome.REFUSED)

    def test_only_deletes_what_the_run_created(self):
        self.assertEqual(terraform.only_deletes(plan(("a", ["delete"])), {"a"}), ["a"])
        with self.assertRaises(Stop):
            terraform.only_deletes(plan(("a", ["delete"]), ("other", ["delete"])), {"a"})
        with self.assertRaises(Stop):
            terraform.only_deletes(plan(("a", ["update"])), {"a"})

    def test_a_resource_recorded_before_the_moved_blocks_is_still_this_runs(self):
        moved = {"resource_changes": [{"address": "module.repo[0].aws_s3_bucket.source", "previous_address": "module.repo.aws_s3_bucket.source",
                                       "mode": "managed", "change": {"actions": ["delete"]}},
                                      {"address": "module.reimagine_role[0].aws_iam_role.connector", "mode": "managed", "change": {"actions": ["delete"]}}]}
        old = {"module.repo.aws_s3_bucket.source", "module.reimagine_role.aws_iam_role.connector"}
        self.assertEqual(terraform.only_deletes(moved, old), ["module.repo[0].aws_s3_bucket.source", "module.reimagine_role[0].aws_iam_role.connector"])
        with self.assertRaises(Stop):  # another module's [0] is not renamed
            terraform.only_deletes(plan(("module.neptune_graph[0].aws_vpc.graph", ["delete"])), {"module.neptune_graph.aws_vpc.graph"})

    def test_inits_across_runs_wait_for_each_other(self):
        import os
        import threading
        import time
        from unittest import mock
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"REFRAME_HOME": tmp}):
            order = []

            def second():
                with terraform.cache_lock():
                    order.append("second")

            with terraform.cache_lock():
                thread = threading.Thread(target=second)
                thread.start()
                time.sleep(0.2)
                order.append("first done")
            thread.join(5)
            self.assertEqual(order, ["first done", "second"])

    def test_provider_links_become_own_copies(self):
        import os
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / "cache" / "aws" / "darwin_arm64"
            cache.mkdir(parents=True)
            (cache / "terraform-provider-aws").write_bytes(b"provider")
            providers = Path(tmp) / "run" / ".terraform" / "providers" / "aws"
            providers.mkdir(parents=True)
            os.symlink(cache, providers / "darwin_arm64")
            replaced = terraform.own_providers(Path(tmp) / "run" / ".terraform" / "providers")
            self.assertEqual(len(replaced), 1)
            own = providers / "darwin_arm64"
            self.assertFalse(own.is_symlink())
            (cache / "terraform-provider-aws").write_bytes(b"rewritten by another run's init")
            self.assertEqual((own / "terraform-provider-aws").read_bytes(), b"provider")

    def test_names_fit_aws_limits(self):
        n = terraform.names("a" * 30, "abc123")
        self.assertLessEqual(len(n["bucket"]), 63)
        self.assertLessEqual(len(n["state_bucket"]), 63)


class ApplyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = {"REFRAME_HOME": self.tmp.name}
        import os
        self.old = os.environ.get("REFRAME_HOME")
        os.environ["REFRAME_HOME"] = self.tmp.name
        self.folder = new_run("demo", self.env)

    def tearDown(self):
        import os
        if self.old is None:
            os.environ.pop("REFRAME_HOME", None)
        else:
            os.environ["REFRAME_HOME"] = self.old
        self.tmp.cleanup()

    def fake(self, plans):
        plans = iter(plans)
        fake = FakeRunner().add(["aws", "configure", "export-credentials"], 0, CREDENTIALS)
        fake.add(["terraform"], 0, "")  # replaced per call below
        fake.script.pop()

        def tf(argv, env, data):
            command = argv[2]
            if command == "show":
                return Result(0, json.dumps(next(plans)), "")
            if command == "output":
                return Result(0, json.dumps({"bucket": {"value": "reframe-demo-x-src"}}), "")
            return Result(0, "", "")
        fake.script.append((("terraform",), tf))
        return fake

    def test_apply_records_created_and_outputs(self):
        fake = self.fake([plan(("module.repo.aws_s3_bucket.source", ["create"]))])
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        receipt = tf.apply("project", Changes(self.folder, "t"), {"bucket": "s", "key": "k", "region": "us-east-1"})
        self.assertEqual(receipt["created"], ["module.repo.aws_s3_bucket.source"])
        self.assertEqual(receipt["outputs"]["bucket"], "reframe-demo-x-src")
        applied = fake.ran("terraform", f"-chdir={tf.base / 'project'}", "apply")
        self.assertEqual(len(applied), 1)
        env = fake.calls[-1][1]
        self.assertEqual(env["AWS_SESSION_TOKEN"], "token")
        self.assertNotIn("AWS_PROFILE", env)
        self.assertTrue((tf.base / "modules" / "neptune_graph" / "main.tf").exists())

    def test_a_plan_that_changes_only_outputs_is_applied(self):
        outputs_only = {**plan(), "output_changes": {"bucket": {"actions": ["create"]}}}
        fake = self.fake([outputs_only])
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        receipt = tf.apply("project", Changes(self.folder, "t"), {"bucket": "s", "key": "k", "region": "us-east-1"})
        self.assertEqual(receipt["created"], [])
        self.assertEqual(len(fake.ran("terraform", f"-chdir={tf.base / 'project'}", "apply")), 1)  # so the outputs reach the state

    def test_a_plan_that_changes_nothing_is_not_applied(self):
        fake = self.fake([{**plan(), "output_changes": {"bucket": {"actions": ["no-op"]}}}])
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        tf.apply("project", Changes(self.folder, "t"), {"bucket": "s", "key": "k", "region": "us-east-1"})
        self.assertEqual(fake.ran("terraform", f"-chdir={tf.base / 'project'}", "apply"), [])

    def test_plan_tried_again_when_the_provider_stops_responding(self):
        fake = self.fake([plan(("module.repo.aws_s3_bucket.source", ["create"]))])
        tf_handler = fake.script[-1][1]
        plans = {"n": 0}

        def flaky(argv, env, data):
            if argv[2] == "plan":
                plans["n"] += 1
                if plans["n"] == 1:
                    return Result(1, "", "Error: Plugin did not respond")
            return tf_handler(argv, env, data)
        fake.script[-1] = (("terraform",), flaky)
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        tf.apply("project", Changes(self.folder, "t"), {"bucket": "s", "key": "k", "region": "us-east-1"})
        self.assertEqual(plans["n"], 2)

    def test_refused_plan_is_not_applied(self):
        fake = self.fake([plan(("module.repo.aws_s3_bucket.source", ["update"]))])
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        with self.assertRaises(Stop):
            tf.apply("project", Changes(self.folder, "t"))
        self.assertEqual(fake.ran("terraform", f"-chdir={tf.base / 'project'}", "apply"), [])

    def test_destroy_after_apply(self):
        fake = self.fake([plan(("a", ["create"])), plan(("a", ["delete"]))])
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        changes = Changes(self.folder, "t")
        tf.apply("bootstrap", changes)
        self.assertEqual(tf.destroy("bootstrap", changes)["deleted"], ["a"])

    def test_an_apply_that_fails_part_way_has_already_recorded_its_plan(self):
        # 1 December 2026: the apply stopped at the region's VPC limit after making the IAM roles and the bucket, and the
        # retry planned only the rest, so the first ones were never recorded and teardown refused to delete anything
        fake = self.fake([plan(("module.repo.aws_s3_bucket.source", ["create"]), ("module.neptune_graph[0].aws_vpc.graph", ["create"]))])
        handler = fake.script[-1][1]

        def stops_at_the_vpc(argv, env, data):
            if argv[2] == "apply":
                return Result(1, "", "Error: creating EC2 VPC: VpcLimitExceeded")
            return handler(argv, env, data)
        fake.script[-1] = (("terraform",), stops_at_the_vpc)
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        with self.assertRaises(Stop):
            tf.apply("project", Changes(self.folder, "t"))
        self.assertEqual(self.folder.load("terraform/project/created.json"),
                         ["module.neptune_graph[0].aws_vpc.graph", "module.repo.aws_s3_bucket.source"])

    def test_a_destroy_deletes_only_what_the_run_recorded_and_names_the_rest(self):
        self.folder.save("terraform/project/created.json", ["a"])
        fake = self.fake([plan(("a", ["delete"]), ("b", ["delete"])), plan(("a", ["delete"]))])
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        done = tf.destroy("project", Changes(self.folder, "t"))
        self.assertEqual((done["deleted"], done["left"]), (["a"], ["b"]))
        plans = fake.ran("terraform", f"-chdir={tf.base / 'project'}", "plan")
        self.assertEqual([[x for x in argv if x.startswith("-target=")] for argv in plans], [[], ["-target=a"]])
        self.assertEqual(len(fake.ran("terraform", f"-chdir={tf.base / 'project'}", "apply")), 1)

    def test_a_destroy_that_left_resources_is_planned_again_next_time(self):
        self.folder.save("terraform/project/created.json", ["a"])
        # the second destroy first settles the earlier attempt against the state (one plan), then plans and destroys
        fake = self.fake([plan(("a", ["delete"]), ("b", ["delete"])), plan(("a", ["delete"])), plan(("b", ["delete"])), plan(("b", ["delete"]))])
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        changes = Changes(self.folder, "t")
        self.assertEqual(tf.destroy("project", changes)["left"], ["b"])
        self.folder.save("terraform/project/created.json", ["a", "b"])  # b recorded since
        self.assertEqual(tf.destroy("project", changes), {"deleted": ["b"], "left": []})

    def test_a_targeted_destroy_that_reaches_anything_unrecorded_is_refused(self):
        self.folder.save("terraform/project/created.json", ["a"])
        # destroying "a" would also destroy "b", which depends on it and which the run did not record
        fake = self.fake([plan(("a", ["delete"]), ("b", ["delete"])), plan(("a", ["delete"]), ("b", ["delete"]))])
        tf = terraform.Terraform(self.folder, Aws("p", "us-east-1", fake), "terraform", fake)
        tf.install()
        with self.assertRaises(Stop):
            tf.destroy("project", Changes(self.folder, "t"))
        self.assertEqual(fake.ran("terraform", f"-chdir={tf.base / 'project'}", "apply"), [])


if __name__ == "__main__":
    unittest.main()
