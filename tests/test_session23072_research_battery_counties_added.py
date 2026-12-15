"""Chain 910 (session 23072): the battery counties answer and the eighth thirty's ja05, "Which Texas counties added the most battery MW
in 2025?", picked by no answer ("added" was in the answer's AVOID). With one year named, the answer now ranks the counties by the batteries
of EIA-860M's latest month whose operating year is that year; without a year, or with a span of years, it refuses by name. Pinned on a
MADE-UP inventory (a pattern, not data), against arithmetic done in the test. No model is called.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_counties as mod  # noqa: E402
from research_common import NoData  # noqa: E402

# (name, state, county, MW, operating year): made up
GENERATORS = [("B1", "TX", "Alpha", 100, 2024), ("B2", "TX", "Alpha", 200, 2025), ("B3", "TX", "Beta", 150, 2025), ("B4", "TX", "Beta", 50, 2025),
              ("B5", "TX", "Gamma", 400, 2023), ("B6", "TX", "Gamma", 30, 2026), ("B7", "TX", "", 20, 2025)]


def write(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23072)\n# Retrieved: 20261205T000000Z (UTC) by a test\n"
                "entity_id,name,state,county,balancing_authority,technology,nameplate_mw,net_summer_mw,energy_capacity_mwh,operating_year,vintage,retrieved_at\n")
        for name, state, county, mw, year in GENERATORS:
            f.write(f"eia860m:{name},{name},{state},{county},ERCO,Batteries,{mw},{mw},{mw * 2},{year},2026-10,2026-12-05T00:00:00Z\n")


def pick(q):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return getattr(engine.pick(q)[0], "NAME", None)


class Added(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write(d)
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "battery_counties", card.get("refusal"))
        return card, card["numbers"]

    def test_the_pick(self):
        self.assertEqual(pick("Which Texas counties added the most battery MW in 2025?"), "battery_counties")
        self.assertEqual(pick("How many MW of batteries came online in Harris County, Texas in 2025?"), "battery_counties")

    def test_the_counties_of_one_year(self):
        card, n = self.ask("Which Texas counties added the most battery MW in 2025?")
        self.assertEqual((n["state_mw"], n["state_generators"], n["counties"], n["no_county_generators"]), (420.0, 4, 2, 1))
        self.assertEqual((n["top_1_county"], n["top_1_mw"], n["top_2_county"], n["top_2_mw"]), ("Alpha", 200.0, "Beta", 200.0))
        self.assertTrue(card["subtitle"].startswith("Of the battery storage operating in Texas in October 2026, the most that began operating in "
                                                    "2025 stands in Alpha County, 200 MW in 1 battery generator EIA-860M lists"), card["subtitle"])
        self.assertIn("is not in the latest month's operating list and is not counted", card["why"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_the_latest_year_so_far(self):
        card, n = self.ask("Which county in Texas added the most battery storage in 2026?")
        self.assertEqual((n["state_mw"], n["top_1_county"]), (30.0, "Gamma"))
        self.assertIn("began operating in 2026 (to October 2026, the latest month held)", card["subtitle"])

    def test_refused_by_name(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d:
            write(d)
            for q, said in (("Which Texas counties added the most battery MW?", "names no year"),
                            ("Which Texas counties added the most battery MW in 2024 and 2025?", "more than one year"),
                            ("Which Texas counties added the most battery MW in 2027?", "after it"),
                            ("Which county in Texas had the most battery storage operating in 2023?", "latest month only")):
                with self.assertRaises(NoData, msg=q) as e:
                    mod.compute(d, q)
                self.assertIn(said, str(e.exception), q)


if __name__ == "__main__":
    unittest.main()
