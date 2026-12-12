"""Chain 870, session 17090: row BW74 of window 2 (11 December 2026). The written answer battery_capacity gave Texas's own
sentence to "not operating in Texas", "operating outside Texas" and "operating in West Texas". A word that turns the
question round, or a part of a state, is now refused by name; whole states that begin with such a word are still read."""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
os.environ.setdefault("RESEARCH_GENERAL", "off")

import q_battery_capacity as b  # noqa: E402
from research_common import NoData  # noqa: E402

TAIL = " in the latest month EIA-860M gives?"


class TurnedQuestions(unittest.TestCase):
    def test_refused_by_name(self):
        for q, word in (("How many MW of battery storage were not operating in Texas" + TAIL, '"not"'),
                        ("How many MW of battery storage were operating outside Texas" + TAIL, '"outside"'),
                        ("How many MW of battery storage were operating in West Texas" + TAIL, '"west texas"'),
                        ("How many MW of battery storage were operating in the US excluding California" + TAIL, '"excluding"')):
            with self.assertRaises(NoData) as e:
                b.read_question(q)
            self.assertIn(word, str(e.exception))

    def test_whole_states_still_read(self):
        for q, code in (("How many MW of battery storage were operating in West Virginia" + TAIL, "WV"),
                        ("How many MW of battery storage were operating in North Carolina" + TAIL, "NC"),
                        ("How many MW of battery storage were operating in South Dakota" + TAIL, "SD"),
                        ("How many MW of battery storage were operating in Texas" + TAIL, "TX"),
                        ("How much battery storage does Texas have?", "TX"),
                        ("How many MW of battery storage were operating in the US" + TAIL, "US")):
            self.assertEqual(b.read_question(q), code, q)


if __name__ == "__main__":
    unittest.main()
