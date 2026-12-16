"""Chain 910 (session 23184): a grid's CO2 rate in a window of the day, or in two set against each other (the sixteenth thirty's rf04, "Over 2025,
what was ERCOT's grid CO2 rate on average from 10 a.m. to 4 p.m. Central, against from 7 p.m. to 11 p.m.?", refused as a part of the day).

On session 23041's MADE-UP carbon_intensity_hourly (its tables is imported): every hour of 2019; ERCOT at 300 plus 10 for each hour after
midnight Central standard time, CAISO at 100 plus 10 for each hour away from noon Pacific standard time. So ERCOT's hours beginning 10 a.m. to
3 p.m. average 425 and those beginning 7 p.m. to 10 p.m. 505, 80 less in the first; CAISO's 10 a.m. to 4 p.m. averages 115 against 160 over
the day. No warehouse table, no network, no model.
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
from test_session23041_research_grid_co2_rate_hours import YEAR, tables  # noqa: E402


class Windows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        tables(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_rf04_wording(self):
        card = self.ask(f"Over {YEAR}, what was ERCOT's grid CO2 rate on average from 10 a.m. to 4 p.m. Central, against from 7 p.m. to 11 p.m.?")
        self.assertEqual(card.get("id"), "grid_co2_rate", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["ercot_window1_kg_mwh"], n["ercot_window1_hours"], n["ercot_window2_kg_mwh"], n["ercot_window2_hours"],
                          n["ercot_window1_less_window2_kg"]), (425.0, 6 * 365, 505.0, 4 * 365, -80.0))
        self.assertEqual(card["subtitle"], f"In {YEAR}, on ERCOT's grid a MWh carried on average 425.0 kg of CO2 from 10 a.m. to 4 p.m. and 505.0 kg "
                                           "from 7 p.m. to 11 p.m., 80.0 kg less in the first (Central standard time all year)")

    def test_one_window_against_the_day(self):
        card = self.ask(f"How many kilograms of CO2 per MWh did CAISO's grid emit on average between 10 a.m. and 4 p.m. in {YEAR}?")
        n = card["numbers"]
        self.assertEqual((n["caiso_window1_kg_mwh"], n["caiso_kg_mwh"]), (115.0, 160.0))
        self.assertIn("115.0 kg of CO2 from 10 a.m. to 4 p.m., against 160.0 kg over every hour of the day", card["subtitle"])

    def test_what_stays_refused(self):
        self.assertIn("part of the day or the week (night)",
                      self.ask(f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average at night in {YEAR}?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
