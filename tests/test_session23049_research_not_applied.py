"""Session 23049 (chain 910): an answer's own list of conditions it does not apply (NOT_APPLIED), read by the engine's pick.

The flat-load answer (session 23040) and the CO2 rate answer (session 23041) refuse a part of the day named by a word ("solar hours").
Their tests passed only where the engine's own list of conditions held those words, and a branch may hold that list in an older form:
there the question was picked and given the whole period. The two answers now name the nine words themselves, and the engine refuses
them in the same words as its own list. The tests below empty the engine's list, as an older engine would have it.
"""
import os
import re
import sys
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_flat_load_dollars_tons as flat  # noqa: E402
import q_grid_co2_rate as rate  # noqa: E402

NEVER = re.compile(r"(?!x)x")      # matches nothing: the engine's list of conditions, emptied
LOAD = "What would a 100 MW load that ran only in {} have paid for day-ahead energy in CAISO in 2025?"
RATE = "How many kilograms of CO2 per MWh did CAISO's grid emit in the {} of 2019?"


class General(unittest.TestCase):
    def setUp(self):
        for p in (mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), mock.patch.object(engine, "CONDITION", NEVER)):
            p.start()
            self.addCleanup(p.stop)


class TheNineWords(General):
    def test_each_is_refused_for_both_answers_with_the_word_named(self):
        self.assertEqual(len(flat.PART_OF_DAY), 9)
        self.assertEqual(rate.NOT_APPLIED, flat.PART_OF_DAY)
        for word in flat.PART_OF_DAY:
            for template, mod in ((LOAD, flat), (RATE, rate)):
                question = template.format(word)
                got, why = engine.pick(question)
                self.assertIsNone(got, question)
                self.assertEqual(why[0], "measure", (question, why))
                self.assertEqual(why[1], [mod.ASKS, f"a condition the answer does not apply ({word})"], question)

    def test_the_refusal_card_names_the_word(self):
        card = engine.answer(LOAD.format("solar hours"), checks=False, log=lambda *_: None)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("solar hours", str(card["refusal"]))


class WhatIsStillPicked(General):
    def test_two_clock_hours_the_hours_of_the_day_and_the_plain_questions(self):
        for question, mod in (
                ("What would a 100 MW load that ran only from 10 a.m. to 4 p.m. have paid for day-ahead energy in CAISO in 2025?", flat),
                ("What did a flat 100 MW load pay for day-ahead energy in ERCOT in 2025?", flat),
                ("On an average day in CAISO in 2025, how many kilograms of CO2 per MWh separated the cleanest hour of the day from the dirtiest?", rate),
                ("How many kilograms of CO2 per MWh did CAISO's grid emit in 2019?", rate)):
            self.assertIs(engine.pick(question)[0], mod, question)

    def test_an_answer_without_the_list_is_not_touched(self):
        import q_retail_power as retail
        self.assertFalse(hasattr(retail, "NOT_APPLIED"))
        self.assertIs(engine.pick("What did industrial customers pay per kWh for electricity in Texas in 2025?")[0], retail)


if __name__ == "__main__":
    unittest.main()
