"""The replay of recorded AWS Transform conversations (tests/transform/replay.py), as a guard: with Claude's recorded
readings, today's driver must not stop for a person on any message of any recorded run. A message no reading was recorded
for (the fallback did not run) is the only allowed stop, and is listed so it can be read with --live."""
import json
import re
import unittest

from tests.transform import replay
from tests.transform.conversations.extract import OTHER_RUNS, utc


class ReplayTest(unittest.TestCase):
    def test_no_recorded_run_needs_a_person_where_a_reading_exists(self):
        self.assertTrue(replay.names())
        for name in replay.names():
            result = replay.replay(name, live=False)
            stops = [t for t in result.turns if t.now == "person"]
            self.assertEqual(len(stops), len(result.unread), f"{name}: " + "; ".join(f"{t.at} {t.asked}: {t.detail}" for t in stops))

    def test_the_stops_of_5_december_are_answered_now(self):
        first = {t.asked: t for t in replay.replay("carddemo-2026-12-05-a", live=False).turns}
        self.assertEqual(first["2. Resume execution of the next phase?"].now, "sent")  # #584
        self.assertEqual(first["You'll receive updates as each phase completes. Let me know if you need anything else."].now, "noted")  # #585
        second = replay.replay("carddemo-2026-12-05-b", live=False)
        proceed = next(t for t in second.turns if "Choose different business functions" in t.asked)
        self.assertEqual((proceed.then, proceed.now, proceed.detail), ("person", "sent", "Proceed"))  # #587

    def test_reworded_messages_get_the_same_decisions(self):
        """AWS words its chat differently on every run; tests/transform/reword.py rewords the recorded messages and records
        Claude's readings of the new words. Each reworded conversation must get the decisions the recorded one gets."""
        from tests.transform import reword
        files = sorted(reword.REWORDED.glob("*.json"))
        for path in files:
            record = json.loads(path.read_text())
            for k, variant in enumerate(record["variants"], 1):
                result = replay.replay(record["source"], fixture=reword.variant_fixture(record["source"], variant["texts"]),
                                       reader=reword.recorded_reader(variant["readings"]))
                self.assertEqual(reword.differences(record["source"], result), [], f"{path.name}, version {k}")

    def test_the_fixtures_name_no_account_resource_machine_or_time_zone(self):
        from tests.transform import reword
        texts = {name: json.dumps(replay.load(name)) for name in replay.names()}
        texts.update({path.name: path.read_text() for path in sorted(reword.REWORDED.glob("*.json"))})
        for name, text in texts.items():
            for pattern in (r"(?<!\d)\d{12}(?!\d)", r"s3://(?!<bucket>)", r"/Users/", r"arn:aws", r"[+-]\d\d:\d\d\"", r"@[a-z0-9-]+\.[a-z]{2,}"):
                self.assertIsNone(re.search(pattern, text), f"{name}: {pattern}")
            self.assertIsNone(OTHER_RUNS.search(text), name)

    def test_timestamps_become_utc_in_order(self):
        self.assertEqual(utc("2026-12-05 08:52:09.752000-07:00"), "2026-12-05T15:52:09.752Z")
        self.assertEqual(utc("2026-12-05T15:52:09Z"), "2026-12-05T15:52:09.000Z")


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(ReplayTest(n) for n in vars(ReplayTest) if n.startswith("test_"))
