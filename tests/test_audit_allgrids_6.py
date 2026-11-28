"""Session 11415 (chain 770, part D), finding 6 of docs/reviews/allgrids-model-audit-2026-11-28.md: ERCOT's prices on
the All grids tab (https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions) say they were retrieved before the
end of the period they cover.

ERCOT's price figures cover 1 November 2025 to 31 October 2026 with every hour held (8,760), and their hover says
"retrieved 2026-09-26 00:09 UTC": five weeks before the period ends. The builder writes `retrieved` from the coverage
row's `last_run` (warehouse/metadata/coverage.csv), which for ercot_all_hub_prices_history is 2026-09-26 while the same
row's last hour is 2026-11-28: the table is extended by a run that does not move `last_run`. A siting lead reading the
hover would doubt the figure. No figure is wrong; the date is. For the desk (data request): the date the newest rows
were read, or the table's last hour beside it. The test shows the gap; it passes on the files of 28 November.
"""
import csv
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "site", "data", "siting", "regions")


class ErcotsRetrievalIsBeforeItsPeriodEnds(unittest.TestCase):
    def test_the_hover_date_and_the_hours(self):
        with open(os.path.join(DIR, "op-ercot.json"), encoding="utf-8") as fh:
            f = json.load(fh)
        if f.get("example"):
            self.skipTest("the files are the contract's examples")
        hub = f["sections"]["price"]["hubs"][0]
        self.assertEqual((hub["hub_id"], hub["market"], hub["hours"]["v"]), ("ercot:HB_HUBAVG", "day-ahead", 8760))
        self.assertEqual(hub["mean"]["period"], "2025-11-01..2026-10-31")
        retrieved = f["sources"]["ercot_prices"]["retrieved"]
        if retrieved[:10] >= "2026-11-01":
            self.skipTest("the files carry a retrieval after the period: mended")
        self.assertLess(retrieved[:10], "2026-10-31", "retrieved before the last day the figures cover")

    def test_the_coverage_row_holds_both_dates(self):
        path = os.path.join(ROOT, "warehouse", "metadata", "coverage.csv")
        with open(path, encoding="utf-8", newline="") as fh:
            rows = [r for r in csv.reader(ln for ln in fh if not ln.startswith("#")) if r and r[0] == "ercot_all_hub_prices_history"]
        self.assertEqual(len(rows), 1)
        r = rows[0]
        last_hour = next(x for x in r if x.startswith("2026-11"))
        last_run = next(x for x in r if x.startswith("2026-09-26"))
        self.assertLess(last_run, last_hour)


if __name__ == "__main__":
    unittest.main()
