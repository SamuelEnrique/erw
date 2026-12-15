"""Chain 910 (session 23171): the generating capacity EIA-860M lists as planned to retire in a year, by state (the fifteenth thirty's qc01, "How
many MW of coal generating capacity does EIA's latest monthly inventory list as planned to retire in 2026, and in which states?", taken by no
answer).

On a MADE-UP eia860m_operating_generators written here, its month October 2026: coal in Michigan, two units of one plant (100 and 200 MW,
planned for November 2026); coal in Indiana, one unit of 400 MW planned for June 2026 (a month before the file's, still operating); coal in Texas,
50 MW planned for December 2027; natural gas in California, 500 MW planned for December 2026; solar in Arizona with no planned date. So coal in
2026 is 3 units at 2 plants, 700 MW, Indiana 400 then Michigan 300, one unit past its planned month; every technology in 2026 is 1,200 MW in 3
states; coal in 2027 is Texas's 50 MW, a year to come read as EIA published it. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

ROWS = [("1:1", "1", "MI", "Conventional Steam Coal", 100, 95, "2026-11-01"), ("1:2", "1", "MI", "Conventional Steam Coal", 200, 190, "2026-11-01"),
        ("2:1", "2", "IN", "Conventional Steam Coal", 400, 380, "2026-06-01"), ("3:1", "3", "TX", "Conventional Steam Coal", 50, 45, "2027-12-01"),
        ("4:1", "4", "CA", "Natural Gas Fired Combined Cycle", 500, 480, "2026-12-01"), ("5:1", "5", "AZ", "Solar Photovoltaic", 10, 10, "")]


def write(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23171): EIA-860M generators, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n"
                "entity_id,name,plant_id,generator_id,state,technology,nameplate_mw,net_summer_mw,planned_retirement_date,vintage,retrieved_at\n")
        for ent, plant, state, tech, mw, summer, planned in ROWS:
            f.write(f"eia860:{ent},Plant {plant},{plant},{ent.split(':')[1]},{state},{tech},{mw},{summer},{planned},2026-10,2026-12-15T12:00:00Z\n")


class Planned(unittest.TestCase):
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

    def test_qc01_wording(self):
        card = self.ask("How many MW of coal generating capacity does EIA's latest monthly inventory list as planned to retire in 2026, and in which states?")
        self.assertEqual(card.get("id"), "planned_retirements", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["units"], n["plants"], n["nameplate_mw"], n["net_summer_mw"], n["states"], n["state1"], n["state1_mw"], n["state2"],
                          n["past_due"]), (3, 2, 700.0, 665.0, 2, "IN", 400.0, "MI", 1))
        self.assertTrue(card["subtitle"].startswith("EIA-860M for October 2026 lists 3 operating coal generators at 2 plants, 700.0 MW of nameplate "
                                                    "capacity (665.0 MW net summer), with a planned retirement in 2026, in 2 states: Indiana 400.0 MW "
                                                    "(1 unit); Michigan 300.0 MW (2 units)"), card["subtitle"])
        self.assertIn("1 of them has a planned month before October 2026 and still operates in it.", card["why"])

    def test_every_technology_and_a_year_to_come(self):
        n = self.ask("How many MW of generators are planned to retire in 2026, by state?")["numbers"]
        self.assertEqual((n["nameplate_mw"], n["states"]), (1200.0, 3))
        n = self.ask("How much coal capacity is planned to retire in 2027?")["numbers"]
        self.assertEqual((n["units"], n["state1"], n["nameplate_mw"]), (1, "TX", 50.0))

    def test_refused_by_name(self):
        for q, said in (("How much coal capacity is planned to retire?", "names no year"),
                        ("How much coal capacity in Michigan is planned to retire in 2027?", "lists no operating coal generator in Michigan")):
            card = self.ask(q)
            self.assertEqual(card.get("id"), "research_refusal", q)
            self.assertIn(said, card["refusal"], q)


if __name__ == "__main__":
    unittest.main()
