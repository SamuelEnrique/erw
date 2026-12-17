"""Chain 910 (session 23106): ERCOT's large load observed running, its latest report against the report a year before (the twelfth thirty's
nd04, "How many MW of large loads were observed running in ERCOT in its latest report, against the report a year before?", given the latest
alone).

Pinned on test 23096's MADE-UP copy of ercot_large_load_status (reports of 10 January 2024, 20 December 2024, 1 February 2025 and 15
January 2026; observed running 100 MW above the joint peak in each): 15 January 2026 against 1 February 2025, 1,400 MW running against
1,000, up 400 MW, 348 days; together at the peak 1,300 against 900; approved 2,600 against 2,000. The approved MW asked against a year
before is the growth sentence; the MW asked with no year reads as before. No warehouse table, no network and no model.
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
from test_session23096_research_large_load_growth import write_table  # noqa: E402


class TheRunningYear(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "large_loads_texas_peak_share", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        return card

    def test_nd04_and_another_wording(self):
        for q in ("How many MW of large loads were observed running in ERCOT in its latest report, against the report a year before?",
                  "How many megawatts of large load were operating on ERCOT's grid in its latest report, and a year earlier?"):
            card = self.ask(q)
            n = card["numbers"]
            self.assertEqual((n["nonsimultaneous_latest_mw"], n["nonsimultaneous_earlier_mw"], n["observed_change_mw"]), (1400.0, 1000.0, 400.0), q)
            self.assertEqual(card["subtitle"], "In ERCOT's report of 2026-01-15, the newest the ERW holds, 1,400 MW of large load was observed running "
                                               "(each load's own highest hour, summed), up 400 MW from 1,000 MW in the report of 2025-02-01, 348 days "
                                               "before; together, at their highest hour, 1,300 MW against 900 MW; approved to energize, 2,600 MW "
                                               "against 2,000 MW", q)

    def test_the_approved_mw_against_a_year_before_is_the_growth(self):
        card = self.ask("How many MW of large loads had ERCOT approved to energize in its latest report, against a year earlier?")
        self.assertTrue(card["subtitle"].startswith("In ERCOT's report of 2026-01-15, the newest the ERW holds, 2,600 MW of large load was approved "
                                                    "to energize, up 600 MW (30.0%)"), card["subtitle"])

    def test_no_year_reads_as_before(self):
        card = self.ask("How many MW of large load were observed running in ERCOT's latest report?")
        self.assertEqual(card["subtitle"], "In ERCOT's report of 2026-01-15, the newest the ERW holds, 2,600 MW of large load was approved to "
                                           "energize and 1,400 MW was observed running (each load's own highest hour, summed); together, at "
                                           "their highest hour, 1,300 MW")


if __name__ == "__main__":
    unittest.main()
