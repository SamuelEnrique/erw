"""Session 23077 (chain 910): "how much cheaper" in the hours CAISO curtailed, the gap said in the card.

The ninth thirty's kc05, "How much cheaper was CAISO's day-ahead power in the hours it curtailed solar in 2025 than in the other hours?",
met no answer: it names no price, cost or CO2 word, and the curtailment-hours answer (q_curtailment_hours_price_co2) needs one. Cheaper,
dearer, more expensive and less expensive are now words of the price, and when one is asked the card says the gap of the two means as it
shows them.

On test 23029's made-up tables (2021: the solar curtailment hours priced at 15 USD per MWh, every other hour at 60); no table of the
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
from test_session23029_research_curtailment_hours_price_co2 import tables  # noqa: E402

KC05 = "How much cheaper was CAISO's day-ahead power in the hours it curtailed solar in 2025 than in the other hours?"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class ThePick(unittest.TestCase):
    def test_cheaper_and_dearer_come_to_the_curtailment_hours_answer(self):
        for q in (KC05, "Was power more expensive in CAISO when it curtailed wind in 2024, compared with the other hours?",
                  "Was CAISO's day-ahead power dearer or cheaper in the hours it curtailed solar in 2025?"):
            self.assertEqual(pick(q)[0], "curtailment_hours_price_co2", q)

    def test_other_questions_stay(self):
        self.assertEqual(pick("In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours?")[0],
                         "caiso_curtailment_hours")
        self.assertNotEqual(pick("Is solar power cheaper in CAISO than in ERCOT?")[0], "curtailment_hours_price_co2")


class TheCard(unittest.TestCase):
    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            tables(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_gap_is_said_when_cheaper_is_asked(self):
        card = self.ask(KC05.replace("2025", "2021"))
        self.assertEqual(card["id"], "curtailment_hours_price_co2")
        self.assertIn("the day-ahead price averaged USD 15.00 per MWh, against USD 60.00 in the other hours: USD 45.00 per MWh cheaper in the "
                      "curtailment hours", card["subtitle"])
        self.assertNotIn("CO2 rate", card["subtitle"])      # the price alone was asked
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_no_gap_when_it_is_not_asked(self):
        card = self.ask("What was the day-ahead price in the hours when CAISO curtailed solar in 2021?")
        self.assertIn("against USD 60.00 in the other hours", card["subtitle"])
        self.assertNotIn("cheaper in the curtailment hours", card["subtitle"])


if __name__ == "__main__":
    unittest.main()
