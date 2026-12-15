"""Session 23083 (chain 910): one year set against another for a grid's average CO2 rate (the tenth thirty's lc08).

"Was ERCOT's grid cleaner or dirtier in 2025 than in 2023, by average kilograms of CO2 per MWh?" was refused by the grid CO2 answer
(q_grid_co2_rate) as naming more than one year. It is now asked once a year (engine.sides_named) and given one card. The engine allowed
year sides only to an answer with entity sides of its own; the grid CO2 answer sets grids against each other in one card, so its grids are
not sides, and the engine now allows year sides without them. Two grids and two years together are refused by name.

On tables MADE UP here (ERCOT 450 kg per MWh in every hour of 2018 and 350 in every hour of 2019; CAISO 200 in both); no table of the
warehouse, no network and no model.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23031_research_grid_co2_rate import READ, write  # noqa: E402

LC08 = "Was ERCOT's grid cleaner or dirtier in 2025 than in 2023, by average kilograms of CO2 per MWh?"


def hours(year):
    first = dt.datetime(year, 1, 1)
    return [(first + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H:00:00Z") for i in range(8760)]


def tables(folder):
    rows = []
    for year, ercot in ((2018, 450), (2019, 350)):
        rows += [("eia930:ERCO", "intensity_demand", t, ercot, READ) for t in hours(year)]
        rows += [("eia930:CISO", "intensity_demand", t, 200, READ) for t in hours(year)]
    write(folder, "carbon_intensity_hourly", "carbon intensity", ["entity", "variable", "ts_utc", "value", "retrieved_at"], rows)


class TheSides(unittest.TestCase):
    def test_two_years_are_two_sides_and_grids_are_not(self):
        import q_grid_co2_rate as mod
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            self.assertEqual([s for s, _ in engine.sides_named(LC08, mod)], ["2025", "2023"])
            self.assertIsNone(engine.sides_named("Which grid was cleaner in 2025, ERCOT or CAISO, by average CO2 per MWh?", mod))
            self.assertIsNone(engine.sides_named("What was the average CO2 intensity of ERCOT's grid in 2024, against CAISO's?", mod))

    def test_an_answer_with_sides_is_read_as_before(self):
        import q_ercot_hub_price as hub
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            got = engine.sides_named("What was the average day-ahead price at ERCOT's North hub in 2025, against its West hub?", hub)
        self.assertEqual([s for s, _ in got], ["North", "West"])


class TheCard(unittest.TestCase):
    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            tables(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_one_year_against_another(self):
        card = self.ask(LC08.replace("2025", "2019").replace("2023", "2018"))
        self.assertEqual(card["id"], "grid_co2_rate")
        self.assertEqual(card["sides"], ["2019", "2018"])
        self.assertIn("On average in 2019, a MWh carried 350.0 kg of CO2 on ERCOT", card["subtitle"])
        self.assertIn("On average in 2018, a MWh carried 450.0 kg of CO2 on ERCOT", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_a_change_is_given_its_difference(self):
        card = self.ask("How much did ERCOT's grid CO2 rate change from 2018 to 2019?")
        self.assertIn("the larger less the smaller: 100", card["subtitle"])
        self.assertIn("(2018 the larger)", card["subtitle"])

    def test_two_grids_and_two_years_are_refused_by_name(self):
        card = self.ask("Was ERCOT or CAISO cleaner in 2019 than in 2018, by average CO2 per MWh?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("read for one grid", card["refusal"])


if __name__ == "__main__":
    unittest.main()
