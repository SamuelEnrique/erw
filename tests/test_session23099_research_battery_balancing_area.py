"""Chain 910 (session 23099): battery MW in a grid's balancing area, read from EIA-860M by the balancing authority it lists for each
generator (the eleventh thirty's md02, "Which grid added more battery MW during 2025, ERCOT or CAISO?", refused as a place the battery
answer did not cover), and "which ... more" set side by side names the larger in the first sentence.

Pinned on a MADE-UP copy of eia860m_operating_generators written here: in ERCO, 100 and 50 MW in Texas that began in 2025 and 80 MW in 2024;
in CISO, 70 MW in California and 30 MW in Arizona that began in 2025; in SWPP, 20 MW in Oklahoma in 2025; and 500 MW in Texas under
another balancing authority (not ERCOT's). No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

ROWS = [("B1", "TX", "ERCO", 100, 2025), ("B2", "TX", "ERCO", 50, 2025), ("B3", "TX", "ERCO", 80, 2024), ("B4", "CA", "CISO", 70, 2025),
        ("B5", "AZ", "CISO", 30, 2025), ("B6", "OK", "SWPP", 20, 2025), ("B7", "TX", "SWPP", 500, 2025)]
MD02 = "Which grid added more battery MW during 2025, ERCOT or CAISO?"


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23099)\n# Retrieved: 20261215T000000Z (UTC) by a test\n"
                "entity_id,name,state,county,balancing_authority,technology,nameplate_mw,net_summer_mw,energy_capacity_mwh,operating_year,vintage,retrieved_at\n")
        for name, state, ba, mw, year in ROWS:
            f.write(f"eia860m:{name},{name},{state},Alpha,{ba},Batteries,{mw},{mw},{mw * 2},{year},2026-10,2026-12-15T00:00:00Z\n")


def ask(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
        table(d)
        return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class TheArea(unittest.TestCase):
    def test_md02_names_the_larger(self):
        card = ask(MD02)
        self.assertEqual(card["id"], "battery_capacity", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertIn("ERCOT 150 MW; CAISO 100 MW", card["subtitle"])
        self.assertTrue(card["subtitle"].endswith("The larger less the smaller: 50 MW (ERCOT the larger)"), card["subtitle"])

    def test_one_area_by_its_balancing_authority_in_whichever_state(self):
        card = ask("How many MW of battery storage began operating in CAISO in 2025?")
        self.assertTrue(card["subtitle"].startswith("100 MW of battery storage in CAISO's balancing area began operating in 2025"), card["subtitle"])
        self.assertIn("here in AZ and CA.", card["why"])
        card = ask("How many MW of battery storage came online in the Southwest Power Pool in 2025?")
        self.assertTrue(card["subtitle"].startswith("520 MW of battery storage in the Southwest Power Pool's balancing area"), card["subtitle"])
        card = ask("How many MW of batteries are operating in ERCOT?")
        self.assertIn("230 MW of battery storage was operating in ERCOT's balancing area", card["subtitle"])

    def test_a_state_is_as_before(self):
        card = ask("How many MW of battery storage began operating in Texas in 2025?")
        self.assertTrue(card["subtitle"].startswith("650 MW of battery storage in Texas began operating in 2025"), card["subtitle"])

    def test_a_grid_and_a_state_or_two_grids_alone_are_refused(self):
        card = ask("How many MW of battery storage were added in ERCOT in Texas in 2025?")
        self.assertIn("names a grid and a state", card["refusal"])
        card = ask("How many MW of battery storage were added in ERCOT and CAISO in 2025?")
        self.assertIn("more than one grid", card["refusal"])


if __name__ == "__main__":
    unittest.main()
