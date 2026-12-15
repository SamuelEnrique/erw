"""Chain 910 (session 23152): ERCOT's approved-to-energize large load between two reports named by their times (the fourteenth thirty's
pf04, "Between ERCOT's large-load reports of mid-2025 and mid-2026, how many MW were newly approved to energize?", refused for naming 2025).

On a MADE-UP copy of ercot_large_load_status written here (session 23096's columns): reports of 1 June 2024 (1,000 MW approved, 500 at the
joint peak), 10 August 2024 (1,200, 550), 25 June 2025 (2,000, 900) and 1 December 2025 (2,500, 1,000), each with 100 MW more observed
running. The middle of 2024 is 1 June (30 days from 1 July; 10 August, 40 days, is passed over); the middle of 2025 is 25 June. No
warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

REPORTS = {"2024-06-01": (1000, 500), "2024-08-10": (1200, 550), "2025-06-25": (2000, 900), "2025-12-01": (2500, 1000)}
COLUMNS = ["entity", "variable", "ts_utc", "value", "unit", "retrieved_at", "x_document"]


def write_table(folder):
    with open(os.path.join(folder, "ercot_large_load_status.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23152): ERCOT large load status\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLUMNS) + "\n")
        for day, (a, s) in REPORTS.items():
            for var, v in (("approved_to_energize_mw", a), ("observed_simultaneous_peak_mw", s), ("observed_nonsimultaneous_peak_mw", s + 100)):
                f.write(",".join(["ercot:large_load", var, day + "T00:00:00Z", str(v), "MW", "2026-12-15T12:00:00Z", "made-up.pdf"]) + "\n")


class TwoReports(unittest.TestCase):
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

    def test_pf04_wording(self):
        card = self.ask("Between ERCOT's large-load reports of mid-2024 and mid-2025, how many MW were newly approved to energize?")
        self.assertEqual(card.get("id"), "large_loads_texas_peak_share", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "In ERCOT's report of 2025-06-25, 2,000 MW of large load was approved to energize, up 1,000 MW (100.0%) from "
                                           "1,000 MW in the report of 2024-06-01, 389 days before")
        self.assertIn("2024-06-01, the nearest to the middle of 2024 (the next nearest, 2024-08-10, is passed over), and 2025-06-25, the nearest "
                      "to the middle of 2025.", card["why"])
        self.assertIn("the change is the loads newly approved less any taken off the list", card["why"])
        self.assertIn("The warehouse holds 4 reports with both figures.", card["why"])

    def test_months_named(self):
        card = self.ask("How much did the MW of large load ERCOT had approved to energize grow between its reports of June 2024 and December 2025?")
        self.assertEqual((card["numbers"]["approved_change_mw"], card["numbers"]["earlier_report"]), (1500.0, "2024-06-01"))

    def test_what_stays_refused(self):
        for q, said in (("How many MW of large load had ERCOT approved to energize in 2025?", "the question names a year"),
                        ("Between ERCOT's large-load reports of mid-2023 and mid-2025, how many MW were newly approved to energize?",
                         "within 45 days of 1 July 2023"),
                        ("How much did ERCOT's approved large load grow between its reports of March 2025 and December 2025?",
                         "holds 0 reports of ERCOT's dated in March 2025"),
                        ("How much did ERCOT's approved large load grow between its June and December reports?", "names June and no year")):
            self.assertIn(said, self.ask(q).get("refusal") or "", q)


if __name__ == "__main__":
    unittest.main()
