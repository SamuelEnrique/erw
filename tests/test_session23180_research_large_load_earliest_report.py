"""Chain 910 (session 23180): ERCOT's earliest large-load report held set against its latest (the sixteenth thirty's rf03, "How many MW of large
load had ERCOT approved to energize in its earliest report held, against its latest?", given the latest alone).

On session 23152's MADE-UP ercot_large_load_status (its writer is imported): reports of 1 June 2024 (1,000 MW approved), 10 August 2024
(1,200), 25 June 2025 (2,000) and 1 December 2025 (2,500). So the earliest against the latest is 1,000 against 2,500, up 1,500 MW (150%); the
report about a year before the latest, read when a year is asked, is 10 August 2024. No warehouse table, no network, no model.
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
from test_session23152_research_large_load_two_reports import write_table  # noqa: E402


class EarliestReport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_rf03_wording(self):
        card = self.ask("How many MW of large load had ERCOT approved to energize in its earliest report held, against its latest?")
        self.assertEqual(card.get("id"), "large_loads_texas_peak_share", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["earlier_report"], n["approved_earlier_mw"], n["latest_report"], n["approved_latest_mw"], n["approved_change_mw"],
                          n["approved_change_pct"]), ("2024-06-01", 1000.0, "2025-12-01", 2500.0, 1500.0, 150.0))
        self.assertIn("from 1,000 MW in the report of 2024-06-01, the earliest it holds", card["subtitle"])
        self.assertTrue(card["why"].startswith("The two reports are the earliest and the latest the warehouse holds with both figures, 2024-06-01 "
                                               "and 2025-12-01, of the 4 it holds."), card["why"])

    def test_the_year_before_is_unchanged(self):
        n = self.ask("How much did the MW of large loads ERCOT had cleared to energize grow over the year to its latest report?")["numbers"]
        self.assertEqual((n["earlier_report"], n["approved_change_mw"]), ("2024-08-10", 1300.0))


if __name__ == "__main__":
    unittest.main()
