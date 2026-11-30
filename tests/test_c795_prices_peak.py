"""A hub's page, on-peak and off-peak (ranked entry 98, decided by chain 795 on 29 November 2026:
docs/reviews/rulings-decided-2026-11-29.md). Energy Research Warehouse (ERW). The page writes no rule of its own: the price
board's code (warehouse/derived/price_board.py, is_peak and nerc_holidays) writes its calendar to
site/data/peak_calendar.json, and the page's split (site/lib/peakblock.ts) is held here equal to is_peak for every hour of
the calendar's grids over a year that has both daylight saving days and every holiday, and for every quarter hour of two
weeks around Thanksgiving.

    python -m pytest -q tests/test_c795_prices_peak.py
"""
import json
import os
import subprocess
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import price_board as pb  # noqa: E402


class TheCalendarIsTheBoards(unittest.TestCase):
    def test_the_file_is_what_the_code_writes(self):
        with open(os.path.join(SITE, "data", "peak_calendar.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f), pb.peak_calendar())

    def test_the_block(self):
        c = pb.peak_calendar()
        self.assertEqual(c["peak_hours"], list(range(6, 22)))
        self.assertEqual({g: v["peak_days"] for g, v in c["grids"].items() if 5 in v["peak_days"]}, {"CAISO": [0, 1, 2, 3, 4, 5]})
        self.assertIn("2026-11-26", c["holidays"])
        self.assertNotIn("2026-11-11", c["holidays"])          # Veterans Day is not a NERC holiday
        self.assertEqual(len([h for h in c["holidays"] if h.startswith("2026")]), 6)

    def test_the_page_writes_no_rule_of_its_own(self):
        lib = open(os.path.join(SITE, "lib", "peakblock.ts"), encoding="utf-8").read()
        self.assertIn('from "@/data/peak_calendar.json"', lib)
        self.assertNotRegex(lib, r"\bh(our)? ?(>=|<) ?\d")
        page = open(os.path.join(SITE, "app", "prices", "[entity]", "page.tsx"), encoding="utf-8").read()
        self.assertIn("splitPeak(daRows, m.iso)", page)
        self.assertIn('data-peak-mean=', page)

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_the_pages_split_is_the_boards(self):
        lines, want = [], []
        hours = pd.date_range("2026-01-01", "2027-01-05", freq="h", tz="UTC")
        quarters = pd.date_range("2026-11-20", "2026-12-04", freq="15min", tz="UTC")
        hol = pb.nerc_holidays(range(2024, 2030))
        for iso in pb.AI:
            for idx in (hours, quarters):
                local = pd.Series(idx.tz_convert(pb.TZ[iso]))
                for t, p in zip(idx, pb.is_peak(local, iso, hol)):
                    lines.append(f"{pb.LABEL[iso]} {t.strftime('%Y-%m-%dT%H:%M:%SZ')}")
                    want.append("1" if p else "0")
        out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "scripts/peak-split.mjs"], cwd=SITE,
                             input="\n".join(lines) + "\n", capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        got = out.stdout.split()
        self.assertEqual(len(got), len(want))
        self.assertEqual([x for x, g, w in zip(lines, got, want) if g != w][:5], [])
        self.assertGreater(want.count("1"), 20000)


if __name__ == "__main__":
    unittest.main()
