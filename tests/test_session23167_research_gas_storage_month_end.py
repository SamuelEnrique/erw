"""Chain 910 (session 23167): working gas in storage at the end (or start) of a month, read as its last (or first) report week (the fifteenth
thirty's qc03, "How much working gas was in storage in the Lower 48 at the end of October 2025, against a year earlier?", refused as a month).

On session 23105's MADE-UP table (written by that test's own function): Lower 48 working gas on every Friday from 6 January 2017 is 3,000 Bcf
plus the week's ISO number in its year. The last report week of October 2025 is Friday 31 October (week 44, 3,044 Bcf), and the week 364 days
before it 1 November 2024 (week 44, 3,044). The first of April 2025 is the 4th (week 14, 3,014); the end of 2024 is 27 December (week 52,
3,052). No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "warehouse", "analysis", "research"))
sys.path.insert(0, HERE)
import engine  # noqa: E402
from test_session23105_research_gas_storage_weeks import write  # noqa: E402


class MonthEnd(unittest.TestCase):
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

    def test_qc03_wording(self):
        card = self.ask("How much working gas was in storage in the Lower 48 at the end of October 2025, against a year earlier?")
        self.assertEqual(card.get("id"), "gas_storage_week", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["latest_week"], n["latest_bcf"], n["year_before_week"], n["year_before_bcf"]), ("2025-10-31", 3044.0, "2024-11-01", 3044.0))
        self.assertIn("a year before (3,044 Bcf in the week of 2024-11-01)", card["subtitle"])
        self.assertIn("\"The end of October 2025\" is read as the last report week dated in October 2025, the week ending 2025-10-31", card["why"])

    def test_start_of_a_month_and_end_of_a_year(self):
        self.assertEqual(self.ask("How much working gas was in Lower 48 storage at the start of April 2025?")["numbers"]["latest_week"], "2025-04-04")
        n = self.ask("How much working gas was in Lower 48 storage at the end of 2024?")["numbers"]
        self.assertEqual((n["latest_week"], n["latest_bcf"]), ("2024-12-27", 3052.0))

    def test_a_month_alone_stays_refused(self):
        card = self.ask("How much working gas was in Lower 48 storage in October 2025?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("names a month or a year, not a week", card["refusal"])


if __name__ == "__main__":
    unittest.main()
