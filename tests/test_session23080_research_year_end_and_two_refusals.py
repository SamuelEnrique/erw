"""Session 23080 (chain 910): one battery year-end named, and two refusals by name (the ninth thirty's kd03, kb08 and kc03).

kd03, "How many MW of battery storage were operating in CAISO's balancing area at the end of 2024?", went to the latest-month answer and
was refused for its place, though the year-end answer (battery_fleet_years) holds CAISO's balancing area at each December; it took only a
run of year-ends. One year-end named now goes to it (so does the sixty's i10, the United States at the end of 2025, which the latest-month
answer refused while saying that the year-ends are held). kb08 (an offtaker's credit rating) and kc03 (a battery charging in CAISO's
curtailment hours) met nothing; each is now refused by name, saying what is held.

On test 23011's made-up table (the United States 100 MW in January 2019 and 10 MW more each month; ERCOT a quarter of it); no table of
the warehouse, no network and no model.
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
import q_battery_fleet_years as fleet  # noqa: E402
from test_session23011_research_battery_fleet_years import us_mw, write_table  # noqa: E402

KD03 = "How many MW of battery storage were operating in CAISO's balancing area at the end of 2024?"
KB08 = "What is the credit rating of the offtaker behind ERCOT's largest battery?"
KC03 = "At EPA's marginal rate, how many tons of CO2 would a 50 MW battery charging in CAISO's curtailment hours avoid in a year?"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class OneYearEnd(unittest.TestCase):
    def test_one_year_end_goes_to_the_year_end_answer(self):
        for q in (KD03, "How much battery storage capacity was operating in the United States at the end of 2025?",
                  "How many MW of batteries were operating in ERCOT at the end of 2023?"):
            self.assertEqual(pick(q)[0], "battery_fleet_years", q)

    def test_the_latest_month_and_the_states_are_as_before(self):
        self.assertEqual(pick("How many MW of battery storage were operating in Texas?")[0], "battery_capacity")
        self.assertEqual(pick("How many MW of battery storage were operating in Texas in the latest month held?")[0], "battery_capacity")
        self.assertIsNone(pick("How many MW of battery storage were operating in Texas at the end of 2025?")[0])

    def test_the_figure_on_a_made_up_table(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            write_table(d)
            rows, meta = fleet.compute(d, "How many MW of battery storage were operating in ERCOT at the end of 2023?")
            n = fleet.numbers(rows)
            sub = fleet.card(rows, meta, n)["subtitle"]
        self.assertEqual(n["mw_2023"], us_mw(2023, 12) / 4)
        self.assertIn(f"Battery storage operating in ERCOT's balancing area was {us_mw(2023, 12) / 4:,.0f} MW at the end of 2023", sub)
        self.assertNotIn(chr(0x2014), sub)


class TwoRefusals(unittest.TestCase):
    def test_a_credit_rating_or_an_offtaker_is_refused_by_name(self):
        for q in (KB08, "Who is the offtaker for the largest solar project in CAISO?", "Is the buyer of the power investment-grade?"):
            name, why = pick(q)
            self.assertIsNone(name, q)
            self.assertTrue(any("no credit rating of a company" in r and "license needed" in r for r in why[1]), (q, why))

    def test_a_battery_charging_in_curtailment_hours_is_refused_by_name(self):
        for q in (KC03, "How much curtailed solar could a battery in CAISO absorb in 2025?"):
            name, why = pick(q)
            self.assertIsNone(name, q)
            self.assertTrue(any("is not modeled" in r and "the hours CAISO curtailed" in r for r in why[1]), (q, why))

    def test_tax_credits_and_curtailment_hours_are_not_caught(self):
        for q in ("How much did the IRS pay in energy tax credits in 2023?",
                  "In the hours CAISO curtailed solar in 2025, what was the grid's CO2 rate at EPA's marginal rate, against the other hours?"):
            _, why = pick(q)
            reasons = " ".join(why[1]) if isinstance(why, tuple) and len(why) > 1 and isinstance(why[1], list) else ""
            self.assertNotIn("no credit rating of a company", reasons, q)
            self.assertNotIn("charging from curtailed power", reasons, q)


if __name__ == "__main__":
    unittest.main()
