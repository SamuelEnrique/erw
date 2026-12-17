"""Chain 910 (session 23115): the generator card reads "GW" and "add" (the twelfth thirty's nc01, "How many GW of utility-scale solar did the
US add in 2025, against 2024?", given no answer: "GW" was not one of its capacity words and "add" not one of its words for began operating),
and a question asked in GW is given the GW beside the MW.

On session 23020's MADE-UP generator table: US solar that began operating in 2025 is 220 MW (S1, S2, C1), in 2019 400 MW (S3).
No warehouse table, no network and no model.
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
from test_session23020_research_capacity_began import table  # noqa: E402


class GwAndAdd(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_nc01_two_years_side_by_side_in_gw(self):
        card = self.ask("How many GW of utility-scale solar did the US add in 2025, against 2019?")
        self.assertTrue(card["reproduced"]["python_all_matched"], card.get("refusal"))
        self.assertEqual(card["numbers"]["sides_apart"], 180)
        self.assertIn("220 MW (0.2 GW) of solar generating capacity (nameplate) in the US began operating in 2025", card["subtitle"])
        self.assertIn("400 MW (0.4 GW) of solar generating capacity (nameplate) in the US began operating in 2019", card["subtitle"])

    def test_one_year_and_mw_asked_reads_as_before(self):
        card = self.ask("How many GW of solar did Texas add in 2019?")
        self.assertEqual(card.get("id"), "capacity_by_technology", card.get("refusal"))
        self.assertTrue(card["subtitle"].startswith("400 MW (0.4 GW) of solar generating capacity (nameplate) in Texas began operating in 2019"),
                        card["subtitle"])
        self.assertTrue(self.ask("How many MW of solar began operating in Texas in 2025?")["subtitle"].startswith("150 MW of solar"))


if __name__ == "__main__":
    unittest.main()
