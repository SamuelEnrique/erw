"""Chain 910 (session 23140): batteries of a size, on each battery generator or on each site's batteries summed (the fourteenth thirty's
pa04, "How many battery sites of 20 MW or smaller came online in Texas in 2025, and what is their combined capacity?", given all of Texas's
2025 batteries).

Pinned on a MADE-UP eia860m_operating_generators written here (every row invented): in Texas, 2025, site 1 one battery of 10 MW (20 MWh),
site 2 two batteries of 8 and 9 MW (17 MW together, 30 MWh), site 3 one of 150 MW (300 MWh), site 4 a solar generator of 50 MW (not a
battery); one Texas battery of 2024. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLS = ["entity_id", "name", "state", "balancing_authority", "technology", "nameplate_mw", "energy_capacity_mwh", "operating_year", "vintage",
        "retrieved_at"]
ROWS = [("eia860m:1:B1", "Site One", "TX", "ERCO", "Batteries", "10", "20", "2025"), ("eia860m:2:B1", "Site Two", "TX", "ERCO", "Batteries", "8", "15", "2025"),
        ("eia860m:2:B2", "Site Two", "TX", "ERCO", "Batteries", "9", "15", "2025"), ("eia860m:3:B1", "Site Three", "TX", "ERCO", "Batteries", "150", "300", "2025"),
        ("eia860m:4:PV1", "Site Four", "TX", "ERCO", "Solar Photovoltaic", "50", "", "2025"), ("eia860m:5:B1", "Site Five", "TX", "ERCO", "Batteries", "5", "10", "2024")]


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23140)\n# Retrieved: 20261215T000000Z (UTC) by a test\n" + ",".join(COLS) + "\n")
        for r in ROWS:
            f.write(",".join(list(r) + ["2026-10", "2026-12-15T00:00:00Z"]) + "\n")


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

    def test_sites_summed(self):
        card = self.ask("How many battery sites of 20 MW or smaller came online in Texas in 2025, and what is their combined capacity?")
        self.assertEqual(card.get("id"), "battery_capacity", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "In Texas, 2 battery sites of 20 MW or less (each site's battery generators summed) began operating in 2025 "
                                           "and were still operating in October 2026, 27 MW in all (50 MWh), in 3 battery generators (EIA-860M); of "
                                           "all 4 battery generators that began operating in 2025, 177 MW")

    def test_generators_and_plain(self):
        card = self.ask("How many batteries of 100 MW or more began operating in Texas in 2025?")
        self.assertTrue(card["subtitle"].startswith("In Texas, 1 battery generator of 100 MW or more began operating in 2025 and was still "
                                                    "operating in October 2026, 150 MW in all (300 MWh), at 1 site"), card["subtitle"])
        self.assertTrue(self.ask("How many MW of battery storage began operating in Texas in 2025?")["subtitle"].startswith("177 MW of battery storage"))


if __name__ == "__main__":
    unittest.main()
