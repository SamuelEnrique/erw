"""Chain 910 (session 23105): working gas in storage over the last N report weeks (the twelfth thirty's ne05, "How much did Lower 48
working gas in storage change over the last four weeks reported?", given the latest week alone).

Pinned on a MADE-UP copy of eia_gas_storage_weekly written here: Lower 48 working gas on every Friday from 6 January 2017 to 4 December
2026 is 3,000 Bcf plus the week's number in the year (so each week adds 1 Bcf within a year), but the last five weeks are 3,862, 3,882,
3,858, 3,834 and 3,811. Over the last four weeks: 3,862 to 3,811, a net withdrawal of 51 Bcf; the latest week, 23. A span not held, and
more than 52 weeks, are refused by name; a question with no span reads as before. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

LAST = [3862.0, 3882.0, 3858.0, 3834.0, 3811.0]


def write(folder, drop=None):
    weeks = pd.date_range("2017-01-06", "2026-12-04", freq="7D")
    with open(os.path.join(folder, "eia_gas_storage_weekly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23105): EIA weekly gas storage\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,unit,retrieved_at\n")
        for i, w in enumerate(weeks):
            day = w.strftime("%Y-%m-%d")
            if day == drop:
                continue
            v = LAST[i - len(weeks) + 5] if i >= len(weeks) - 5 else 3000.0 + w.isocalendar()[1]
            f.write(f"eia:NW2_EPG0_SWO_R48_BCF,working_gas,{day}T00:00:00Z,{v},Bcf,2026-12-15T12:00:00Z\n")


class TheWeeks(unittest.TestCase):
    def ask(self, question, drop=None):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write(d, drop)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_ne05_and_another_wording(self):
        for q in ("How much did Lower 48 working gas in storage change over the last four weeks reported?",
                  "How much natural gas was withdrawn from US storage over the past 4 weeks?"):
            card = self.ask(q)
            self.assertEqual(card.get("id"), "gas_storage_week", card.get("refusal"))
            self.assertTrue(card["reproduced"]["python_all_matched"])
            n = card["numbers"]
            self.assertEqual((n["span_start_week"], n["span_start_bcf"], n["span_change_bcf"]), ("2026-11-06", 3862.0, -51.0), q)
            self.assertEqual(card["subtitle"], "Over the 4 report weeks to 2026-12-04, working gas in Lower 48 storage fell from 3,862 billion cubic "
                                               "feet in the week of 2026-11-06 to 3,811, a net withdrawal of 51 Bcf; in the latest week alone, a "
                                               "net withdrawal of 23 Bcf", q)

    def test_a_span_not_held_and_one_too_long_are_refused(self):
        card = self.ask("How much did working gas in storage change over the last four weeks?", drop="2026-11-06")
        self.assertIn("(2026-11-06) is not held, so the change over 4 weeks is not given", card.get("refusal") or "")
        card = self.ask("How much did working gas in storage change over the last 60 weeks?")
        self.assertIn("more than 52 report weeks", card.get("refusal") or "")

    def test_no_span_reads_as_before(self):
        card = self.ask("How much did US gas storage change in the latest week?")
        self.assertEqual(card["subtitle"], "In the week of 2026-12-04, working gas in Lower 48 storage fell from 3,834 to 3,811 billion cubic feet, "
                                           "a net withdrawal of 23 Bcf")
        self.assertNotIn("span_change_bcf", card["numbers"])


if __name__ == "__main__":
    unittest.main()
