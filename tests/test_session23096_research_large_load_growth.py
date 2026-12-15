"""Chain 910 (session 23096): the growth of ERCOT's approved-to-energize large load (the eleventh thirty's mc05, "How much did the MW of large
loads ERCOT had cleared to energize grow over the year to its latest report?", given the share drawn at the peak), and the card's own
EXAMPLE ("How much of the large load ... was drawing power at its joint peak ...?"), which was given the MW, not the share.

A growth asked leads with the approved MW of the latest report against the report the card already sets beside it (the latest at least
330 days before), the change in MW and percent, and the days between. Pinned on a MADE-UP copy of ercot_large_load_status written here:
reports of 10 January 2024 (1,000 MW approved, 500 at the joint peak), 20 December 2024 (1,500, 600), 1 February 2025 (2,000, 900) and
15 January 2026 (2,600, 1,300), each with 100 MW more observed running. The pair: 15 January 2026 against 1 February 2025, 600 MW, 30%, 348 days. No warehouse table, no network
and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

REPORTS = {"2024-01-10": (1000, 500), "2024-12-20": (1500, 600), "2025-02-01": (2000, 900), "2026-01-15": (2600, 1300)}
COLUMNS = ["entity", "variable", "ts_utc", "value", "unit", "retrieved_at", "x_document"]


def write_table(folder):
    with open(os.path.join(folder, "ercot_large_load_status.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23096): ERCOT large load status\n# Retrieved: 20261215T110000Z (UTC) by a test\n")
        f.write(",".join(COLUMNS) + "\n")
        for day, (a, s) in REPORTS.items():
            for var, v in (("approved_to_energize_mw", a), ("observed_simultaneous_peak_mw", s), ("observed_nonsimultaneous_peak_mw", s + 100)):
                f.write(",".join(["ercot:large_load", var, day + "T00:00:00Z", str(v), "MW", "2026-12-15T11:00:00Z", "made-up.pdf"]) + "\n")


class TheGrowth(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "large_loads_texas_peak_share", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        return card

    def test_mc05_and_two_more_wordings(self):
        for q in ("How much did the MW of large loads ERCOT had cleared to energize grow over the year to its latest report?",
                  "How much has the large load ERCOT approved to energize grown in the last year?",
                  "By how many MW did ERCOT's approved-to-energize large load increase from a year before to its latest report?"):
            card = self.ask(q)
            n = card["numbers"]
            self.assertEqual((n["approved_change_mw"], n["approved_change_pct"], n["days_between"]), (600.0, 30.0, 348), q)
            self.assertEqual(card["subtitle"], "In ERCOT's report of 2026-01-15, the newest the ERW holds, 2,600 MW of large load was approved to "
                                               "energize, up 600 MW (30.0%) from 2,000 MW in the report of 2025-02-01, 348 days before", q)

    def test_the_example_is_given_the_share(self):
        card = self.ask("How much of the large load ERCOT has approved to energize was drawing power at its joint peak, in the latest report and "
                        "a year before?")
        self.assertTrue(card["subtitle"].startswith("In ERCOT's report of 2026-01-15, large loads approved to energize drew 50.0% of their "
                                                    "approved 2,600 MW"), card["subtitle"])

    def test_the_mw_asked_stays_as_it_was(self):
        card = self.ask("How many MW of large loads has ERCOT approved to energize, and how many MW were they drawing at their joint peak?")
        self.assertNotIn(" up 600 MW", card["subtitle"])


if __name__ == "__main__":
    unittest.main()
