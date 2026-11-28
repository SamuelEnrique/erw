"""Session 11410 (the grid views' second audit, finding 6, a figure for Samuel's ruling): /conditions' newest window.

warehouse/derived/conditions_page.py counts "the newest 35 days" from the build's UTC day less 35 days to that day: 36
days. EIA's demand reaches the files a day or two later, so on the files of 28 November 2026 the window runs from
2026-10-24 to 2026-11-28 on every grid, its last day (the build's day) holds no row at all, and 27 November holds the
forecast only (SPP: neither). The other rule, 35 days ending on the last day of demand, would print 2026-10-23 to
2026-11-26 and draw no empty days; every figure of the glance stays the same on every grid on these files. Not made:
the window a reader sees moves. This test shows the rule as it stands (passes on main).
"""
import datetime as dt
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIR = os.path.join(ROOT, "site", "data", "conditions")
OPS = ["caiso", "ercot", "spp", "miso", "pjm", "nyiso", "isone"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as fh:
        return fh.read()


class TheWindowIsCountedFromTheBuildDay(unittest.TestCase):
    def test_the_builder(self):
        b = src("warehouse", "derived", "conditions_page.py")
        self.assertIn("RECENT_DAYS = 35", b)
        self.assertIn("recent = (str((today - pd.Timedelta(days=RECENT_DAYS)).date()), str(today.date()))", b)

    @unittest.skipUnless(os.path.exists(os.path.join(DIR, "index.json")), "the conditions files are not in this checkout")
    def test_36_days_ending_after_the_last_day_of_demand(self):
        with open(os.path.join(DIR, "index.json"), encoding="utf-8") as fh:
            built = json.load(fh)["built"][:10]
        for op in OPS:
            with open(os.path.join(DIR, op + ".json"), encoding="utf-8") as fh:
                f = json.load(fh)
            rec = [w for w in f["windows"] if w["id"] == "recent"][0]
            self.assertEqual(rec["end"], built, op)
            days = (dt.date.fromisoformat(rec["end"]) - dt.date.fromisoformat(rec["start"])).days + 1
            self.assertEqual(days, 36, op)
            i = f["daily_columns"].index("demand_peak")
            last = max(r[0] for r in f["daily"] if r[i] is not None)
            self.assertLess(last, rec["end"], op)


if __name__ == "__main__":
    unittest.main()
