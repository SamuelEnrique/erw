"""Chain 910 (session 23135): EIA-860M generators, or plants, of a size (the thirteenth thirty's ob02, "How many solar generators of 100 MW
or more began operating in Arizona in 2025, and how many MW do they total?", given no answer: a size was the answer's AVOID).

Pinned on a MADE-UP eia860m_operating_generators written here (every row invented), Arizona solar that began operating in 2025: plant 1
one generator of 300 MW; plant 2 two generators of 80 and 60 MW (140 MW together); plant 3 one of 100 MW; plant 4 one of 0.5 MW; and one
of 2024 (250 MW) and a wind generator of 2025 (200 MW), neither read. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

ROWS = [("1", "A", "Solar Photovoltaic", 300, 2025), ("2", "A", "Solar Photovoltaic", 80, 2025), ("2", "B", "Solar Photovoltaic", 60, 2025),
        ("3", "A", "Solar Photovoltaic", 100, 2025), ("4", "A", "Solar Photovoltaic", 0.5, 2025), ("5", "A", "Solar Photovoltaic", 250, 2024),
        ("6", "A", "Onshore Wind Turbine", 200, 2025)]


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23135)\n# Retrieved: 20261215T000000Z (UTC) by a test\n"
                "entity_id,name,state,technology,nameplate_mw,net_summer_mw,operating_year,vintage,retrieved_at\n")
        for plant, gen, tech, mw, year in ROWS:
            f.write(f"eia860:{plant}:{gen},Plant {plant},AZ,{tech},{mw},{mw},{year},2026-10,2026-12-15T00:00:00Z\n")


class Size(unittest.TestCase):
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

    def test_ob02_wording(self):
        card = self.ask("How many solar generators of 100 MW or more began operating in Arizona in 2025, and how many MW do they total?")
        self.assertEqual(card.get("id"), "capacity_by_technology", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "In Arizona, 2 solar generators of 100 MW or more began operating in 2025 and were still operating in "
                                           "October 2026, 400 MW of nameplate capacity in all, at 2 plants (EIA-860M); of all 5 solar generators "
                                           "that began operating in 2025, 540 MW")

    def test_plants_sum_their_generators(self):
        n = self.ask("How many solar farms of at least 100 MW began operating in Arizona in 2025?")["numbers"]
        self.assertEqual((n["plants"], n["generators"], n["nameplate_mw"]), (3, 4, 540))

    def test_under_and_over(self):
        card = self.ask("How many MW of solar generators under 5 MW began operating in Arizona in 2025?")
        self.assertTrue(card["subtitle"].startswith("In Arizona, 1 solar generator under 5 MW began operating in 2025 and was still operating in "
                                                    "October 2026, 0.5 MW"), card["subtitle"])
        self.assertEqual(self.ask("How many solar generators larger than 100 MW began operating in Arizona in 2025?")["numbers"]["generators"], 1)

    def test_a_size_with_no_bound_and_none_meeting_it_are_refused_by_name(self):
        self.assertIn("names 100 MW with no \"or more\" or \"or less\"",
                      self.ask("How many solar generators of 100 MW began operating in Arizona in 2025?").get("refusal") or "")
        self.assertIn("none of the 5 solar generators read in Arizona is of 1,000 MW or more",
                      self.ask("How many solar generators of 1,000 MW or more began operating in Arizona in 2025?").get("refusal") or "")

    def test_no_size_is_as_before(self):
        n = self.ask("How many MW of solar generators began operating in Arizona in 2025?")["numbers"]
        self.assertEqual((n["generators"], n["nameplate_mw"]), (5, 540.5))
        self.assertNotIn("plants", n)


if __name__ == "__main__":
    unittest.main()
