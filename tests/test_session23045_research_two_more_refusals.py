"""Chain 910 (session 23045): two more of the sixth thirty's questions that were not answered and were not told why.

  hb01  "What did a 4-hour battery in CAISO earn per MW from energy arbitrage alone over the last twelve months?" reached no
        answer and named nothing. The ERW's battery model sets energy and ancillary services together (battery_stack_monthly); the
        energy part of that total is not what a battery trading energy alone would earn (the fifth twenty's e10 kept the monthly
        answer away from it). It is refused before any answer, with what is held (engine_places.NOT_HELD_RE)
  hd01  "How much battery storage came online in the United States in each of the last three years?" was refused by the fleet
        answer with its reason; the refusal now names the answer that is held for one year of first operation

No table is read.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402      (pick calls no model and reads no table)
import q_battery_fleet_years as fleet  # noqa: E402
from research_common import NoData  # noqa: E402

SAID = "energy arbitrage alone is not modeled"


def name(question):
    m, _ = engine.pick(question)
    return m.NAME if m is not None else None


class ABatteryOnEnergyAlone(unittest.TestCase):
    def test_it_is_refused_before_any_answer_with_what_is_held(self):
        for question in ("What did a 4-hour battery in CAISO earn per MW from energy arbitrage alone over the last twelve months?",
                         "What would a battery in ERCOT have earned from energy only, with no ancillary services, in 2025?",
                         "How much does energy arbitrage earn a 2-hour battery in ERCOT?",
                         "What would a 4-hour battery in ERCOT earn without ancillary services?"):
            m, why = engine.pick(question)
            self.assertIsNone(m, question)
            self.assertEqual(why[0], "none", question)
            self.assertTrue(any(SAID in reason and "held: the modeled total per MW by month" in reason for reason in why[1]), (question, why))

    def test_the_battery_answers_keep_their_questions(self):
        for question, answer in (
                ("What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months, and how far was the lowest month below the highest?",
                 "battery_month_revenue"),
                ("Over the last twelve months, which ERCOT hub had the widest average daily gap between its four dearest and its four cheapest real-time hours?",
                 "battery_spread_hubs"),
                ("How many MW of battery storage were operating in Texas?", "battery_capacity"),
                ("How many MW of battery storage were operating in the United States at the end of each of the last five years?", "battery_fleet_years")):
            self.assertEqual(name(question), answer, question)
        for question in ("What was the average day-ahead energy price at ERCOT's North hub in 2025?",
                         "What did a flat 100 MW load pay for day-ahead energy in ERCOT in 2025?"):
            _, why = engine.pick(question)
            self.assertFalse(any(SAID in reason for reason in why[1]), question)


class WhatCameOnlineEachYear(unittest.TestCase):
    def test_the_refusal_names_the_answer_held_for_one_year(self):
        with self.assertRaises(NoData) as e:
            fleet.read_question("How much battery storage came online in the United States in each of the last three years?")
        said = str(e.exception)
        self.assertIn("not what was added or retired in a year", said)
        self.assertIn("began operating in 2025", said)

    def test_the_question_it_names_goes_to_the_battery_card(self):
        self.assertEqual(name("How many MW of battery storage that began operating in 2025 were operating in the United States?"), "battery_capacity")


if __name__ == "__main__":
    unittest.main()
