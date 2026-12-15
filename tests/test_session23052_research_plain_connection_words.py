"""Session 23052 (chain 910): a developer's plain words for a connection wait reach the answers, and a count of hours a day is refused by name.

Two finds of the sixth thirty's second asking. "How many more months did wind projects take from request to operation in the Southwest
Power Pool than in ERCOT?" and "how long did wind projects wait to connect" reached no answer, though three answers read Berkeley Lab's
durations: their first word group asked for "interconnect" or "queue", and the one-grid answer kept every "how many" out. And "a load
that ran 12 hours a day" was taken by no answer and refused with no name.

Only the pick and one refusal that is raised before any table is read: no table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_flat_load_dollars_tons as flat  # noqa: E402
from research_common import NoData  # noqa: E402

PICKED = (
    ("How many more months did wind projects take from request to operation in the Southwest Power Pool than in ERCOT?", "interconnection_time_grids"),
    ("How long did wind projects wait to connect in SPP, against ERCOT?", "interconnection_time_grids"),
    ("How much longer is the wait to connect in CAISO than in ERCOT?", "interconnection_time_grids"),
    ("How many months did wind projects take from request to operation in the Southwest Power Pool?", "interconnection_time"),
    ("How many years does a solar project wait for interconnection in CAISO?", "interconnection_time"),
    ("How long does it take to connect a solar project to the grid in ERCOT?", "interconnection_time"),
    ("What is the connection wait for a battery project in CAISO?", "interconnection_time"),
    ("In which states did projects wait longest to connect?", "interconnection_time_states"),
    ("How long did projects take from request to operation in Kansas?", "interconnection_time_states"),
    # as before this session
    ("How long did projects take from interconnection request to commercial operation in ERCOT?", "interconnection_time"),
    ("How long did solar projects take from interconnection request to operation in ERCOT against CAISO?", "interconnection_time_grids"),
)
# a load's wait is another answer's: the three answers that read generation projects do not take it
LOADS = ("How long do large loads wait in the interconnection queue in ERCOT?", "How long did a data center wait to connect in ERCOT?",
         "What waits for a grid connection do public filings state for large loads in ERCOT?",
         "How long does a 300 MW data center wait for a grid connection in Texas?")
# a count of projects, and a cost, are not a duration
NOT_TAKEN = ("How many projects are waiting to connect in SPP?", "How many wind projects are in the interconnection queue in ERCOT for years?",
             "What does a grid connection cost in ERCOT?")
HOURS = ("What would a 100 MW load that ran 12 hours a day have paid for day-ahead energy in ERCOT in 2025?",
         "What would a 100 MW load that ran 8 hours a day have paid for day-ahead energy in ERCOT in 2025?",
         "What would a 50 MW data center that operates 16 hours per day have paid for day-ahead energy in CAISO in 2025?")


class ThePick(unittest.TestCase):
    def pick(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.pick(question)

    def test_plain_words_for_the_wait_reach_the_three_answers(self):
        for q, name in PICKED:
            mod, why = self.pick(q)
            self.assertIsNotNone(mod, (q, why))
            self.assertEqual(mod.NAME, name, q)

    def test_a_loads_wait_stays_with_its_own_answer(self):
        for q in LOADS:
            mod, why = self.pick(q)
            self.assertIsNotNone(mod, (q, why))
            self.assertEqual(mod.NAME, "large_load_waits_stated", q)

    def test_a_count_or_a_cost_is_not_given_a_duration(self):
        for q in NOT_TAKEN:
            mod, why = self.pick(q)
            self.assertFalse(mod is not None and mod.NAME.startswith("interconnection_time"), (q, mod and mod.NAME))

    def test_hours_a_day_come_to_the_load_answer(self):
        for q in HOURS + ("What would a 100 MW load running 24 hours a day have paid for day-ahead energy in ERCOT in 2025?",
                          "What would a 100 MW load that ran 8 hours a day from 9 a.m. to 5 p.m. have paid for day-ahead energy in ERCOT in 2025?"):
            mod, why = self.pick(q)
            self.assertIsNotNone(mod, (q, why))
            self.assertEqual(mod.NAME, "flat_load_dollars_tons", q)


class TheRefusal(unittest.TestCase):
    def test_hours_a_day_with_no_two_clock_hours_are_refused_by_name(self):
        with tempfile.TemporaryDirectory() as empty:
            for q in HOURS:
                with self.assertRaises(NoData) as e:
                    flat.compute(empty, q)
                self.assertIn("names no two clock hours", str(e.exception), q)

    def test_all_24_hours_a_day_is_a_flat_load(self):
        w = " what would a 100 mw load running 24 hours a day have paid "
        self.assertTrue(any(k in w for k in flat.FLAT_WORDS))
        self.assertFalse(any(k in " a load that ran 12 hours a day " for k in flat.FLAT_WORDS))


if __name__ == "__main__":
    unittest.main()
