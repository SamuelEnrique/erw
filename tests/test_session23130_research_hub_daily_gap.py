"""Chain 910 (session 23130): a CAISO hub's daily gap between its dearest and cheapest day-ahead hours (the thirteenth thirty's od02,
"Across 2025, what was the average gap between the dearest and the cheapest day-ahead hour of each day at SP15?", given no answer), the N
dearest and N cheapest when a number is named, and "the last twelve months" refused by name (the third twenty's k13 was read as the latest
past year without saying so).

On session 23039's MADE-UP table (SP15, local standard time: 2018 at 20 outside the summer; in the summer 50, but -5 in the hour beginning
12:00 of every day and 0 at 13:00 of 1 June; 2017 at 10 with the first 60 hours of July lacking). 2018: 92 summer days with a gap of 55,
273 with 0; with four hours, 13.75 on a summer day, (100 - 95/4) on 1 June... see each test. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23039_research_hub_summer import write  # noqa: E402


class DailyGap(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_od02_wording(self):
        card = self.ask("Across 2018, what was the average gap between the dearest and the cheapest day-ahead hour of each day at SP15?")
        self.assertEqual(card.get("id"), "hub_price_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["gap_days"], n["gap_days_short"], n["gap_max_day"], n["gap_min_day"]), (365, 0, "2018-06-01", "2018-01-01"))
        self.assertAlmostEqual(n["gap_mean_usd"], 92 * 55 / 365, places=5)
        self.assertTrue(card["subtitle"].startswith("Across 2018, the gap between the dearest and the cheapest day-ahead hour of each day at CAISO's "
                                                    "SP15 hub averaged USD 13.86 per MWh over the 365 days whose 24 hours are all held; it was widest "
                                                    "on 1 June, USD 55.00, and narrowest on 1 January, USD 0.00. In 2018,"), card["subtitle"])

    def test_four_hours_at_each_end(self):
        n = self.ask("In 2018, what was the average daily gap between the four dearest and the four cheapest day-ahead hours at CAISO's SP15 "
                     "hub?")["numbers"]
        self.assertEqual((n["gap_hours"], n["gap_max_day"]), (4, "2018-06-01"))
        self.assertAlmostEqual(n["gap_max_usd"], 50 - 95 / 4)
        self.assertAlmostEqual(n["gap_mean_usd"], (91 * (50 - 145 / 4) + (50 - 95 / 4)) / 365, places=5)

    def test_a_day_short_of_hours_is_left_out(self):
        n = self.ask("What was the average daily range of the day-ahead price at CAISO's SP15 hub in 2017?")["numbers"]
        self.assertEqual((n["gap_days"], n["gap_days_short"]), (362, 1))

    def test_k13_the_last_twelve_months_is_refused_by_name(self):
        card = self.ask("Over the last twelve months, what was the average daily gap between the four dearest and the four cheapest day-ahead "
                        "hours at CAISO's SP15 hub?")
        self.assertIn("the question asks for the last twelve months; this answer reads a calendar year named", card.get("refusal") or "")

    def test_the_year_alone_is_as_before(self):
        n = self.ask("What was the day-ahead price at CAISO's SP15 hub over 2018: its highest and lowest hour, its hours below zero, and its "
                     "mean?")["numbers"]
        self.assertNotIn("gap_days", n)


if __name__ == "__main__":
    unittest.main()
