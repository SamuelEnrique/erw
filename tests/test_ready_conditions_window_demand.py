"""Ready branch wip/ready-conditions-window-demand (session 11416, chain 770 part C): the grid views' second audit of 28
November, finding 6 (docs/reviews/grid-views-model-audit-2026-11-28.md), made real for Samuel's ruling. /conditions'
"newest 35 days" are 35 local days ending on the grid's last day of demand, not the build's UTC day less 35 days to that
day (36 days whose last held no row). Carries over tests/test_audit_gridviews_6.py (branch wip/audit-gridviews-6), now
asserting the new rule.

Measured on the files built 2026-11-28T03:11:13Z (runs/c770/11416/conditions_window.py): every grid's window moves from
2026-10-24 to 2026-11-28 (36 days) to 2026-10-23 to 2026-11-26 (35 days); no glance figure moves on any grid. The page
files are rebuilt at landing by the desk (this machine does not hold eia930_ba_demand_hourly)."""
import datetime as dt
import json
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIR = os.path.join(ROOT, "site", "data", "conditions")
OPS = ["caiso", "ercot", "spp", "miso", "pjm", "nyiso", "isone"]
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import conditions_page as cp  # noqa: E402


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as fh:
        return fh.read()


class TheRule(unittest.TestCase):
    COLS = ["day", "demand_peak", "forecast_peak"]

    def test_ends_on_the_last_day_of_demand(self):
        rows = [["2026-11-%02d" % d, 100.0 if d <= 26 else None, 90.0 if d <= 27 else None] for d in range(1, 29)]
        today = pd.Timestamp("2026-11-28")
        self.assertEqual(cp.recent_window(self.COLS, rows, today), ("2026-10-23", "2026-11-26"))

    def test_with_no_demand_it_ends_on_the_build_day(self):
        rows = [["2026-11-01", None, 90.0]]
        self.assertEqual(cp.recent_window(self.COLS, rows, pd.Timestamp("2026-11-28")), ("2026-10-25", "2026-11-28"))

    def test_the_builder_uses_it(self):
        b = src("warehouse", "derived", "conditions_page.py")
        self.assertIn("RECENT_DAYS = 35", b)
        self.assertIn("recent = recent_window(cols, rows, today)", b)
        self.assertNotIn("recent = (str((today - pd.Timedelta(days=RECENT_DAYS)).date()), str(today.date()))", b)
        self.assertIn("ending on the grid's last day of demand", src("docs", "methods", "grid_conditions.md"))


@unittest.skipUnless(os.path.exists(os.path.join(DIR, "index.json")), "the conditions files are not in this checkout")
class TheFiles(unittest.TestCase):
    def test_35_days_ending_on_the_last_day_of_demand(self):
        with open(os.path.join(DIR, "index.json"), encoding="utf-8") as fh:
            built = json.load(fh)["built"]
        for op in OPS:
            with open(os.path.join(DIR, op + ".json"), encoding="utf-8") as fh:
                f = json.load(fh)
            rec = [w for w in f["windows"] if w["id"] == "recent"][0]
            i = f["daily_columns"].index("demand_peak")
            last = max(r[0] for r in f["daily"] if r[i] is not None)
            s, e = cp.recent_window(f["daily_columns"], f["daily"], pd.Timestamp(built[:10]))
            self.assertEqual(e, last, op)
            self.assertEqual((dt.date.fromisoformat(e) - dt.date.fromisoformat(s)).days + 1, 35, op)
            if rec["end"] == built[:10]:
                # the files built before this branch (the desk rebuilds them at landing): the old window, 36 days
                self.assertEqual((dt.date.fromisoformat(rec["end"]) - dt.date.fromisoformat(rec["start"])).days + 1, 36, op)
                if built.startswith("2026-11-28T03:11"):
                    self.assertEqual((s, e), ("2026-10-23", "2026-11-26"), op)
            else:
                self.assertEqual((rec["start"], rec["end"]), (s, e), op)


if __name__ == "__main__":
    unittest.main()
