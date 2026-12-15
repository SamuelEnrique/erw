"""Chain 910 (session 23094): the Research answer curtailment_peak_hour, written for the eleventh thirty's ma02 ("On a typical day of 2024,
when did CAISO's solar curtailment peak, and how many MWh fell in that hour across the year?", given the year's total by the yearly answer).

Pinned on test 23071's MADE-UP copy of caiso_curtailment_intervals (a pattern, not data), against arithmetic done here. In 2020, solar
on Pacific standard time: the hour from 11:00 holds 12 + 0.005 MWh, the hour from 12:00 1.5, the hour from 23:00 2; every other hour none.
Wind: the hour from 11:00 holds 1 MWh, the hour from 02:00 2. No table of the warehouse, no network and no model is used.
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
import q_curtailment_peak_hour as mod  # noqa: E402
from test_session23071_research_curtailment_window import write_table  # noqa: E402

MA02 = "On a typical day of 2020, when did CAISO's solar curtailment peak, and how many MWh fell in that hour across the year?"
SOLAR_TOP, SOLAR_ALL = 12 + 0.005, 12 + 0.005 + 1.5 + 2


def pick(q):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return getattr(engine.pick(q)[0], "NAME", None)


class ThePick(unittest.TestCase):
    def test_three_wordings_come_here(self):
        for q in ("On a typical day of 2024, when did CAISO's solar curtailment peak, and how many MWh fell in that hour across the year?",
                  "Which hour of the day saw the most solar curtailment in CAISO in 2024?",
                  "In 2024, at what time of day was California's solar curtailment largest, in MWh over the year?"):
            self.assertEqual(pick(q), mod.NAME, q)

    def test_others_do_not(self):
        for q in ("Which hour of the day saw the most solar curtailment in CAISO in 2024, and what was the price then?",      # a price
                  "In which hours of the day did CAISO curtail the most solar in 2025?",      # the plural: three hours, another answer
                  "In 2024, how much of CAISO's solar curtailment fell between 10 a.m. and 2 p.m.?",      # a window
                  "Which hour of the day saw the most wind curtailment in the Southwest Power Pool in 2024?",      # SPP
                  "How much solar did CAISO curtail in 2024?"):      # the year's total
            self.assertNotEqual(pick(q), mod.NAME, q)


class TheAnswer(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], mod.NAME, card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        return card, card["numbers"]

    def test_solar_s_peak_hour(self):
        card, n = self.ask(MA02)
        self.assertEqual(n["top_hour_of_day"], 11)
        self.assertAlmostEqual(n["top_hour_mwh"], SOLAR_TOP, places=6)
        self.assertAlmostEqual(n["all_mwh"], SOLAR_ALL, places=6)
        self.assertAlmostEqual(n["top_hour_share_pct"], round(SOLAR_TOP / SOLAR_ALL * 100, 4), places=4)
        self.assertEqual((n["days_in_period"], n["hours_tied_at_top"]), (366, 1))
        self.assertTrue(card["subtitle"].startswith("In 2020, CAISO curtailed the most solar in the hour of the day from 11:00 to 12:00 Pacific "
                                                    "standard time (12:00 to 13:00 on daylight saving time): 12 MWh over the period's 366 days"),
                        card["subtitle"])

    def test_wind_and_both(self):
        _, n = self.ask("Which hour of the day saw the most wind curtailment in CAISO in 2020?")
        self.assertEqual((n["top_hour_of_day"], n["top_hour_mwh"]), (2, 2.0))
        _, n = self.ask("Which hour of the day saw the most wind and solar curtailment in CAISO in 2020?")
        self.assertEqual(n["top_hour_of_day"], 11)
        self.assertAlmostEqual(n["top_hour_mwh"], SOLAR_TOP + 1, places=6)
        self.assertAlmostEqual(n["top_hour_wind_mwh"], 1.0, places=6)

    def test_the_least_leads_when_asked_with_its_ties(self):
        card, n = self.ask("Which hour of the day saw the least solar curtailment in CAISO in 2020?")
        self.assertEqual((n["bottom_hour_of_day"], n["bottom_hour_mwh"], n["hours_tied_at_bottom"]), (0, 0.0, 21))
        self.assertTrue(card["subtitle"].startswith("In 2020, CAISO curtailed the least solar in the hour of the day from 00:00 to 01:00 Pacific "
                                                    "standard time (the earliest of 21 hours level): 0 MWh"), card["subtitle"])

    def test_a_threshold_is_refused_by_name(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer("Which hour of the day saw the most solar curtailment above 100 MWh in CAISO in 2020?", in_dir=d, out_dir=out,
                                 checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("threshold", card["refusal"])


if __name__ == "__main__":
    unittest.main()
