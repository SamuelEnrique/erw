"""Session 11410 (the grid views' second audit, finding 5): the operator line of the conditions words branch (row 114).

The branch `wip/audit-conditions-words` (head 3d0037e90, requested for landing since 26 November) adds to each operator's
line "EIA's demand is held to <day>; the days after it carry the forecast only." On the page files of 28 November 2026
that is false in two ways: SPP's forecast ends on the same day as its demand (2026-11-26), and the newest window's last
day (2026-11-28, the build's UTC day) holds no row on any grid. Its own test (test_audit_conditions_11.py) failed on
those files with an IndexError. The line now names the last day of the demand and of the forecast.

The first class shows the files (passes on main). The second holds the words (fails on main and on 3d0037e90).
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIR = os.path.join(ROOT, "site", "data", "conditions")
OPS = ["caiso", "ercot", "spp", "miso", "pjm", "nyiso", "isone"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as fh:
        return fh.read()


def ends(op):
    with open(os.path.join(DIR, op + ".json"), encoding="utf-8") as fh:
        f = json.load(fh)
    rec = [w for w in f["windows"] if w["id"] == "recent"][0]
    dc = f["daily_columns"]
    i, j = dc.index("demand_peak"), dc.index("forecast_peak")
    rows = [r for r in f["daily"] if rec["start"] <= r[0] <= rec["end"]]
    last = max((r[0] for r in rows if r[i] is not None), default=None)
    fc = max((r[0] for r in rows if r[j] is not None), default=None)
    return rec, last, fc, rows


@unittest.skipUnless(os.path.exists(os.path.join(DIR, "spp.json")), "the conditions files are not in this checkout")
class TheCasesTheLineMeets(unittest.TestCase):
    def test_each_grid_s_demand_ends_before_the_window(self):
        for op in OPS:
            rec, last, fc, rows = ends(op)
            self.assertLess(last, rec["end"], op)
            self.assertGreaterEqual(fc, last, op)


class TheWordsMeetEachCase(unittest.TestCase):
    def test_the_line(self):
        s = src("site", "app", "conditions", "page.tsx")
        self.assertIn("EIA's demand is held to ${last}; the days after it carry the forecast only.", s)
        self.assertIn("EIA's demand is held to ${last} and its forecast to ${fc}; no demand or forecast is held after ${fc}.", s)
        self.assertIn("EIA's demand and forecast are held to ${last}; no demand or forecast is held after it.", s)
        self.assertIn("if (fc && fc >= end) return", s)


if __name__ == "__main__":
    unittest.main()
