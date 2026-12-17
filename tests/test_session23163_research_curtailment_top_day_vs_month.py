"""Chain 910 (session 23163): the day of most curtailment set against its month's daily average (the fifteenth thirty's qd02, "Which day of
2025 saw CAISO's largest curtailment of renewables, and how did it compare with that month's daily average?", given the day alone).

On session 23055's MADE-UP tables (written by that test's own function): CAISO in 2024, solar on each day its day of the month times 1,000
MWh, wind 500 MWh on 1 January only. The largest day is 31,000 MWh, first on 31 January; January curtailed 496,500 MWh over 31 days, a daily
average of 16,016.13; the year 5,767,500 MWh over 366 days. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, HERE)
import engine  # noqa: E402
from test_session23055_research_curtailment_days import write_tables  # noqa: E402


class TopDayVsMonth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_tables(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_qd02_wording(self):
        card = self.ask("Which day of 2024 saw CAISO's largest curtailment of renewables, and how did it compare with that month's daily average?")
        self.assertEqual(card.get("id"), "curtailment_days", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["top_day"], n["top_day_mwh"], n["top_month"], n["top_month_days"], n["top_month_mwh"]),
                         ("2024-01-31", 31000.0, "2024-01", 31, 496500.0))
        self.assertAlmostEqual(n["top_month_daily_mean_mwh"], 496500 / 31, places=5)
        self.assertAlmostEqual(n["top_day_vs_month_mean"], 31000 / (496500 / 31), places=5)
        self.assertAlmostEqual(n["period_daily_mean_mwh"], 5767500 / 366, places=5)
        self.assertIn("That was 1.9 times January 2024's daily average of 16,016 MWh; over all of 2024 the daily average was 15,758 MWh",
                      card["subtitle"])

    def test_without_the_comparison_as_before(self):
        n = self.ask("What was CAISO's largest single day of solar curtailment in 2024?")["numbers"]
        self.assertNotIn("top_month_daily_mean_mwh", n)
        self.assertEqual(n["top_day"], "2024-01-31")


if __name__ == "__main__":
    unittest.main()
