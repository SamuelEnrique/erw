"""Session 23086 (chain 910): "in which one" of the years curtailed the most or the least (the tenth thirty's la02), and "the last five whole
years" read as a span.

"Over the last five whole years, in which one did CAISO curtail the least wind?" was given no answer: the curtailment years answer
(q_curtailment_years, session 23078) reads the last N whole years and the least, but its third word group had no "which one". It has now.
"Over the last five whole years, how much wind did CAISO curtail in total?" was given 2025's figure by the yearly answer: the engine's
check of a span ("over the last five years") did not allow "whole" between the number and "years". It does now, so an answer that reads
one year refuses the span by name.

On test 23078's made-up table (SPP wind: 2021 2,400 MWh, 2024 10,800, 2025 9,600; CAISO wind 1,200 MWh a year); no table of the warehouse,
no network and no model.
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
from test_session23078_research_curtailment_years import write_table  # noqa: E402

LA02 = "Over the last five whole years, in which one did CAISO curtail the least wind?"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class ThePick(unittest.TestCase):
    def test_which_one_of_the_years(self):
        for q in (LA02, "Of the last three whole years, which one saw SPP curtail the most wind and solar?",
                  "From 2021 to 2025, which of those years did CAISO curtail the most solar?"):
            self.assertEqual(pick(q)[0], "curtailment_years", q)

    def test_a_total_over_the_last_whole_years_is_a_span(self):
        for q in ("Over the last five whole years, how much wind did CAISO curtail in total?",
                  "How much solar did the Southwest Power Pool curtail over the last three full years?"):
            name, why = pick(q)
            self.assertIsNone(name, q)
            self.assertEqual(why[0], "period", q)

    def test_one_year_stays_with_the_yearly_answer(self):
        self.assertEqual(pick("How much wind did the Southwest Power Pool curtail in 2024?")[0], "curtailment_year")


class TheCard(unittest.TestCase):
    def test_the_least_of_the_last_five_whole_years(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            write_table(d)
            card = engine.answer(LA02.replace("CAISO", "the Southwest Power Pool"), in_dir=d, out_dir=out, checks=True, log=lambda *_: None)
        self.assertEqual(card["id"], "curtailment_years")
        self.assertTrue(card["subtitle"].startswith("Of the whole years 2021 to 2025, the Southwest Power Pool curtailed the least wind in 2021: "
                                                    "2,400 MWh; the most in 2024, 10,800 MWh"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])


if __name__ == "__main__":
    unittest.main()
