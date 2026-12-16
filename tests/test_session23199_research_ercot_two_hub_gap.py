"""Chain 910 (session 23199): how far one ERCOT hub's price sat above or below another's on average, hour by hour (the seventeenth thirty's
se01, "Through June, July and August of 2025, how far did ERCOT North's day-ahead price sit above or below South's on average?", refused for
naming two hubs).

On session 23168's MADE-UP ercot_all_hub_prices_history (July 2019 and 1 August, Central prevailing time): Houston 50 in the hours beginning
17:00 to 19:00 and 30 in every other hour, West 25 in every hour, real-time the same in each 15-minute interval. So over July 2019 Houston sat
on average 7.50 above West (32.50 against 25.00) in all 744 hours, its widest lead 25.00 in the hour beginning 2019-07-01 17:00 Central; West
sat 7.50 below Houston. No warehouse table, no network, no model.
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
from test_session23168_research_ercot_two_hubs import write  # noqa: E402


class TwoHubGap(unittest.TestCase):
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

    def test_above_on_average(self):
        card = self.ask("In July 2019, how far did ERCOT Houston's day-ahead price sit above or below West's on average?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["paired"], n["gap_mean_usd"], n["hub_a_mean_usd"], n["hub_b_mean_usd"], n["above_zero"], n["below_zero"]),
                         (744, 7.5, 32.5, 25.0, 744, 0))
        self.assertEqual(card["subtitle"], "Over July 2019, ERCOT's day-ahead price at the Houston hub sat on average USD 7.50 per MWh above the West "
                                           "hub's (USD 32.50 against USD 25.00, over the 744 hours both hubs hold); the Houston hub was above in 744 "
                                           "hours and below in 0, its widest lead USD 25.00 (hour beginning 2019-07-01 17:00 Central)")

    def test_below_and_real_time(self):
        sub = self.ask("In July 2019, how far did ERCOT West's day-ahead price sit above or below Houston's on average?")["subtitle"]
        self.assertTrue(sub.startswith("Over July 2019, ERCOT's day-ahead price at the West hub sat on average USD 7.50 per MWh below the Houston "
                                       "hub's (USD 25.00 against USD 32.50"), sub)
        self.assertTrue(sub.endswith("its widest shortfall USD 25.00 (hour beginning 2019-07-01 17:00 Central)"), sub)
        n = self.ask("In July 2019, how far did the real-time price at ERCOT's Houston hub sit above or below the West hub's?")["numbers"]
        self.assertEqual((n["paired"], n["gap_mean_usd"]), (2976, 7.5))

    def test_no_market_named_and_a_margin_kept(self):
        sub = self.ask("In July 2019, how far apart were ERCOT's Houston and West hub prices on average?")["subtitle"]
        self.assertTrue(sub.endswith("; the question names no market, so day-ahead is read"), sub)
        sub = self.ask("In July 2019, in how many hours did the day-ahead price at ERCOT's Houston hub exceed the West hub's by more than $20/MWh?")["subtitle"]
        self.assertTrue(sub.startswith("In July 2019, ERCOT's day-ahead price at the Houston hub was more than $20 per MWh above"), sub)


if __name__ == "__main__":
    unittest.main()
