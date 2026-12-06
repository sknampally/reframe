"""P1-27 (#549): a region at its VPC limit is refused before a new graph's VPC is made, and an AWS limit that refuses part of
an apply is said first, in plain words. Found on 30 November 2026: a CardDemo run started while another run's teardown still
held its VPC, and Terraform's CreateVpc was refused with VpcLimitExceeded part-way through the apply."""
import unittest

from reframe.core.errors import NotSent, Outcome, Stop
from reframe.infrastructure import network
from reframe.infrastructure.terraform_runner import limit_reached

TERRAFORM = ("Error: creating EC2 VPC: operation error EC2: CreateVpc, https response error StatusCode: 400, RequestID: "
             "d9d778f4-0000-0000-0000-000000000000, api error VpcLimitExceeded: The maximum number of VPCs has been reached.")


class FakeAws:
    def __init__(self, vpcs=None, quota=None, fail=()):
        self.vpcs, self.quota, self.fail, self.calls = vpcs, quota, set(fail), []

    def read(self, *arguments):
        self.calls.append(arguments[:2])
        if arguments[0] in self.fail:
            raise NotSent(f"aws {' '.join(arguments[:2])} failed")
        if arguments[:2] == ("ec2", "describe-vpcs"):
            return {"Vpcs": [{"VpcId": f"vpc-{i}"} for i in range(self.vpcs)]}
        return {"Quota": {"Value": self.quota}} if self.quota is not None else {}


class VpcRoomTest(unittest.TestCase):
    def test_the_quota_or_awss_default(self):
        self.assertEqual(network.vpc_room(FakeAws(vpcs=4, quota=10.0)), {"count": 4, "limit": 10, "from": "the account's quota"})
        found = network.vpc_room(FakeAws(vpcs=4, fail=["service-quotas"]))
        self.assertEqual((found["limit"], found["from"]), (5, "AWS's default, as the quota could not be read"))
        self.assertIsNone(network.vpc_room(FakeAws(vpcs=4, fail=["ec2"])))  # cannot tell: nothing said up front

    def test_a_region_at_its_limit_refuses_a_new_graph_before_anything_is_made(self):
        with self.assertRaises(Stop) as raised:
            network.need_a_vpc(FakeAws(vpcs=5, fail=["service-quotas"]), "us-east-1")
        self.assertEqual(raised.exception.outcome, Outcome.REFUSED)
        said = str(raised.exception)
        for words in ("already holds 5 VPCs", "its limit is 5", "nothing was created", "teardown", "VPCs per Region", "--graph existing"):
            self.assertIn(words, said)
        network.need_a_vpc(FakeAws(vpcs=4, fail=["service-quotas"]), "us-east-1")  # room for one more
        network.need_a_vpc(FakeAws(vpcs=12, fail=["ec2"]), "us-east-1")  # cannot tell: Terraform's own refusal still names it


class LimitMessageTest(unittest.TestCase):
    def test_a_limit_is_said_first_in_plain_words(self):
        said = limit_reached(TERRAFORM)
        self.assertTrue(said.startswith("AWS refused part of it: the region is at its VPC limit (VpcLimitExceeded)."))
        self.assertIn("reframe resume", said)
        self.assertLess(len(said), 200)  # the stop message keeps the first 200 characters
        self.assertIn("(SomethingLimitExceeded)", limit_reached("api error SomethingLimitExceeded: no"))
        self.assertEqual(limit_reached("Error: creating S3 bucket: AccessDenied"), "")


if __name__ == "__main__":
    unittest.main()
