"""Chain 910 (session 23036): Research, side by side: "cheaper at A than at B", and the words after the last side.

The fifth thirty's ga01 ("How much cheaper was day-ahead power at ERCOT's West hub than at its North hub in 2025, on
average?") was taken by no answer: the engine read "against", "versus" and "compared with" as a comparison and not "than",
and it let a later side bring no word the part before did not hold, so a year or "on average" after the last side sent the
whole question past the side-by-side path. Pinned here, with no table opened: the one-side questions of the "than" form;
the words after the last side put after every side's question; the wordings that must still not be split (a threshold
"more than", a second period, a second condition, a size "larger than"); and the wordings of session 23014 and 23024,
split as they were. RESEARCH_GENERAL is set to off for each test and put back after it.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_curtailment_year  # noqa: E402
import q_ercot_hub_price  # noqa: E402
import q_queue_mw  # noqa: E402

GA01 = "How much cheaper was day-ahead power at ERCOT's West hub than at its North hub in 2025, on average?"


class General(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)


class Than(General):
    def test_ga01_is_picked_and_split_into_one_question_a_hub(self):
        mod, why = engine.pick(GA01)
        self.assertIs(mod, q_ercot_hub_price, why)
        self.assertEqual(engine.sides_named(GA01, mod),
                         [("West", "How much cheaper was day-ahead power at ERCOT's West hub in 2025, on average?"),
                          ("North", "How much cheaper was day-ahead power at ERCOT's North hub in 2025, on average?")])

    def test_each_one_side_question_is_the_same_answer_s_and_names_the_day_ahead_mean(self):
        for _, q in engine.sides_named(GA01, q_ercot_hub_price):
            mod, why = engine.pick(q)
            self.assertIs(mod, q_ercot_hub_price, (q, why))
            hub, named, month, year, lead = q_ercot_hub_price.read_question(q)
            self.assertTrue(named)
            self.assertEqual((str(year), lead), ("2025", "dam"), q)

    def test_than_with_no_comparative_before_it_is_not_a_comparison(self):
        q = "What was the day-ahead price at ERCOT's West hub rather than at its North hub in 2025?"
        self.assertIsNone(engine.sides_named(q, q_ercot_hub_price))

    def test_a_threshold_is_not_a_side(self):
        # "more than 1,000 MWh": no side stands after "than"
        for q in ("In how many months of 2025 did CAISO curtail more than 1,000 MWh of solar and wind?",
                  "In how many hours of 2025 was the real-time price at ERCOT's West hub higher than USD 100 per MWh?"):
            for mod in (q_curtailment_year, q_ercot_hub_price):
                self.assertIsNone(engine.sides_named(q, mod), (q, mod.NAME))

    def test_a_threshold_before_a_side_is_not_split(self):
        # a word between "than" and the side that the part before does not hold: left as it was
        q = "In how many hours of 2025 was the real-time price at ERCOT's West hub more than double the North hub's?"
        self.assertIsNone(engine.sides_named(q, q_ercot_hub_price))

    def test_a_size_condition_is_not_a_comparison(self):
        q = "How many MW of solar projects larger than 100 MW are active in ERCOT's interconnection queue?"
        self.assertIsNone(engine.sides_named(q, q_queue_mw))

    def test_longer_than_sets_two_fuels_side_by_side(self):
        q = "Are more MW of solar than of battery storage active in ERCOT's interconnection queue?"
        named = engine.sides_named(q, q_queue_mw)
        self.assertEqual([lab for lab, _ in named], ["solar", "battery storage"])
        self.assertEqual(named[1][1], "Are more MW of battery storage active in ERCOT's interconnection queue?")


class TheWordsAfterTheLastSide(General):
    def test_a_year_after_the_last_side_is_every_side_s(self):
        q = "What was the average day-ahead price at ERCOT's West hub against the North hub in 2025?"
        self.assertEqual(engine.sides_named(q, q_ercot_hub_price),
                         [("West", "What was the average day-ahead price at ERCOT's West hub in 2025?"),
                          ("North", "What was the average day-ahead price at ERCOT's North hub in 2025?")])

    def test_the_shared_words_begin_at_their_preposition(self):
        # "than in Ohio in 2025": the second "in" is held by the part before, and still begins what every side shares
        import q_retail_power
        q = "How much more did industrial customers pay per kWh for electricity in Texas than in Ohio in 2025?"
        self.assertEqual(engine.sides_named(q, q_retail_power),
                         [("Texas", "How much more did industrial customers pay per kWh for electricity in Texas in 2025?"),
                          ("Ohio", "How much more did industrial customers pay per kWh for electricity in Ohio in 2025?")])

    def test_a_second_year_is_the_last_side_s_own_and_nothing_is_split(self):
        q = "What was the average day-ahead price at ERCOT's West hub in 2025 against the North hub in 2024?"
        self.assertIsNone(engine._sides_from(q, engine._side_groups(q_ercot_hub_price)))

    def test_a_second_condition_is_the_last_side_s_own_and_nothing_is_split(self):
        q = "What was the average real-time price at ERCOT's West hub in the solar hours against the North hub in the evening hours?"
        self.assertIsNone(engine.sides_named(q, q_ercot_hub_price))

    def test_a_comparison_word_after_the_last_side_is_not_shared(self):
        q = "What was the average day-ahead price at ERCOT's West hub against the North hub, compared with last year?"
        self.assertIsNone(engine.sides_named(q, q_ercot_hub_price))

    def test_years_as_sides_take_the_place_named_after_them(self):
        q = "What was the average day-ahead price in 2025, against 2024, at ERCOT's West hub?"
        self.assertEqual(engine.sides_named(q, q_ercot_hub_price),
                         [("2025", "What was the average day-ahead price in 2025 at ERCOT's West hub?"),
                          ("2024", "What was the average day-ahead price in 2024 at ERCOT's West hub?")])


class AsBefore(General):
    def test_the_wordings_of_sessions_23014_and_23024_are_split_as_they_were(self):
        self.assertEqual(engine.sides("In how many hours of 2025 was the real-time price at ERCOT's West hub below zero, against the North hub?", q_ercot_hub_price),
                         ["In how many hours of 2025 was the real-time price at ERCOT's West hub below zero?",
                          "In how many hours of 2025 was the real-time price at ERCOT's North hub below zero?"])
        self.assertEqual(engine.sides("How many MW of battery storage are active in ERCOT's interconnection queue, against solar and against gas?", q_queue_mw),
                         ["How many MW of battery storage are active in ERCOT's interconnection queue?",
                          "How many MW of solar are active in ERCOT's interconnection queue?",
                          "How many MW of gas are active in ERCOT's interconnection queue?"])
        self.assertEqual(engine.sides("What was the average day-ahead price at ERCOT's North hub in 2025, against 2024?", q_ercot_hub_price),
                         ["What was the average day-ahead price at ERCOT's North hub in 2025?",
                          "What was the average day-ahead price at ERCOT's North hub in 2024?"])


if __name__ == "__main__":
    unittest.main()
