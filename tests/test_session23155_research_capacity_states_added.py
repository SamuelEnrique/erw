"""Chain 910 (session 23155): the states that added the most capacity of one technology in a year (the fourteenth thirty's pc03, "Which three
states added the most wind capacity in 2025, and how many MW each?", given no answer: "added" was the ranking answer's AVOID).

On a MADE-UP eia860m_operating_generators written here (session 23025's columns, the October 2026 inventory): wind generators of operating
year 2025 in Texas (300 and 200 MW), Wyoming (400), Oklahoma (100) and Iowa (50); wind of 2024 in Iowa (900) and of 2026 in Texas (700), and
solar of 2025 in Texas (999). The three states that added the most wind in 2025: Texas 500, Wyoming 400, Oklahoma 100, of 1,050 in four
states. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

ROWS = [("T1", "TX", "Onshore Wind Turbine", 300, 2025), ("T2", "TX", "Onshore Wind Turbine", 200, 2025), ("W1", "WY", "Onshore Wind Turbine", 400, 2025),
        ("O1", "OK", "Onshore Wind Turbine", 100, 2025), ("I1", "IA", "Onshore Wind Turbine", 50, 2025), ("I2", "IA", "Onshore Wind Turbine", 900, 2024),
        ("T3", "TX", "Onshore Wind Turbine", 700, 2026), ("S1", "TX", "Solar Photovoltaic", 999, 2025)]


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23155)\n# Retrieved: 20261205T000000Z (UTC) by a test\n"
                "entity_id,name,state,county,technology,nameplate_mw,net_summer_mw,operating_year,vintage,retrieved_at\n")
        for name, state, tech, mw, year in ROWS:
            f.write(f"eia860m:{name},{name},{state},Alpha,{tech},{mw},{mw},{year},2026-10,2026-12-05T00:00:00Z\n")


class Added(unittest.TestCase):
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

    def test_pc03_wording(self):
        card = self.ask("Which three states added the most wind capacity in 2025, and how many MW each?")
        self.assertEqual(card.get("id"), "capacity_states", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual([(n[f"top_{i}_state"], n[f"top_{i}_mw"]) for i in (1, 2, 3)], [("TX", 500.0), ("WY", 400.0), ("OK", 100.0)])
        self.assertEqual((n["us_mw"], n["states"]), (1050.0, 4))
        self.assertEqual(card["subtitle"], "Of the wind generating capacity that began operating in 2025, the most was added in Texas, 500 MW in 2 "
                                           "generators; then Wyoming (400 MW), Oklahoma (100 MW); the country added 1,050 MW in 4 states, 95% of it "
                                           "in these 3 (EIA-860M, October 2026)")
        self.assertIn("a generator that began operating in the year and retired before it is not counted", card["why"])

    def test_operating_now_is_as_before(self):
        n = self.ask("Which three states have the most wind generating capacity operating?")["numbers"]
        self.assertEqual((n["top_1_state"], n["top_1_mw"], n["us_mw"]), ("TX", 1200.0, 2650.0))

    def test_what_stays_refused(self):
        for q, said in (("Which three states added the most wind capacity in 2026?", "2026 is not over"),
                        ("Which three states added the most wind capacity?", "names no year"),
                        ("Which three states have the most wind capacity operating in 2025?", "does not rank the states as of a year named")):
            self.assertIn(said, self.ask(q).get("refusal") or "", q)


if __name__ == "__main__":
    unittest.main()
