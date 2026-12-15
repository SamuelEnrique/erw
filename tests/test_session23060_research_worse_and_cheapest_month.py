"""Chain 910 (session 23060): two of the seventh thirty's questions that no answer took, or the wrong one did.

id03, "Is curtailment in California getting worse year over year?", was picked by no answer: the yearly curtailment answer now takes
"year over year", "worse" and "than the year before" (its figure is a grid's year against the year before). ic04, "Which month of 2025 was
cheapest for a flat 100 MW load at day-ahead prices in CAISO?", went to the answer for the cheapest and dearest grid this year and was
refused for its year: that answer now keeps off a month's words, and the flat-load answer takes a superlative as its measure of cost, and
gives the months by BY_MONTH. The pick only: no table, no model.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_flat_load_dollars_tons as flat  # noqa: E402


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)[0]
    return getattr(got, "NAME", None)


class ThePick(unittest.TestCase):
    def test_worse_year_over_year(self):
        for q in ("Is curtailment in California getting worse year over year?",
                  "Is the Southwest Power Pool's wind curtailment getting worse?",
                  "Did CAISO curtail more solar in 2025 than the year before?"):
            self.assertEqual(pick(q), "curtailment_year", q)
        # where it rose fastest stays the answer that sets the grids against each other
        self.assertEqual(pick("Where is curtailment getting worse fastest?"), "curtailment_rise_grids")

    def test_the_cheapest_month_of_a_flat_load(self):
        for q in ("Which month of 2025 was cheapest for a flat 100 MW load at day-ahead prices in CAISO?",
                  "Which month of 2025 was the dearest for a flat 100 MW load in ERCOT?"):
            self.assertEqual(pick(q), "flat_load_dollars_tons", q)
            self.assertTrue(flat.BY_MONTH.search(q.lower()), q)
        self.assertEqual(pick("For a flat 100 MW load, which grid was cheapest in 2025?"), "flat_load_dollars_tons")

    def test_the_spread_of_grids_this_year_is_as_before(self):
        self.assertEqual(pick("For the same flat load, how far apart are the cheapest and the dearest grid this year?"), "flat_load_spread_grids")


if __name__ == "__main__":
    unittest.main()
