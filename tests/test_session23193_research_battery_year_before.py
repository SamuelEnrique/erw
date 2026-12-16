"""Chain 910 (session 23193): the battery MW operating a year before EIA-860M's newest month, rebuilt as storage_buildout_monthly rebuilds
every month (the seventeenth thirty's sa04, "How many MW of battery storage were operating in Texas in EIA's latest monthly inventory,
against a year before?", given the newest month alone).

Pinned on MADE-UP EIA-860M tables written here (every row invented), the newest list of October 2026. Operating in Texas: A 100 MW first
operating in May 2024, B 50 MW in October 2025 (the month itself, so counted), C 30 MW in November 2025 (not yet); D 20 MW in California.
Retired: E 10 MW of Texas, first operating January 2023, retired March 2026 (counted); F 7 MW of Texas, retired October 2025 (gone by its
end, not counted); G 4 MW of Texas in the list of every retirement, first operating January 2019, retired January 2026 (counted); E again in
that list (read once). So at the end of October 2025, Texas held A, B, E and G: 164 MW in 4 generators, 2 of them retired since; now 180 MW
in 3, 16 MW added net of retirements. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

OP_COLS = ["entity_id", "name", "state", "balancing_authority", "technology", "nameplate_mw", "energy_capacity_mwh", "operating_year",
           "operating_month", "vintage", "retrieved_at"]
OP = [("eia860:1:A", "Plant A", "TX", "ERCO", "Batteries", "100", "200", "2024", "5"),
      ("eia860:2:B", "Plant B", "TX", "ERCO", "Batteries", "50", "100", "2025", "10"),
      ("eia860:3:C", "Plant C", "TX", "ERCO", "Batteries", "30", "60", "2025", "11"),
      ("eia860:4:D", "Plant D", "CA", "CISO", "Batteries", "20", "80", "2020", "1")]
RT_COLS = ["entity_id", "name", "state", "balancing_authority", "technology", "nameplate_mw", "operating_year", "operating_month",
           "retirement_date", "vintage", "retrieved_at"]
RT = [("eia860:5:E", "Plant E", "TX", "ERCO", "Batteries", "10", "2023", "1", "2026-03-01"),
      ("eia860:6:F", "Plant F", "TX", "ERCO", "Batteries", "7", "2022", "1", "2025-10-01")]
RT_ALL = [("eia860:7:G", "Plant G", "TX", "ERCO", "Batteries", "4", "2019", "1", "2026-01-01"),
          ("eia860:5:E", "Plant E", "TX", "ERCO", "Batteries", "10", "2023", "1", "2026-03-01")]


def tables(folder):
    for name, cols, rows in (("eia860m_operating_generators", OP_COLS, OP), ("eia860m_retired_generators", RT_COLS, RT),
                             ("eia860m_retired_generators_all", RT_COLS, RT_ALL)):
        with open(os.path.join(folder, name + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910, session 23193)\n# Retrieved: 20261216T000000Z (UTC) by a test\n" + ",".join(cols) + "\n")
            for r in rows:
                f.write(",".join(list(r) + ["2026-10", "2026-12-16T00:00:00Z"]) + "\n")


class YearBefore(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        tables(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_texas_a_year_before(self):
        card = self.ask("How many MW of battery storage were operating in Texas in EIA's latest monthly inventory, against a year before?")
        self.assertEqual(card.get("id"), "battery_capacity", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["generators"], n["nameplate_mw"], n["year_before_generators"], n["year_before_mw"], n["year_before_retired_since"],
                          n["added_mw"]), (3, 180.0, 4, 164.0, 2, 16.0))
        self.assertEqual(card["subtitle"], "In October 2026, 180 MW of battery storage was operating in Texas (3 battery generators EIA-860M lists), "
                                           "360 MWh of energy, 2.00 hours at full power; a year before, at the end of October 2025, 164 MW was "
                                           "operating there (4 battery generators, 2 of them retired since), so 16 MW was added net of retirements, "
                                           "10% more")

    def test_the_us_counts_every_state(self):
        n = self.ask("How many MW of battery storage were operating in the US in the latest month, against twelve months earlier?")["numbers"]
        self.assertEqual((n["nameplate_mw"], n["year_before_mw"]), (200.0, 184.0))

    def test_a_plain_question_and_a_year_keep_their_reading(self):
        self.assertNotIn("a year before", self.ask("How many MW of battery storage were operating in Texas in EIA's latest monthly inventory?")["subtitle"])
        sub = self.ask("How many MW of battery storage were added in Texas in 2025?")["subtitle"]
        self.assertTrue(sub.startswith("80 MW of battery storage in Texas began operating in 2025"), sub)


if __name__ == "__main__":
    unittest.main()
