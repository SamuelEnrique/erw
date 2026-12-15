"""Session 23082 (chain 910): a spot price over a span of years named, its first year against its last (the tenth thirty's lb04).

"By what percent did Henry Hub gas prices rise or fall from 2023 to 2025?" went to the one-day spot card, which reads one year against the
year before, and was refused as naming two years not one apart. The years answer (q_spot_price_years) reads a span already; a span of years
named ("2023 to 2025", "2021 through 2024", "between 2020 and 2025") now brings the question to it. Asked with a word of change, its card
leads with the first year against the last; asked without one, with each year of the span.

On test 23012's made-up table (Henry Hub's yearly means: 2019 2.0, 2020 4.0, 2021 1.0, 2022 1.5, 2023 3.5); no table of the warehouse, no
network and no model.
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

LB04 = "By what percent did Henry Hub gas prices rise or fall from 2023 to 2025?"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class ThePick(unittest.TestCase):
    def test_a_span_goes_to_the_years_answer(self):
        for q in (LB04, "How much did WTI crude change between 2020 and 2024?", "What was Brent's average price from 2021 to 2025?",
                  "How did Henry Hub move from 2019 through 2023?"):
            self.assertEqual(pick(q)[0], "spot_price_years", q)

    def test_one_year_and_one_day_stay_with_the_day_card(self):
        for q in ("What was the Henry Hub spot price on 2025-01-17?", "How did Henry Hub's average price in 2025 compare with 2024?",
                  "What did Henry Hub average in 2025?"):
            self.assertEqual(pick(q)[0], "spot_price_day", q)


class TheCard(unittest.TestCase):
    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            write_table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_a_change_leads_with_the_first_year_against_the_last(self):
        card = self.ask("By what percent did Henry Hub gas prices rise or fall from 2020 to 2023?")
        self.assertEqual(card["id"], "spot_price_years")
        self.assertIn("Henry Hub natural gas averaged USD 4.00 per MMBtu in 2020 and USD 3.50 in 2023: a fall of USD 0.50 (12.5%) from 2020 to 2023; "
                      "the largest change from one year to the next was a fall of USD 3.00 (75.0%) from 2020 to 2021", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_two_years_next_to_each_other_say_no_second_change(self):
        card = self.ask("How much did Henry Hub rise from 2022 to 2023?")
        self.assertIn("averaged USD 1.50 per MMBtu in 2022 and USD 3.50 in 2023: a rise of USD 2.00 (133.3%) from 2022 to 2023", card["subtitle"])
        self.assertNotIn("the largest change from one year to the next", card["subtitle"])

    def test_a_span_without_a_change_leads_with_each_year(self):
        card = self.ask("What was Henry Hub's average price from 2021 to 2023?")
        self.assertIn("Henry Hub natural gas averaged, by whole year from 2021 to 2023, 2021 USD 1.00; 2022 USD 1.50; 2023 USD 3.50 per MMBtu; the "
                      "largest change from one year to the next was a rise of USD 2.00 (133.3%) from 2022 to 2023", card["subtitle"])

    def test_the_last_years_are_as_before(self):
        card = self.ask("What did Henry Hub average in each of the last three whole years, and what was the largest change from one year to the next?")
        self.assertIn("Henry Hub natural gas averaged USD 3.50 per MMBtu in 2023, the latest of the whole years 2021 to 2023", card["subtitle"])


if __name__ == "__main__":
    unittest.main()
