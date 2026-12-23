"""Session 30030 (chain 970, rows C990-32, C990-33 and C990-40): the event files leave out the hours that did not happen.

The Mid-Atlantic's "highest hour" of spring 2020 was 215,682 MW, between 73,999 and 68,741: an hour already on the ERW's
own list (docs/methods/impossible_hours.md). demand_doc screened its hours and event_doc did not.
"""

import glob
import json
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
for d in ("derived", "connectors"):
    sys.path.insert(0, os.path.join(ROOT, "warehouse", d))

import region_files as rf  # noqa: E402


def events():
    for f in sorted(glob.glob(os.path.join(ROOT, "site", "data", "regions", "events", "*.json"))):
        with open(f, encoding="utf-8") as h:
            yield json.load(h)


class TheBuilder(unittest.TestCase):
    def setUp(self):
        ix = pd.date_range("2022-12-01", "2022-12-31", freq="h", tz="UTC")
        self.flat = pd.Series(1000.0, index=ix)
        self.bad = pd.Timestamp("2022-12-23T05:00Z")
        self.keys = {"demand_mw": self.flat.copy(), "net_generation_mw": self.flat.copy(), "net_imports_mw": self.flat * 0,
                     "gen": {s: self.flat / 10 for s in rf.SOURCES}}

    def test_a_bad_hour_is_a_blank_and_is_named(self):
        self.keys["net_generation_mw"][self.bad] = 9000.0
        keys, left = rf.screened_region(self.keys)
        self.assertTrue(pd.isna(keys["net_generation_mw"][self.bad]))
        self.assertEqual(keys["demand_mw"].isna().sum(), 0)
        self.assertTrue(all(pd.isna(v[self.bad]) and v.isna().sum() == 1 for v in keys["gen"].values()))
        doc = rf.event_doc(dict(event="t", title="t", start="2022-12-22", end="2022-12-24", baseline="b", years_back=None, offsets=[7]),
                           {"MIDA": keys}, {}, {"MIDA": left})
        self.assertEqual(doc["left_out"], [{"region": "MIDA", "variable": "net_generation_mw", "ts_utc": "2022-12-23T05:00:00Z"}])
        self.assertEqual(doc["regions"]["MIDA"]["net_generation_mw"].count(None), 1)

    def test_a_blank_as_printed_is_not_counted_as_left_out(self):
        self.keys["demand_mw"][self.bad] = float("nan")
        _, left = rf.screened_region(self.keys)
        self.assertEqual(len(left["demand_mw"]), 0)


class TheFiles(unittest.TestCase):
    def test_each_file_says_what_it_left_out(self):
        n = 0
        for d in events():
            start = pd.Timestamp(d["hours"]["start"])
            for x in d["left_out"]:
                n += 1
                i = int((pd.Timestamp(x["ts_utc"]) - start) / pd.Timedelta(hours=1))
                if 0 <= i < d["hours"]["n"]:
                    self.assertIsNone(d["regions"][x["region"]][x["variable"]][i], (d["event"], x))
        self.assertGreater(n, 0)

    def test_no_region_peaks_at_an_hour_that_stands_alone(self):
        for d in events():
            for r, v in d["regions"].items():
                s = [x for x in v["demand_mw"] if x is not None]
                if s:
                    top = v["demand_mw"].index(max(s))
                    near = [x for x in v["demand_mw"][max(0, top - 2):top] + v["demand_mw"][top + 1:top + 3] if x is not None]
                    if near:
                        self.assertLess(max(s), 1.4 * max(near), (d["event"], r))

    def test_the_method_lists_every_hour(self):
        with open(os.path.join(ROOT, "docs", "methods", "impossible_hours.md"), encoding="utf-8") as f:
            method = f.read()
        for d in events():
            for x in d["left_out"]:
                self.assertIn(x["ts_utc"][:16] + "Z", method, x)


if __name__ == "__main__":
    unittest.main()
