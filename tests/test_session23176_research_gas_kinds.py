"""Chain 910 (session 23176): a kind of gas generator named is read as EIA's one technology for it (the sixteenth thirty's rc01, "How many MW of
natural gas combined-cycle capacity began operating in the US in 2025, and in which states?", given all natural gas).

On a MADE-UP eia860m_operating_generators written here, its month October 2026: combined cycle in Utah (600 and 400 MW, operating year 2025)
and in Texas (900 MW, 2019); a combustion turbine in Texas (200 MW, 2025) and one in Tennessee (150 MW, 2025); an internal combustion engine
in Kansas (20 MW, 2025); coal in Indiana (500 MW, 2010). So combined cycle added in 2025 is Utah's 1,000 MW alone; combustion turbines added
in 2025 are Texas 200 then Tennessee 150; all natural gas added in 2025 is 1,370 MW; combined cycle operating is 1,900 MW. No warehouse table,
no network, no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

ROWS = [("1:1", "1", "UT", "Natural Gas Fired Combined Cycle", 600, 2025), ("1:2", "1", "UT", "Natural Gas Fired Combined Cycle", 400, 2025),
        ("2:1", "2", "TX", "Natural Gas Fired Combined Cycle", 900, 2019), ("3:1", "3", "TX", "Natural Gas Fired Combustion Turbine", 200, 2025),
        ("4:1", "4", "TN", "Natural Gas Fired Combustion Turbine", 150, 2025), ("5:1", "5", "KS", "Natural Gas Internal Combustion Engine", 20, 2025),
        ("6:1", "6", "IN", "Conventional Steam Coal", 500, 2010)]


def write(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23176): EIA-860M generators, every value invented\n# Retrieved: 20261216T000000Z (UTC) by a test\n"
                "entity_id,name,plant_id,generator_id,state,county,technology,nameplate_mw,net_summer_mw,operating_year,vintage,retrieved_at\n")
        for ent, plant, state, tech, mw, year in ROWS:
            f.write(f"eia860:{ent},Plant #{plant},{plant},{ent.split(':')[1]},{state},Alpha,{tech},{mw},{mw},{year},2026-10,2026-12-16T00:00:00Z\n")


class GasKinds(unittest.TestCase):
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

    def test_rc01_wording(self):
        card = self.ask("How many MW of natural gas combined-cycle capacity began operating in the US in 2025, and in which states?")
        self.assertEqual(card.get("id"), "capacity_states", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["top_1_state"], n["top_1_mw"], n["us_mw"], n["states"]), ("UT", 1000.0, 1000.0, 1))
        self.assertTrue(card["subtitle"].startswith("Of the natural gas combined-cycle generating capacity that began operating in 2025"), card["subtitle"])

    def test_peakers_all_gas_and_the_country(self):
        n = self.ask("Which two states added the most gas peaker capacity in 2025?")["numbers"]
        self.assertEqual((n["top_1_state"], n["top_1_mw"], n["top_2_state"], n["top_2_mw"]), ("TX", 200.0, "TN", 150.0))
        self.assertEqual(self.ask("Which two states added the most natural gas capacity in 2025?")["numbers"]["us_mw"], 1370.0)
        card = self.ask("How many MW of combined-cycle capacity is operating in the US?")
        self.assertEqual(card.get("id"), "capacity_by_technology", card.get("refusal"))
        self.assertIn("1,900 MW of natural gas combined-cycle generating capacity", card["subtitle"])

    def test_two_kinds_refused_by_name(self):
        card = self.ask("Which states have the most combined-cycle and combustion turbine capacity?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("more than one kind of gas generator", card["refusal"])


if __name__ == "__main__":
    unittest.main()
