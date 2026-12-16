"""Chain 910 (session 23201): the change in working gas over a month, read as the report weeks dated in it (the seventeenth thirty's se04, "By
how many Bcf did working gas in Lower 48 storage change over October 2025?", refused as a month, not a week).

On session 23105's MADE-UP table: Lower 48 working gas on every Friday from 6 January 2017 to 4 December 2026 is 3,000 Bcf plus the week's ISO
number in its year (the last five weeks set apart). October 2025's report weeks are the 3rd to the 31st (weeks 40 to 44), the week before
them 26 September (week 39): 3,039 to 3,044, a net injection of 5 Bcf, 1 in the last week. January 2025's are the 3rd to the 31st (weeks 1 to
5), the week before 27 December 2024 (week 52): 3,052 to 3,005, a net withdrawal of 47. No warehouse table, no network and no model.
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


class MonthChange(unittest.TestCase):
    def ask(self, question, drop=None):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write(d, drop=drop)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_se04_wording(self):
        card = self.ask("By how many Bcf did working gas in Lower 48 storage change over October 2025?")
        self.assertEqual(card.get("id"), "gas_storage_week", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["span_start_week"], n["span_start_bcf"], n["latest_week"], n["latest_bcf"], n["span_change_bcf"], n["week_change_bcf"]),
                         ("2025-09-26", 3039.0, "2025-10-31", 3044.0, 5.0, 1.0))
        self.assertEqual(card["subtitle"], "Over October 2025 (the 5 report weeks dated in it, to 2025-10-31), working gas in Lower 48 storage rose "
                                           "from 3,039 billion cubic feet in the week of 2025-09-26 to 3,044, a net injection of 5 Bcf; in its last "
                                           "week alone, a net injection of 1 Bcf")
        self.assertIn("the first ending 2025-10-03 and the last 2025-10-31", card["why"])

    def test_a_withdrawal_across_the_new_year(self):
        sub = self.ask("How much gas was withdrawn from Lower 48 storage during January 2025?")["subtitle"]
        self.assertTrue(sub.startswith("Over January 2025 (the 5 report weeks dated in it, to 2025-01-31), working gas in Lower 48 storage fell from "
                                       "3,052 billion cubic feet in the week of 2024-12-27 to 3,005, a net withdrawal of 47 Bcf"), sub)

    def test_a_month_not_over_and_a_week_missing_are_refused(self):
        self.assertIn("is not over in the table", self.ask("How much did Lower 48 working gas in storage change during December 2026?").get("refusal") or "")
        self.assertIn("the report week before 2025-10-03 is not held",
                      self.ask("By how many Bcf did working gas in Lower 48 storage change over October 2025?", drop="2025-09-26").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
