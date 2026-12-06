"""P4-15 (#535): the specifications state each requirement as the business need it serves, citing what it restates, and a
capability that only moves data is built as part of the one it serves. Built from CardDemo's statements: a sort by card
number (ASGD-C01) only prepares the data the statements (ASGD-C03) print."""
import unittest

from reframe.design import designpage, package, specs

SORT, PRINT = "rec/stmt#1", "rec/stmt#3"
SORT_REQ = {"code": "REQ-F-001", "text": "The system shall sort the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) ascending by card number.",
            "rules": ["r-sort"]}
PRINT_REQS = [{"code": "REQ-F-006", "text": "The system shall write one statement per card.", "rules": ["r-one"]},
              {"code": "REQ-F-007", "text": "The system shall list the card's transactions on its statement.", "rules": ["r-list"]}]
NEED = "Each card's statement lists only that card's transactions, in transaction order."


def data():
    return {"capabilities": [
        {"key": SORT, "requirements": [SORT_REQ], "needs_criteria": [], "technical_rules": []},
        {"key": PRINT, "requirements": PRINT_REQS, "needs_criteria": [], "technical_rules": []}]}


def answer(sort=None, printing=None):
    return {"capabilities": [
        {"key": SORT, "summary": "Sorts.", "acceptance": [], "design_notes": [], "folds_into": PRINT,
         "needs": [{"text": NEED, "requirements": ["REQ-F-001"]}], **(sort or {})},
        {"key": PRINT, "summary": "Statements.", "acceptance": [], "design_notes": [],
         "needs": [{"text": "Every card gets a statement listing its transactions.", "requirements": ["REQ-F-006", "REQ-F-007"]}], **(printing or {})}]}


def spec(key, reqs, number):
    return {"key": key, "number": number, "title": key, "requirements": [{**q, "class": "business rule"} for q in reqs], "acceptance": [],
            "needs_criteria": [], "technical_rules": [], "screen_titles": [], "tables": [], "screens": [], "contracts": [], "journeys": [],
            "questions": [], "rules": [], "touches": []}


class AnswerChecksTest(unittest.TestCase):
    def test_a_good_answer_passes(self):
        self.assertEqual(specs.problems(answer(), data()), [])
        self.assertIn("needs", specs.SCHEMA["properties"]["capabilities"]["items"]["required"])
        self.assertIn('"folds_into"', specs.PROMPT)
        self.assertEqual(specs.METHOD, "specs-2")  # a saved answer has no needs: the next round writes them

    def test_every_requirement_is_restated_and_every_citation_is_its_own(self):
        cases = {
            "left out": ({"needs": [{"text": "Statements.", "requirements": ["REQ-F-006"]}]}, f"{PRINT}: requirement REQ-F-007 is named by no business need"),
            "another's": ({"needs": [{"text": "x", "requirements": ["REQ-F-006", "REQ-F-007", "REQ-F-001"]}]},
                          f"{PRINT}: business need 1 must name one or more of this capability's requirements (not REQ-F-001)"),
            "empty": ({"needs": [{"text": " ", "requirements": ["REQ-F-006", "REQ-F-007"]}]}, f"{PRINT}: business need 1 is empty"),
            "none": ({"needs": []}, f"{PRINT}: requirement REQ-F-006 is named by no business need"),
        }
        for name, (printing, expected) in cases.items():
            self.assertIn(expected, specs.problems(answer(printing=printing), data()), name)

    def test_a_fold_is_into_another_listed_capability_that_is_built(self):
        self.assertIn(f'{SORT}: folds into "{SORT}", which is not another capability listed here',
                      specs.problems(answer(sort={"folds_into": SORT}), data()))
        self.assertIn(f'{SORT}: folds into "rec/other#9", which is not another capability listed here',
                      specs.problems(answer(sort={"folds_into": "rec/other#9"}), data()))
        chain = specs.problems(answer(printing={"folds_into": SORT}), data())
        self.assertTrue(any("which itself folds into" in p for p in chain), chain)


class SpecificationTest(unittest.TestCase):
    def finished(self):
        written = {a["key"]: a for a in answer()["capabilities"]}
        done = [specs.finish(spec(SORT, [SORT_REQ], 1), written[SORT]), specs.finish(spec(PRINT, PRINT_REQS, 3), written[PRINT])]
        specs.fold(done)
        return done

    def test_needs_cite_requirements_and_their_rules_and_the_fold_is_recorded(self):
        sort, printing = self.finished()
        self.assertEqual(sort["needs"], [{"id": "N-01", "text": NEED, "requirements": ["REQ-F-001"], "rules": ["r-sort"]}])
        self.assertEqual(printing["needs"][0]["rules"], ["r-one", "r-list"])
        self.assertEqual([q["needs"] for q in printing["requirements"]], [["N-01"], ["N-01"]])
        self.assertEqual((sort["folds_into"], sort["folded_in"], printing["folds_into"], printing["folded_in"]), (PRINT, [], "", [SORT]))
        found = specs.check(printing, {"requirements": PRINT_REQS}, {"r-one": {}, "r-list": {}}, set(), {})
        self.assertEqual([p for p in found if "business need" in p], [])  # (no criteria in this made-up case)

    def test_the_check_finds_a_requirement_in_no_need(self):
        _, printing = self.finished()
        printing["needs"][0]["requirements"] = ["REQ-F-006"]
        found = specs.check(printing, {"requirements": PRINT_REQS}, {"r-one": {}, "r-list": {}}, set(), {})
        self.assertIn(f"{PRINT}: REQ-F-007 is in no business need", found)

    def test_a_fold_into_a_capability_that_is_not_built_is_dropped(self):
        a = specs.finish(spec("a", [SORT_REQ], 1), {"folds_into": "b"})
        b = specs.finish(spec("b", PRINT_REQS, 2), {"folds_into": "c"})
        c = specs.finish(spec("c", PRINT_REQS, 3), {"folds_into": "nowhere"})
        specs.fold([a, b, c])
        # c folds into nothing known, so it is built; b folds into c; a's target b folds itself, so a is built on its own
        self.assertEqual([x["folds_into"] for x in (a, b, c)], ["", "c", ""])

    def test_the_folds_kept_do_not_depend_on_the_order(self):  # P4-17 (#543)
        def made():
            return [specs.finish(spec("a", [SORT_REQ], 1), {"folds_into": "b"}), specs.finish(spec("b", PRINT_REQS, 2), {"folds_into": "nowhere"}),
                    specs.finish(spec("c", PRINT_REQS, 3), {"folds_into": "d"}), specs.finish(spec("d", PRINT_REQS, 4), {"folds_into": "c"})]
        for order in (made(), list(reversed(made()))):
            specs.fold(order)
            # b folds into nothing known, so a's fold into b stands; c and d fold into each other, so neither does
            self.assertEqual({x["key"]: x["folds_into"] for x in order}, {"a": "b", "b": "", "c": "", "d": ""})

    def test_an_answer_with_no_needs_keeps_the_old_wording(self):
        done = specs.finish(spec(PRINT, PRINT_REQS, 3), {"summary": "s"})
        self.assertEqual((done["needs"], done["folds_into"]), ([], ""))


class PackageTest(unittest.TestCase):
    def labelled(self):
        written = {a["key"]: a for a in answer()["capabilities"]}
        done = []
        for key, reqs, n in ((SORT, [SORT_REQ], 1), (PRINT, PRINT_REQS, 3)):
            s = specs.finish(spec(key, reqs, n), written[key])
            done.append({**s, "function": "rec/stmt", "function_name": "Statements", "domain": "Accounts", "status": "draft", "signed_off": [],
                         "runs_as": "scheduled job", "risk": "", "story": "As a team, I want statements.", "summary": s["summary"]})
        specs.fold(done)
        registry = package.ids(done, {})
        return [package.label(s, registry) for s in done]

    def test_the_business_need_comes_first_and_the_legacy_wording_as_built_today(self):
        sort, printing = self.labelled()
        named = {s["key"]: f"{s['id']} {s['title']}" for s in (sort, printing)}
        sort = {**sort, "fold_target": named[PRINT], "folds_in_ids": []}
        printing = {**printing, "fold_target": "", "folds_in_ids": [named[SORT]]}
        text = package.requirements_md(sort)
        self.assertLess(text.index("## Business needs"), text.index("## Requirements"))
        self.assertIn(f"**{sort['id']}-N-01**: {NEED} (restates {sort['id'][:-4]}-REQ-F-001)", text)
        self.assertLess(text.index("**Business need (" + sort["id"] + "-N-01):** " + NEED), text.index("**As built today:** The system shall sort"))
        self.assertIn(f"**Built as part of {named[PRINT]}.**", text)
        self.assertIn(f"**Also builds {named[SORT]}**", package.requirements_md(printing))
        kit = package.speckit_spec(sort)
        self.assertIn(f"{NEED} *As built today:* The system shall sort", kit)
        self.assertLess(kit.index(f"**{sort['id']}-N-01**"), kit.index("### Functional requirements"))

    def test_the_manifest_and_changes_carry_the_needs_and_the_fold(self):
        sort, printing = self.labelled()
        named = {s["key"]: f"{s['id']} {s['title']}" for s in (sort, printing)}
        ts = {sort["id"]: [], printing["id"]: []}
        before = package.manifest([{**sort, "needs": [], "need_ids": {}}], ts, None)
        now = package.manifest([{**sort, "fold_target": named[PRINT]}], ts, None)
        self.assertEqual(list(now["capabilities"][sort["id"]]["needs"]), [f"{sort['id']}-N-01"])
        text = package.changes({**before, "version": 1}, now, 2)
        self.assertIn(f"now built as part of {named[PRINT]}", text)
        self.assertIn(f"business needs added: {sort['id']}-N-01", text)

    def test_a_folded_capabilitys_tasks_are_built_inside_the_one_it_serves(self):  # P4-17 (#543)
        sort, printing = self.labelled()
        named = {s["key"]: f"{s['id']} {s['title']}" for s in (sort, printing)}
        folded = package.tasks({**sort, "fold_target": named[PRINT], "contracts": [], "screens": [], "touches": []})
        self.assertTrue(folded)
        for t in folded:
            self.assertTrue(t["title"].startswith(f"Within {named[PRINT]}: "), t["title"])
            self.assertIn("not as a step of its own", t["details"][0])
            self.assertTrue(t["id"].startswith(sort["id"]))  # the IDs stay
        own = package.tasks({**printing, "fold_target": "", "contracts": [], "screens": [], "touches": []})
        self.assertFalse(any(t["title"].startswith("Within") for t in own))

    def test_the_design_page_shows_the_need_first(self):
        sort, printing = self.labelled()
        drawn = designpage.capability(sort, {})
        self.assertLess(drawn.index(NEED.replace("'", "&#x27;")), drawn.index("As built today: The system shall sort"))
        self.assertIn(f"Built as part of {PRINT}", drawn)
        self.assertIn(f"Also builds</b> {SORT}", designpage.capability(printing, {}))


if __name__ == "__main__":
    unittest.main()
