"""Session 30072 (chain 970, row C975-16): a planned closing EIA prints as a year with no month counts in its year wherever a page or an answer
adds up planned closings, and its month is never made up. On MADE-UP generators written here, with and without the new column: 100 MW of coal
closing in November 2030, 700 MW of coal closing in 2030 with no month, and a gas unit with no closing date. No warehouse table, no network."""
import importlib.util
import os
import sys
import tempfile
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))


def load(name):
    p = os.path.join(ROOT, "warehouse", "derived", name + ".py")
    spec = importlib.util.spec_from_file_location(name + "_30072", p)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(p))
    try:
        spec.loader.exec_module(m)
    finally:
        sys.path.remove(os.path.dirname(p))
    return m


BASE = "entity_id,name,plant_id,generator_id,state,county,operator,balancing_authority,technology,technology_group,nameplate_mw,net_summer_mw," \
       "capacity_mw,energy_capacity_mwh,lat,lon,planned_retirement_date,vintage,retrieved_at"
ROWS = [("1:1", "Conventional Steam Coal", "coal", 100, "2030-11-01", "2030"), ("2:1", "Conventional Steam Coal", "coal", 700, "", "2030"),
        ("3:1", "Natural Gas Fired Combined Cycle", "gas", 500, "", "")]


def write(folder, with_year):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (session 30072), every value invented\n# Retrieved: 20270115T120000Z (UTC) by a test\n" + BASE
                + (",planned_retirement_year" if with_year else "") + "\n")
        for e, tech, group, mw, date, year in ROWS:
            p, g = e.split(":")
            f.write(f"eia860:{e},Plant {p},{p},{g},KS,Shawnee,Op,SWPP,{tech},{group},{mw},{mw},{mw},,39,-95,{date},2026-12,2027-01-15T12:00:00Z"
                    + (f",{year}" if with_year else "") + "\n")


class TheStatesPage(unittest.TestCase):
    def going(self, with_year):
        m = load("states_page")
        with tempfile.TemporaryDirectory() as d, mock.patch.object(m, "OUT", d):
            write(d, with_year)
            cols = ["plant_id", "name", "state", "county", "operator", "balancing_authority", "technology_group", "nameplate_mw", "net_summer_mw",
                    "lat", "lon", "vintage", "planned_retirement_date", "energy_capacity_mwh"]
            op = m.read("eia860m_operating_generators", cols, ["planned_retirement_year"])
        self.assertEqual("planned_retirement_year" in op.columns, with_year)
        for c in ("nameplate_mw", "net_summer_mw", "energy_capacity_mwh", "lat", "lon"):
            op[c] = pd.to_numeric(op[c], errors="coerce")
        none = op.iloc[0:0]
        return m.build_plants(op, none.assign(planned_operation_date="", status=""), none.assign(retirement_date=""), "US")["retiring_by_year"]

    def test_the_year_counts_where_the_table_has_it(self):
        self.assertEqual(self.going(True), {"2030": {"coal": {"nameplate_mw": 800.0, "generators": 2}}})

    def test_the_table_as_it_was_reads_as_before(self):
        self.assertEqual(self.going(False), {"2030": {"coal": {"nameplate_mw": 100.0, "generators": 1}}})


class TheAnswer(unittest.TestCase):
    def ask(self, with_year):
        import engine
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            write(d, with_year)
            return engine.answer("How many MW of coal generating capacity does EIA's latest monthly inventory list as planned to retire in 2030, and "
                                 "in which states?", in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_year_counts_and_no_month_is_made_up(self):
        card = self.ask(True)
        self.assertEqual(card.get("id"), "planned_retirements", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual((card["numbers"]["units"], card["numbers"]["nameplate_mw"], card["numbers"]["past_due"]), (2, 800.0, 0))
        self.assertIn("by planned month: November 100.0 MW, no month given 700.0 MW.", card["why"])

    def test_the_table_as_it_was_reads_as_before(self):
        self.assertEqual(self.ask(False)["numbers"]["nameplate_mw"], 100.0)


if __name__ == "__main__":
    unittest.main()
