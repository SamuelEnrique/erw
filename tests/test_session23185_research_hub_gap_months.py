"""Chain 910 (session 23185): the hubs' mean daily gap in a month named, or two set against each other (the sixteenth thirty's ra03, "At ERCOT's
Houston hub, what was the average gap between the day's highest and lowest day-ahead hour in August 2025, against February 2025?", refused for
naming a month).

On session 23064's MADE-UP ercot_all_hub_prices_history (its writer is imported): day-ahead prices over 2024, each hub's price its multiplier
times the hour of the Central day (North 1, Houston 2, South 3, West 4), so the daily gap between the dearest and the cheapest hour is 23,
46, 69 and 92 in every month. So Houston is USD 46 in August 2024 (31 days) and in February 2024 (29 days), level, and West widest in each.
No warehouse table, no network, no model.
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
from test_session23064_research_spread_day_ahead import write_table  # noqa: E402


class GapMonths(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_ra03_wording(self):
        card = self.ask("At ERCOT's Houston hub, what was the average gap between the day's highest and lowest day-ahead hour in August 2024, "
                        "against February 2024?")
        self.assertEqual(card.get("id"), "battery_spread_hubs", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["houston_m1_gap_usd_mwh"], n["houston_m1_days"], n["houston_m2_gap_usd_mwh"], n["houston_m2_days"],
                          n["houston_m1_less_m2_usd_mwh"], n["west_m1_gap_usd_mwh"]), (46.0, 31, 46.0, 29, 0.0, 92.0))
        self.assertEqual(card["subtitle"], "The average daily gap between the dearest and the cheapest day-ahead hour at ERCOT's Houston hub was USD "
                                           "46.00 per MWh in August 2024 and USD 46.00 in February 2024, level; of the four hubs West was widest in "
                                           "each (USD 92.00, USD 92.00)")

    def test_one_month_and_the_year(self):
        card = self.ask("At ERCOT's Houston hub, what was the average gap between the day's highest and lowest day-ahead hour in August 2024?")
        self.assertTrue(card["subtitle"].endswith("of the four hubs West was widest (USD 92.00)"), card["subtitle"])
        n = self.ask("In 2024, which ERCOT hub had the widest average daily gap between its four dearest and four cheapest day-ahead hours?")["numbers"]
        self.assertEqual(n["widest_hub"], "West")

    def test_a_month_without_its_year_is_refused(self):
        card = self.ask("At ERCOT's Houston hub, what was the average gap between the day's highest and lowest day-ahead hour in August?")
        self.assertIn("names August without its year", card.get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
