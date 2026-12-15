"""Chain 910 (session 23148): a grid's wind or solar share in one year against another (the fourteenth thirty's pc04, "What share of the
electricity generated on ERCOT's grid came from solar in 2025, against 2023?", refused for naming two years).

Pinned on MADE-UP copies of eia930_ba_wind_solar_hourly and eia930_ba_supply_hourly written here: ERCOT (eia930:ERCO), every hour of 2019
and 2021 on Central standard time (UTC-6), solar 100 MW in 2019 and 250 MW in 2021, net generation 1,000 MW in both; 2021 lacks one hour
of net generation (left out of both of its sums). The two tables are not on the old laptop: the real figure is for chain 900 to read on
the desktop. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402


def write(folder):
    with open(os.path.join(folder, "eia930_ba_wind_solar_hourly.csv"), "w", encoding="utf-8", newline="\n") as f, \
            open(os.path.join(folder, "eia930_ba_supply_hourly.csv"), "w", encoding="utf-8", newline="\n") as g:
        f.write("# MADE UP for a test (chain 910, session 23148)\n# Retrieved: 20261215T120000Z (UTC) by a test\nentity,variable,ts_utc,value,unit,retrieved_at\n")
        g.write("# MADE UP for a test (chain 910, session 23148)\n# Retrieved: 20261215T120000Z (UTC) by a test\nentity,variable,ts_utc,value,unit\n")
        for year, solar in ((2019, 100), (2021, 250)):
            hours = pd.date_range(f"{year}-01-01 06:00", f"{year + 1}-01-01 06:00", freq="h", inclusive="left", tz="UTC")
            for i, t in enumerate(hours):
                ts = t.strftime("%Y-%m-%dT%H:00:00Z")
                f.write(f"eia930:ERCO,net_generation_solar_mw,{ts},{solar},MW,2026-12-15T12:00:00Z\n")
                if not (year == 2021 and i == 100):
                    g.write(f"eia930:ERCO,net_generation_mw,{ts},1000,MW\n")


class TwoYears(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_pc04_wording(self):
        card = self.ask("What share of the electricity generated on ERCOT's grid came from solar in 2021, against 2019?")
        self.assertEqual(card.get("id"), "wind_solar_share", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["hours_a"], n["hours_b"]), (8760, 8759))
        self.assertAlmostEqual(n["change_pp"], 15.0)
        self.assertEqual(card["subtitle"], "In 2021, solar generated 2,190 GWh on ERCOT, 25.0% of the 8,759 GWh of net generation in the grid, against "
                                           "10.0% in 2019 (876 GWh of 8,760): up 15.0 percentage points")
        self.assertIn("2019 is read the same way and set beside it", card["why"])
        self.assertEqual(card["chart"]["x"], ["2019", "2021"])

    def test_the_order_named_does_not_matter_and_a_year_not_held_is_refused(self):
        n = self.ask("What share of ERCOT's generation came from solar in 2019 against 2021?")["numbers"]
        self.assertEqual((n["year_a"], n["year_b"]), (2019, 2021))
        self.assertIn("0 of the 8,760 hours of 2018",
                      self.ask("What share of ERCOT's generation came from solar in 2021, against 2018?").get("refusal") or "")

    def test_one_year_and_three_years_are_as_before(self):
        n = self.ask("What share of ERCOT's generation came from solar in 2019?")["numbers"]
        self.assertNotIn("change_pp", n)
        self.assertAlmostEqual(n["share_pct"], 10.0)
        self.assertIn("more than one year", self.ask("What share of ERCOT's generation came from solar in 2019, 2020 and 2021?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
