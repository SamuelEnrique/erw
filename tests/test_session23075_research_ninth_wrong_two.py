"""Session 23075 (chain 910): the ninth thirty's two wrong answers.

ka07, "What was CAISO's largest single day of wind curtailment in 2024, and how many MWh?", was given the year and its largest month by
the yearly answer (q_curtailment_year). The days answer (q_curtailment_days) now takes "single day", "largest day", "record day" and
their kin, and leads with the day even when the question asks "how many MWh"; a count of days asked keeps the count first.

kb02, "On an average day of 2025, how far apart were the highest and the lowest day-ahead hours at ERCOT's North hub?", was given the
gap between the four dearest and the four cheapest hours. "The highest and the lowest" with no number is now one hour at each end in the
plural too; "the dearest and the cheapest hours" with no number stays four at each end.

Small made-up tables in a temporary folder (the writers of tests 23055 and 23064); no table of the warehouse, no network and no model.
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
import q_battery_spread_hubs as spread  # noqa: E402
from test_session23055_research_curtailment_days import write_tables  # noqa: E402
from test_session23064_research_spread_day_ahead import write_table as write_hub_table  # noqa: E402

KB02 = "On an average day of 2025, how far apart were the highest and the lowest day-ahead hours at ERCOT's North hub?"

# made up (test 23055): CAISO in 2024, solar on each day is its day of the month times 1,000 MWh, wind 0 but for 500 MWh on 1 January;
# SPP in 2024, 5,000 MWh of wind on every day. CAISO's largest solar day is 31,000 MWh, first on 31 January; its largest wind day is
# 1 January, 500 MWh, the only day with wind.


class ThePick(unittest.TestCase):
    def pick(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.pick(question)

    def test_the_largest_day_comes_to_the_days_answer(self):
        for q in ("What was CAISO's largest single day of wind curtailment in 2024, and how many MWh?",
                  "Which was the biggest day of solar curtailment in CAISO in 2025?",
                  "What was the record day of wind curtailment in the Southwest Power Pool in 2024?",
                  "On what day of 2025 did CAISO curtail the most solar in a single day?"):
            mod, why = self.pick(q)
            self.assertIsNotNone(mod, (q, why))
            self.assertEqual(mod.NAME, "curtailment_days", q)

    def test_a_year_and_a_month_stay_with_the_yearly_answer(self):
        for q in ("How much wind did CAISO curtail in 2024?",
                  "In which month of 2025 did CAISO curtail the most solar, and how many MWh?"):
            mod, _ = self.pick(q)
            self.assertEqual(mod.NAME, "curtailment_year", q)


class TheCard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_tables(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question, name):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.answer(question, in_dir=self.tmp.name, out_dir=os.path.join(self.tmp.name, name), checks=True, log=lambda *_: None)

    def test_the_largest_day_leads_even_when_the_mwh_is_asked(self):
        card = self.ask("What was CAISO's largest single day of solar curtailment in 2024, and how many MWh?", "top")
        self.assertEqual(card["id"], "curtailment_days")
        self.assertEqual(card["numbers"]["top_day"], "2024-01-31")
        self.assertEqual(card["numbers"]["top_day_mwh"], 31000.0)
        self.assertTrue(card["subtitle"].startswith("CAISO curtailed the most solar in a day of 2024 on 31 January 2024: 31,000 MWh"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])
        card = self.ask("What was CAISO's record day of wind curtailment in 2024?", "wind")
        self.assertTrue(card["subtitle"].startswith("CAISO curtailed the most wind in a day of 2024 on 1 January 2024: 500 MWh"), card["subtitle"])

    def test_a_count_of_days_asked_keeps_the_count_first(self):
        card = self.ask("On how many days of 2024 did CAISO curtail solar, and what was its largest day?", "count")
        self.assertTrue(card["subtitle"].startswith("On 366 of the 366 days of 2024, CAISO curtailed some solar"), card["subtitle"])
        self.assertIn("The most in a day was 31,000 MWh, on 31 January 2024", card["subtitle"])


class TheHighestAndTheLowestHours(unittest.TestCase):
    def test_one_hour_at_each_end_in_the_plural_too(self):
        self.assertEqual(spread._n_hours(KB02), (1, True))
        self.assertEqual(spread._n_hours("how far apart were the lowest and highest real-time hours at ERCOT's Houston hub on an average day"), (1, True))
        # a number named, or the dearest and the cheapest with none, as before
        self.assertEqual(spread._n_hours("how far apart were the four highest and the four lowest day-ahead hours"), (4, True))
        self.assertEqual(spread._n_hours("the two highest and the two lowest hours of the day"), (2, True))
        self.assertEqual(spread._n_hours("the dearest and the cheapest real-time hours"), (4, False))

    def test_the_card_on_a_made_up_table(self):
        # made up (test 23064): each hub's day-ahead price is its multiplier times the hour of the Central day (North 1), so the gap
        # between the one highest and the one lowest hour is USD 23 at North; four against four would be USD 20
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            mod, _ = engine.pick(KB02)
        self.assertEqual(mod.NAME, "battery_spread_hubs")
        with tempfile.TemporaryDirectory() as tmp:
            write_hub_table(tmp)
            rows, meta = spread.compute(tmp, KB02.replace("2025", "2024"))
        n = spread.numbers(rows)
        self.assertEqual((n["hours_each_end"], n["north_gap_usd_mwh"]), (1, 23.0))
        card = spread.card(rows, meta, n)
        self.assertIn("the average daily gap between the dearest and the cheapest day-ahead hour was USD 23.00 per MWh at ERCOT's North hub",
                      card["subtitle"])


if __name__ == "__main__":
    unittest.main()
