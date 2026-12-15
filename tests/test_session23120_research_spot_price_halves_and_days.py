"""Chain 910 (session 23120): a spot price over a half or a quarter of a year, and the trading days past a level (the thirteenth thirty's
oe04, "What did WTI average in the first half of 2025, against the second half?", and oe02, "On how many trading days of 2025 did Henry Hub
settle above $4 per MMBtu?", each given the whole year's mean).

A half or a quarter is read as a span of its months; two parts named are set the later against the earlier, one part against the same part a
year before. A count of trading days against a level in dollars leads the sentence, for the period and the one it is set against. On test
23012's made-up table (Henry Hub on the 5th and the 20th of each month, 2019 to 2023; WTI on the 5th, 2020 to 2023); no table of the
warehouse, no network and no model.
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
from test_session23012_research_spot_price_years import write_table  # noqa: E402


def ask(question):
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        write_table(d)
        return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class Parts(unittest.TestCase):
    def test_one_half_against_the_same_half_a_year_before(self):
        card = ask("What did Henry Hub average in the first half of 2020, against the first half of 2019?")
        self.assertEqual(card["id"], "spot_price_day", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas averaged USD 4.00 per MMBtu over the 12 trading days of the first half "
                                                    "of 2020, up 100.0% from USD 2.00 in the first half of 2019"), card["subtitle"])

    def test_a_quarter_alone_is_set_against_the_same_months_a_year_before(self):
        card = ask("What was the average Henry Hub price in the third quarter of 2022?")
        self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas averaged USD 1.50 per MMBtu over the 6 trading days of the third "
                                                    "quarter of 2022, up 50.0% from USD 1.00 in July to September 2021"), card["subtitle"])

    def test_two_halves_of_one_year(self):
        card = ask("What did WTI average in the first half of 2023, against the second half?")
        self.assertEqual(card["id"], "spot_price_day", card.get("refusal"))
        self.assertIn("over the 6 trading days of the second half of 2023", card["subtitle"])
        self.assertIn("in the first half of 2023", card["subtitle"])


class DaysPastALevel(unittest.TestCase):
    def test_days_above_lead(self):
        card = ask("On how many trading days of 2020 did Henry Hub settle above $4 per MMBtu?")
        self.assertEqual(card["id"], "spot_price_day", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas settled above USD 4.00 per MMBtu on 12 of the 24 trading days of 2020, "
                                                    "against 0 of 24 in 2019; it averaged USD 4.00"), card["subtitle"])

    def test_days_below(self):
        card = ask("How many trading days of 2023 did WTI close below $52.50?")
        self.assertTrue(card["subtitle"].startswith("WTI crude at Cushing settled below USD 52.50 per barrel on 0 of the 12 trading days of 2023, "
                                                    "against 12 of 12 in 2022"), card["subtitle"])

    def test_a_mean_without_a_count_is_as_before(self):
        card = ask("What was the mean spot price of Henry Hub natural gas over 2020?")
        self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas averaged USD 4.00 per MMBtu over the 24 trading days of 2020"),
                        card["subtitle"])


if __name__ == "__main__":
    unittest.main()
