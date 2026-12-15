"""Chain 910 (session 23124): the reserve margin of two summers set against each other (the thirteenth thirty's ob04, "In ERCOT's capacity
reports, how did the planning reserve margin for summer 2025 compare with the one shown for summer 2024?", refused as naming two years).

Two years are read from the latest report held when it covers both, the later against the earlier; when it does not, the refusal names the
report and the years it covers. On session 23108's MADE-UP table (a report posted 1 December 2028 with summers 2029, 10.0%, and 2030,
20.0%; an older report posted 1 June 2028). No warehouse table, no network and no model.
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
from test_session23108_research_reserve_margin_mw import write  # noqa: E402


class TwoSummers(unittest.TestCase):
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

    def test_two_summers_the_report_covers(self):
        card = self.ask("In ERCOT's capacity report, how did the planning reserve margin for summer 2030 compare with summer 2029?")
        self.assertEqual(card.get("id"), "ercot_reserve_margin", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertAlmostEqual(card["numbers"]["margin_change_pp"], 10.0)
        self.assertTrue(card["subtitle"].startswith("ERCOT's Capacity, Demand and Reserves report posted 1 December 2028, the latest the warehouse "
                                                    "holds, gives summer 2030 a planning reserve margin of 20.0% at the peak load hour, against "
                                                    "10.0% for summer 2029: 10.0 percentage points higher"), card["subtitle"])

    def test_ob04_years_the_report_does_not_cover(self):
        card = self.ask("In ERCOT's capacity reports, how did the planning reserve margin for summer 2028 compare with the one shown for "
                        "summer 2027?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("the latest of ERCOT's Capacity, Demand and Reserves reports the warehouse holds, posted 1 December 2028, covers summer "
                      "2029 to 2030; summer 2027 and 2028 are not in it (this answer reads the latest report only; 1 earlier one is held)",
                      card["refusal"])

    def test_one_year_is_as_before(self):
        card = self.ask("What reserve margin does ERCOT's capacity report give for summer 2030?")
        self.assertEqual(card["numbers"]["seasons"], 1)
        self.assertNotIn("margin_change_pp", card["numbers"])


if __name__ == "__main__":
    unittest.main()
