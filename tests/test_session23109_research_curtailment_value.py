"""Chain 910 (session 23109): CAISO's curtailed wind and solar valued at the day-ahead price of each hour it was curtailed (the twelfth
thirty's nd02, "How much wind and solar did CAISO curtail in 2025, and what was that energy worth at the day-ahead price in the hours it was
curtailed?", refused by name by the curtailment-hours price answer).

Pinned on test 23029's MADE-UP tables (every figure invented), the year 2021 on Pacific standard time: each day 20 MWh of solar in the hour
from 12:00 and 10 in the hour from 13:00, priced SP15 10 and NP15 20 (mean 15); on the first ten days of each month 1 MWh of wind in the
hour from 02:00, priced 50 and 70 (mean 60). NP15 lacks the first ten hours of 2021, so the wind hour of 1 January lacks a price and is
left out (1 MWh of 11,070, under 1 percent). By hand: 10,950 MWh x 15 + 119 x 60 = USD 171,390 over 11,069 MWh in 849 hours; at SP15
alone, which lacks no hour, 10,950 x 10 + 120 x 50 = USD 115,500. The real-time price, SPP, and a threshold are refused by name; the
price of the curtailment hours stays with the curtailment-hours price answer. No warehouse table, no network and no model.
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
from test_session23029_research_curtailment_hours_price_co2 import tables  # noqa: E402


class TheValue(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_nd02_and_another_wording(self):
        for q in ("How much wind and solar did CAISO curtail in 2021, and what was that energy worth at the day-ahead price in the hours it was curtailed?",
                  "What was the value of the wind and solar CAISO curtailed in 2021, in dollars?"):
            card = self.ask(q)
            self.assertEqual(card.get("id"), "curtailment_value", card.get("refusal"))
            self.assertTrue(card["reproduced"]["python_all_matched"], q)
            n = card["numbers"]
            self.assertEqual((n["hours"], round(n["mwh"], 6), round(n["value_usd"], 6), n["mwh_below_zero"]), (849, 11069.0, 171390.0, 0.0), q)
            self.assertTrue(card["subtitle"].startswith("CAISO curtailed 11,069 MWh of wind and solar in 2021 in the 849 clock hours compared; valued "
                                                        "at the day-ahead price of each hour it was curtailed (the plain mean of CAISO's SP15 and NP15 "
                                                        "hubs), that energy was worth USD 171,390, USD 15.48 per MWh curtailed"), card["subtitle"])
            self.assertIn("1 curtailment hour lacked a price and is left out (1 of the 11,070 MWh)", card["why"])

    def test_one_hub_named(self):
        card = self.ask("What was the wind and solar CAISO curtailed in 2021 worth at SP15's day-ahead price?")
        self.assertEqual(card.get("id"), "curtailment_value", card.get("refusal"))
        self.assertEqual((card["numbers"]["hours"], round(card["numbers"]["value_usd"], 6)), (850, 115500.0))

    def test_refused_by_name(self):
        for q, why in (("What was the value of CAISO's curtailed wind and solar in 2021 at the real-time price?", "real-time price"),
                       ("What was the wind SPP curtailed in 2021 worth?", "SPP's curtailment is held by day"),
                       ("What was CAISO's curtailment above 100 MWh in 2021 worth?", "names a threshold")):
            card = self.ask(q)
            self.assertIn(why, card.get("refusal") or "", q)

    def test_the_price_of_the_hours_stays_with_its_answer(self):
        card = self.ask("In the hours CAISO curtailed wind or solar in 2021, what was the average day-ahead price at SP15?")
        self.assertEqual(card.get("id"), "curtailment_hours_price_co2", card.get("refusal"))


if __name__ == "__main__":
    unittest.main()
