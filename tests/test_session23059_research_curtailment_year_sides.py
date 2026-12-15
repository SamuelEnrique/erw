"""Chain 910 (session 23059): one year of curtailment set against another (the seventh thirty's ia07, "How much wind did the Southwest
Power Pool curtail in 2024, against 2025?", refused as more than one year). The yearly curtailment answer and the days answer read one
year at a time and now say YEAR_SIDES, so the engine asks once a year and gives one card. The split only: no table, no model.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_curtailment_days as days  # noqa: E402
import q_curtailment_year as year  # noqa: E402


class TheSplit(unittest.TestCase):
    def split(self, question, mod):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            got = engine.sides_named(question, mod)
        return None if got is None else [q for _, q in got]

    def test_one_year_against_another(self):
        self.assertEqual(self.split("How much wind did the Southwest Power Pool curtail in 2024, against 2025?", year),
                         ["How much wind did the Southwest Power Pool curtail in 2024?", "How much wind did the Southwest Power Pool curtail in 2025?"])
        self.assertEqual(self.split("How much wind and solar did CAISO curtail in 2025, against 2024?", year),
                         ["How much wind and solar did CAISO curtail in 2025?", "How much wind and solar did CAISO curtail in 2024?"])
        got = self.split("On how many days of 2025 did CAISO curtail more than 10,000 MWh of wind and solar, against 2024?", days)
        self.assertEqual(len(got), 2)
        self.assertIn("2024", got[1])

    def test_a_change_from_one_year_to_another(self):
        got = self.split("By how much did CAISO's solar curtailment change from 2023 to 2025?", year)
        self.assertEqual(got, ["By how much did CAISO's solar curtailment change in 2023?", "By how much did CAISO's solar curtailment change in 2025?"])

    def test_what_is_not_split_by_year(self):
        for q in ("How much wind and solar did CAISO curtail from 2021 to 2025?",      # a span with no word of change
                  "How much wind and solar did CAISO curtail in 2025?"):
            self.assertIsNone(self.split(q, year), q)
        # two grids before the comparison word: split by year, and each year side is refused by name for its two grids, as before
        for side in self.split("How many MWh of wind and solar did SPP and CAISO curtail in 2025, against 2024?", year):
            with self.assertRaises(year.NoData) as e:
                year.read_question(side)
            self.assertIn("or more than one", str(e.exception))
        # a grid set against a grid is still the grids' card, not a year card
        self.assertEqual(self.split("How much wind did SPP curtail in 2025, against CAISO?", year),
                         ["How much wind did SPP curtail in 2025?", "How much wind did CAISO curtail in 2025?"])


if __name__ == "__main__":
    unittest.main()
