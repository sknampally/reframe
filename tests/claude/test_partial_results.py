"""Run d97e64 (5 December 2026): the AWS side finished while the Claude side waited for its usage limit half-way through
its requirements, and the code pages read those half-written requirements, which had no ids yet (KeyError: 'id'). The
requirements step now keeps its progress apart and writes outputs/claude/requirements.json once, complete; a half result
written by an earlier version is not read as a result."""
import tempfile
import unittest

from reframe.claude import requirements
from reframe.claude.runner import StepResult
from reframe.core.errors import Stop
from reframe.core.runfolder import new_run
from reframe.report import build, code
from tests.report.test_code import CodePagesTest

RULES = [{"id": "RULE-1", "domain": "dom:pay", "name": "Amount must be positive", "source": "app/cbl/PAY01C.cbl:12-14"},
         {"id": "RULE-2", "domain": "dom:ops", "name": "Nightly job runs after close", "source": "app/jcl/PAYJOB.jcl:2"}]
MODEL = {"domains": [{"id": "dom:pay", "name": "Payments"}, {"id": "dom:ops", "name": "Operations"}], "rules": RULES, "modules": []}


def reply(rule):
    return {"functions": [{"name": f"Function for {rule}", "description": "d", "capabilities": [{"title": "t", "story": "s", "questions": [],
            "requirements": [{"kind": "functional", "pattern": "ubiquitous", "text": "The system shall pay.", "rules": [rule], "sources": []}]}]}]}


class FakeClaude:
    """Answers each domain's requirements step; `limit_on` names a step that meets the usage limit."""

    def __init__(self, limit_on=None):
        self.limit_on, self.calls = limit_on, []

    def run(self, name, prompt, timeout=0, schema=None):
        self.calls.append(name)
        if name == self.limit_on:
            return StepResult(name, False, problem="limit")
        return StepResult(name, True)

    def structured(self, result):
        return reply("RULE-1" if result.name.endswith("pay") else "RULE-2")


class PartialResultsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = new_run("demo", {"REFRAME_HOME": self.tmp.name})
        self.folder.update(project="demo")
        legacy = self.folder.root / "claude" / "legacy" / "demo"
        legacy.mkdir(parents=True)

    def test_the_result_is_written_once_complete_and_a_resume_carries_on(self):
        with self.assertRaises(Stop):
            requirements.generate(self.folder, FakeClaude(limit_on="requirements-ops"), MODEL)
        self.assertFalse(self.folder.exists(requirements.RESULT))  # nothing else can read half a result
        self.assertEqual([d["key"] for d in self.folder.load(requirements.PROGRESS)["domains"]], ["pay"])
        claude = FakeClaude()
        done = requirements.generate(self.folder, claude, MODEL)
        self.assertEqual(claude.calls, ["requirements-ops"])  # the finished domain is not asked again
        self.assertTrue(done["complete"])
        self.assertEqual([f["id"] for d in done["domains"] for f in d["functions"]], ["claude/pay/01", "claude/ops/01"])
        self.assertEqual(self.folder.load(requirements.RESULT), done)
        self.assertFalse(self.folder.exists(requirements.PROGRESS))

    def test_half_a_result_from_an_earlier_version_is_not_read_and_is_carried_on(self):
        half = {"label": requirements.LABEL, "complete": False, "steps": [],
                "domains": [{"key": "pay", "name": "Payments", "functions": [{"name": "Pay", "description": "d", "capabilities": []}]}]}
        self.folder.save("outputs/claude/model.json", MODEL)
        self.folder.save(requirements.RESULT, half)
        self.assertEqual(build.collect_claude(self.folder)["functions"], [])  # no KeyError: 'id', and no half review
        claude = FakeClaude()
        done = requirements.generate(self.folder, claude, MODEL)
        self.assertEqual(claude.calls, ["requirements-ops"])
        self.assertTrue(done["complete"] and all("id" in f for d in done["domains"] for f in d["functions"]))


class CodePagesWhileClaudeRunsTest(CodePagesTest):
    def test_the_code_pages_are_built_while_claudes_requirements_are_half_written(self):
        self.folder.save("outputs/claude/model.json", {**MODEL, "rules": [{**RULES[0], "id": "RULE-1"}]})
        self.folder.save(requirements.RESULT, {"complete": False, "domains": [{"key": "pay", "name": "Payments",
                                                                                "functions": [{"name": "Pay", "description": "d", "capabilities": []}]}]})
        self.assertEqual(code.build_code(self.folder), self.folder.path(code.FOLDER + "/index.html"))
        self.assertTrue(self.folder.path(code.FOLDER + "/app/cbl/PAY01C.cbl.html").exists())  # Claude's rules join them when it is done

def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite(PartialResultsTest(n) for n in vars(PartialResultsTest) if n.startswith("test_"))
    suite.addTests(CodePagesWhileClaudeRunsTest(n) for n in vars(CodePagesWhileClaudeRunsTest) if n.startswith("test_"))
    return suite
