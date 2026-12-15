"""Chain 910 (session 23159): the battery-by-state answer names the count of states asked (the fifteenth thirty's qc02, "Which five states have
the most battery storage capacity operating in EIA's latest monthly inventory?", given three).

On a MADE-UP eia860m_operating_generators written here (the October 2026 inventory): batteries in seven states, Texas 700 MW (two
generators, 400 and 300), California 600, Arizona 500, Nevada 400, New Mexico 300, Florida 200, Oregon 100 (total 2,800 MW), with energy
capacities of four hours each but Arizona's two. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

ROWS = [("T1", "TX", 400, 2025), ("T2", "TX", 300, 2024), ("C1", "CA", 600, 2025), ("A1", "AZ", 500, 2025), ("N1", "NV", 400, 2023),
        ("M1", "NM", 300, 2025), ("F1", "FL", 200, 2025), ("O1", "OR", 100, 2022)]


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23159)\n# Retrieved: 20261205T000000Z (UTC) by a test\n"
                "entity_id,name,state,county,technology,nameplate_mw,net_summer_mw,operating_year,energy_capacity_mwh,vintage,retrieved_at\n")
        for name, state, mw, year in ROWS:
            mwh = mw * (2 if state == "AZ" else 4)
            f.write(f"eia860m:{name},{name},{state},Alpha,Batteries,{mw},{mw},{year},{mwh},2026-10,2026-12-05T00:00:00Z\n")


class Count(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_qc02_five_states(self):
        card = self.ask("Which five states have the most battery storage capacity operating in EIA's latest monthly inventory?")
        self.assertEqual(card.get("id"), "battery_states", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual([(n[f"state{i}"], n[f"state{i}_mw"]) for i in range(1, 6)],
                         [("TX", 700.0), ("CA", 600.0), ("AZ", 500.0), ("NV", 400.0), ("NM", 300.0)])
        self.assertEqual((n["top_n"], n["named"], n["top_share_pct"]), (5, 5, round(2500 / 2800 * 100, 6)))
        self.assertIn("the 5 states with the most are Texas 700 MW; California 600 MW; Arizona 500 MW; Nevada 400 MW; New Mexico 300 MW, 89%",
                      card["subtitle"])

    def test_no_count_is_three_as_before(self):
        card = self.ask("Which states have the most battery storage operating?")
        self.assertNotIn("top_n", card["numbers"])
        self.assertIn("the most are in Texas 700 MW; California 600 MW; Arizona 500 MW, 64%", card["subtitle"])

    def test_more_than_the_states_held_and_counts_refused(self):
        card = self.ask("Which ten states have the most battery storage operating?")
        self.assertEqual(card["numbers"]["named"], 7)
        self.assertIn("(only 7 states hold any)", card["subtitle"])
        self.assertIn("names two to ten", self.ask("Which twenty states have the most battery storage operating?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
