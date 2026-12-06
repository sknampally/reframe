"""Release review, 3 December 2026: every requirement ends with an acceptance criterion, or with the recorded reason it has
none. Only a requirement purely about the old screen's unsupported keys or cursor is exempt; paging, exit keys and re-entry
can hide behaviour the business needs, so they get criteria written against the modern screen."""
import unittest

from reframe.design import specs

UNSUPPORTED = {"key": "r1", "kind": "validation", "name": "Reject other keys",
               "text": "WHEN the user presses any key other than ENTER or PF3, THE screen SHALL show 'Invalid key pressed'"}
PAGING = {"key": "r2", "kind": "business", "name": "Page forward", "text": "WHEN the user presses PF8, THE list SHALL show the next ten "
          "transactions, skipping the one already shown"}
BUSINESS = {"key": "r3", "kind": "business", "name": "Limit", "text": "THE system SHALL refuse an amount over 10000.00"}


class ExemptTest(unittest.TestCase):
    def test_only_pure_key_or_cursor_handling_is_exempt_and_says_why(self):
        why = specs.exempt([UNSUPPORTED])
        self.assertIn("handling of unsupported keys", why)
        self.assertIn("no acceptance criterion", why)
        self.assertEqual(specs.exempt([PAGING]), "")  # paging is legacy interaction, but it gets a criterion
        self.assertEqual(specs.class_for(PAGING), specs.LEGACY)
        self.assertEqual(specs.exempt([UNSUPPORTED, BUSINESS]), "")  # a business rule behind it: not exempt
        self.assertEqual(specs.exempt([]), "")

    def test_the_check_accepts_an_exempt_requirement_and_flags_the_rest(self):
        spec = {"key": "cap", "requirements": [{"code": "REQ-F-001", "rules": ["r1"], "criteria": [], "exempt": specs.exempt([UNSUPPORTED]),
                                                "class": specs.LEGACY, "text": "Other keys are refused"},
                                               {"code": "REQ-F-002", "rules": ["r2"], "criteria": [], "class": specs.LEGACY, "text": "Paging"}],
                "acceptance": [], "screens": [], "contracts": [], "tables": [], "design_notes": [], "rules": []}
        found = specs.check(spec, {"requirements": spec["requirements"]}, {"r1": UNSUPPORTED, "r2": PAGING}, set(), {})
        self.assertEqual(found, ["cap: REQ-F-002 has no acceptance criterion"])

    def test_the_prompt_asks_for_criteria_against_the_modern_screen(self):
        self.assertIn("against what the modern screen does instead", specs.PROMPT)


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(ExemptTest(n) for n in vars(ExemptTest) if n.startswith("test_"))
