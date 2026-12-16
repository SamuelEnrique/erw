"""Chain 910 (session 23194): the day a spot price peaked, or was lowest, leads when it is asked (the seventeenth thirty's se03, "On which
day of 2024 did Henry Hub's daily spot price peak, and at what level?", given the year's mean with the peak at the end).

On session 23179's MADE-UP eia_fuel_spot_prices: Henry Hub at USD 2.00 every weekday of the first quarter of 2020 (65 trading days) but USD
5.00 on Friday 14 February. So the peak is 2020-02-14 at 5.00, and the lowest 2.00 on 2020-01-01 (a tie: the earliest day). No warehouse
table, no network, no model.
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
from test_session23179_research_spot_one_day_move import write  # noqa: E402


class PeakDay(unittest.TestCase):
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

    def test_the_peak_leads(self):
        card = self.ask("On which day of the first quarter of 2020 did Henry Hub's spot price peak, and at what level?")
        self.assertEqual(card.get("id"), "spot_price_day", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas peaked over the 65 trading days of the first quarter of 2020 on 2020-02-14, "
                                                    "at USD 5.00 per MMBtu; its lowest USD 2.00 on 2020-01-01; it averaged USD 2.05 per MMBtu, down 31.8% from USD 3.00"),
                        card["subtitle"])

    def test_the_lowest_leads_when_asked_alone(self):
        sub = self.ask("When was Henry Hub's spot price lowest in the first quarter of 2020?")["subtitle"]
        self.assertTrue(sub.startswith("Henry Hub natural gas was at its lowest over the 65 trading days of the first quarter of 2020 on 2020-01-01, "
                                       "USD 2.00 per MMBtu; its highest USD 5.00 on 2020-02-14"), sub)

    def test_a_mean_and_a_move_keep_their_sentence(self):
        self.assertTrue(self.ask("What did Henry Hub average in the first quarter of 2020?")["subtitle"].startswith("Henry Hub natural gas averaged"))
        sub = self.ask("What was the largest one-day move in the Henry Hub spot price during the first quarter of 2020, and on which day did it come?")["subtitle"]
        self.assertTrue(sub.startswith("Henry Hub natural gas's largest one-day move"), sub)


if __name__ == "__main__":
    unittest.main()
