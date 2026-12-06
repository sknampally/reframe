"""P4-16 (#536): a worked example's WHEN never contradicts its GIVEN, and its criterion sits only under the requirement
whose case it tests. Built from CardDemo's ASGD-C01, where one rule ("kept on a normal end, discarded on an abend") is
behind two requirements and its only example is the abend."""
import unittest

from reframe.design import specs

KEY = "rec/x/BR-002"
SORT = {"key": KEY, "kind": "error_handling", "name": "Re-sequence transactions by card number", "program": "CREASTMT", "evidence": [],
        "text": "WHEN the sort step ends normally, THE Card Statement Production SHALL keep the work copy, and WHEN it ends abnormally, SHALL discard it.",
        "examples": [{"given": [{"field": "sort step outcome", "value": "abend"}], "then": "The work copy is not kept."}]}
REQS = [{"code": "REQ-F-002", "text": "When the sort step ends normally, the system shall keep the card-ordered work copy.", "rules": [KEY]},
        {"code": "REQ-F-003", "text": "If the sort step ends abnormally, then the system shall discard the card-ordered work copy.", "rules": [KEY]}]


def capability(criteria):
    shared = [{"example": x["example"], "rule": x["rules"][0], "given": x["given"], "then": x["then"], "requirements": x["requirements"]}
              for x in criteria if x.get("example")]
    return {"key": "cap", "requirements": REQS, "needs_criteria": [], "technical_rules": [], "shared_examples": shared,
            "example_covered": sorted({c for x in criteria if not x.get("example") for c in x["requirements"]})}


def answer(placement, acceptance=()):
    return {"capabilities": [{"key": "cap", "summary": "Sorts.", "acceptance": list(acceptance), "design_notes": [], "placement": placement,
                              "needs": [{"text": "Each card's statement lists only that card's transactions.", "requirements": ["REQ-F-002", "REQ-F-003"]}]}]}


class WorkedExamplePlacementTest(unittest.TestCase):
    def setUp(self):
        self.criteria = specs.example_criteria(REQS, {KEY: SORT})
        self.data = {"capabilities": [capability(self.criteria)]}

    def test_the_when_is_the_event_not_the_other_branchs_condition(self):
        [c] = self.criteria
        self.assertEqual(c["given"], "sort step outcome: abend")
        self.assertEqual(c["when"], "the Card Statement Production processes these inputs")
        self.assertNotIn("normally", c["when"])

    def test_an_example_behind_several_requirements_is_asked_about(self):
        [c] = self.criteria
        self.assertEqual((c["example"], c["requirements"]), ("E1", ["REQ-F-002", "REQ-F-003"]))
        one = specs.example_criteria(REQS[1:], {KEY: SORT})
        self.assertNotIn("example", one[0])  # behind one requirement: nothing to ask
        self.assertIn('"placement"', specs.PROMPT)
        self.assertIn("placement", specs.SCHEMA["properties"]["capabilities"]["items"]["properties"])
        self.assertNotIn("placement", specs.SCHEMA["properties"]["capabilities"]["items"]["required"])  # a saved answer still fits

    def test_the_placement_is_checked(self):
        cases = {
            "unplaced": ([], ["example E1 is placed 0 times, not once"]),
            "twice": ([{"example": "E1", "requirements": ["REQ-F-003"]}] * 2, ["example E1 is placed 2 times, not once"]),
            "not its own": ([{"example": "E1", "requirements": ["REQ-F-009"]}], ["example E1 must be placed under one or more of its own requirements"]),
            "unknown": ([{"example": "E9", "requirements": ["REQ-F-003"]}], ['placement names example "E9"']),
            "keep left bare": ([{"example": "E1", "requirements": ["REQ-F-003"]}], ["requirement REQ-F-002 has no acceptance criterion once its shared examples are placed"]),
        }
        for name, (placement, expected) in cases.items():
            found = specs.problems(answer(placement), self.data)
            for e in expected:
                self.assertTrue(any(e in p for p in found), f"{name}: {found}")
        written = {"requirement": "REQ-F-002", "rules": [KEY], "given": "sort step outcome: normal end", "when": "the sort step ends",
                   "then": "The work copy is kept."}
        self.assertEqual(specs.problems(answer([{"example": "E1", "requirements": ["REQ-F-003"]}], [written]), self.data), [])

    def test_the_criterion_sits_only_under_the_requirement_its_case_tests(self):
        spec = {"key": "cap", "requirements": [dict(q) for q in REQS], "acceptance": self.criteria, "needs_criteria": [], "technical_rules": [],
                "screen_titles": [], "tables": [], "shared_examples": [], "example_covered": []}
        written = {"summary": "Sorts.", "design_notes": [], "placement": [{"example": "E1", "requirements": ["REQ-F-003"]}],
                   "acceptance": [{"requirement": "REQ-F-002", "rules": [KEY], "given": "sort step outcome: normal end", "when": "the sort step ends",
                                   "then": "The work copy is kept."}]}
        out = specs.finish(spec, written)
        by_code = {q["code"]: q["criteria"] for q in out["requirements"]}
        self.assertEqual(by_code, {"REQ-F-002": ["AC-02"], "REQ-F-003": ["AC-01"]})
        self.assertEqual(out["acceptance"][0]["requirements"], ["REQ-F-003"])
        self.assertNotIn("example", out["acceptance"][0])
        self.assertFalse({"shared_examples", "example_covered"} & set(out))
        # with no placement (an answer saved before P4-16), every requirement its rule is behind, as before
        before = specs.finish(dict(spec, requirements=[dict(q) for q in REQS]), {"summary": "Sorts."})
        self.assertEqual(before["acceptance"][0]["requirements"], ["REQ-F-002", "REQ-F-003"])


if __name__ == "__main__":
    unittest.main()
