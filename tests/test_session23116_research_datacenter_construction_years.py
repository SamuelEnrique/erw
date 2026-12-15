"""Chain 910 (session 23116): US data center construction spending set calendar year against calendar year (the twelfth thirty's nc03, "How much
did US data center construction spending grow from 2024 to 2025, in dollars and percent?", refused for naming 2024).

Pinned on a MADE-UP copy of census_c30_construction_monthly written here: private data centers, value put in place, USD 1.0 billion each month
of 2017, 1.5 billion each month of 2018, and January to June 2019 at 2.0 billion. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402


def write(folder):
    with open(os.path.join(folder, "census_c30_construction_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23116): construction spending, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n"
                "entity,variable,ts_utc,value,unit,freq,geo,source,retrieved_at\n")
        for y, months, v in ((2017, 12, 1.0e9), (2018, 12, 1.5e9), (2019, 6, 2.0e9)):
            for m in range(1, months + 1):
                f.write(f"census_c30:private:data_center,value_put_in_place,{y}-{m:02d}-01T00:00:00Z,{v},USD,P1M,US,made-up,2026-12-15T12:00:00Z\n")


class TheYears(unittest.TestCase):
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

    def test_nc03_two_years(self):
        card = self.ask("How much did US data center construction spending grow from 2017 to 2018, in dollars and percent?")
        self.assertEqual(card.get("id"), "datacenter_construction_growth", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "US private spending on data center construction was USD 18.0 billion in 2018, USD 6.0 billion (50.0%) more than "
                                           "the USD 12.0 billion of 2017")

    def test_one_year_is_set_against_the_year_before_and_a_part_year_is_refused(self):
        self.assertTrue(self.ask("How much was spent on US data center construction in 2018?")["subtitle"].endswith(
            "(the question names 2018 alone, so it is set against the year before)"))
        self.assertIn("6 of 2019's twelve months", self.ask("How much did data center construction spending grow from 2018 to 2019?").get("refusal") or "")
        self.assertIn("twelve months to 2019-06", self.ask("How fast is US private spending on data center construction growing?")["subtitle"])


if __name__ == "__main__":
    unittest.main()
