"""Ready branch wip/ready-allgrids-nw-members (session 11416, chain 770 part C): the All grids audit of 28 November,
finding 1 (docs/reviews/allgrids-model-audit-2026-11-28.md), made real for Samuel's ruling. A region's sum counts each
member over the hours it reports: inside its own span (first hour held to last), when it reports 90 percent of that
span's hours. Until now a member needed 90 percent of the whole span's hours, so WACM and WAUW (retired 1 April 2026) and
BHBA and SWPW (begun that day) left the Northwest's peak, growth and imports. Carries over tests/test_audit_allgrids_1.py
(branch wip/audit-allgrids-1): its gap holds on the files built before this branch and closes once the desk rebuilds.

Measured: on the files built 2026-11-28T14:10:23Z the Northwest's 2025 peak counting WACM and WAUW is 64,107 MW against
58,784, the highest month of 2025 in its trend (+9.1 percent). The period's own figures need the demand table, which this
machine does not hold (data request 94): the page files are rebuilt at landing by the desk."""
import json
import os
import sys
import unittest

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import siting_regions as sr  # noqa: E402

BEFORE = "2026-11-28T14:10:23Z"


def load(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return json.load(fh)


def frame(spec, n=100):
    ts = pd.date_range("2025-01-01", periods=n, freq="h", tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = []
    for ba, (a, b, v) in spec.items():
        for i in range(a, b):
            rows.append((ba, ts[i], float(v)))
    return pd.DataFrame(rows, columns=["ba", "ts_utc", "v"])


class TheRule(unittest.TestCase):
    def test_a_member_that_retires_and_one_that_begins_are_counted_over_their_hours(self):
        # A every hour; B retires at hour 50; C begins at hour 50 (as WACM and BHBA on 1 April 2026)
        f = frame({"A": (0, 100, 10), "B": (0, 50, 5), "C": (50, 100, 7)})
        s = sr.members_sum(f, ["A", "B", "C"])
        self.assertEqual(len(s), 100)
        self.assertEqual(list(s.v[:50]), [15.0] * 50)
        self.assertEqual(list(s.v[50:]), [17.0] * 50)

    def test_a_member_missing_an_hour_inside_its_span_drops_the_hour(self):
        f = frame({"A": (0, 100, 10), "B": (0, 50, 5)})
        f = f[~((f.ba == "B") & (f.ts_utc == f.ts_utc[f.ba == "B"].iloc[10]))]
        s = sr.members_sum(f, ["A", "B"])
        self.assertEqual(len(s), 99)

    def test_a_member_that_barely_files_inside_its_span_is_left_out(self):
        f = frame({"A": (0, 100, 10), "B": (0, 100, 5)})
        drop = f[(f.ba == "B")].index[1:-1:2]    # B reports about half of its own span
        s = sr.members_sum(f.drop(index=drop), ["A", "B"])
        self.assertEqual(len(s), 100)
        self.assertTrue(np.all(s.v.values == 10.0))

    def test_the_note_says_it(self):
        with open(os.path.join(ROOT, "docs", "methods", "siting_regions.md"), encoding="utf-8") as fh:
            self.assertIn("each member over the hours it reports", fh.read())


class TheFiles(unittest.TestCase):
    def setUp(self):
        self.idx = load("site", "data", "siting", "regions", "index.json")
        if self.idx.get("example"):
            self.skipTest("the files are the contract's examples")
        self.nw = load("site", "data", "siting", "regions", "region-nw.json")

    def test_the_northwest_2025(self):
        pk = self.nw["sections"]["tightness"]["peak_mw"]
        months = dict(zip(pk["trend"]["months"], pk["trend"]["v"]))
        m2025 = max(v for m, v in months.items() if m.startswith("2025-") and v is not None)
        y2025 = dict(zip(pk["years"]["years"], pk["years"]["v"]))["2025"]
        if self.nw["built"] == BEFORE:
            # built before this branch: the year counts WACM and WAUW, the period's months do not
            self.assertEqual((m2025, y2025), (58784.0, 64107.0))
            self.assertAlmostEqual((y2025 - m2025) / m2025 * 100, 9.06, places=1)
        else:
            # rebuilt on this branch: the year and its months count the same members
            self.assertLessEqual(abs(m2025 - y2025), 0.5)
            self.assertGreaterEqual(pk["v"], y2025 - 0.5)


if __name__ == "__main__":
    unittest.main()
