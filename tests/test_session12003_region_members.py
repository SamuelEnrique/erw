"""Chain 795 (29 November 2026), the All grids audit of 28 November, finding 1: the rule of a region's sum stays, and the region's
file and panel name the members counted and those left out.

1. The builder's members_kept is members_sum's own rule: the sum over those members alone is the same, and a member under 90
   percent of the hours is left out.
2. The page draws the file's two fields where the file holds them, and the index's members where it does not (the files of 28
   November: the panel reads as it did until the desk's rebuild). A file that holds them holds each member once."""
import json
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import siting_regions as sr  # noqa: E402


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def frame(hours):
    """A made-up region: each authority reports the first n of 100 hours (placeholders of the test's own)."""
    ts = pd.date_range("2026-01-01", periods=100, freq="h").strftime("%Y-%m-%dT%H:%M:%SZ")
    return pd.DataFrame([{"ba": b, "ts_utc": t, "v": 1.0} for b, n in hours.items() for t in ts[:n]])


class TheBuilder(unittest.TestCase):
    def test_the_rule_is_members_sums(self):
        f = frame({"A": 100, "B": 90, "C": 89, "D": 30})
        members = ["D", "C", "B", "A", "E"]
        kept = sr.members_kept(f, members)
        self.assertEqual(kept, ["B", "A"])
        pd.testing.assert_frame_equal(sr.members_sum(f, members), sr.members_sum(f[f.ba.isin(kept)], members))
        self.assertEqual(sr.members_kept(f, ["Z"]), [])

    def test_the_file_takes_both_lists(self):
        b = src("warehouse", "derived", "siting_regions.py")
        self.assertIn('doc["members_counted"] = kept', b)
        self.assertIn('doc["members_left_out"] = [m for m in place["members"] if m not in kept]', b)
        # members_kept leaves members_sum as it is
        self.assertIn("keep = [c for c in w.columns if w[c].notna().sum() >= 0.9 * len(w)]", b)


class ThePage(unittest.TestCase):
    def test_the_panel_draws_the_files_lists_or_the_index_as_it_was(self):
        v = src("site", "app", "cost-of-power", "RegionsSection.tsx")
        self.assertIn('place?.members_counted?.length && place.members_left_out', v)
        self.assertIn('the authorities its demand sums: {place.members_counted.join(", ")}', v)
        self.assertIn('left out of the sum</Tip>: {place.members_left_out.join(", ")}', v)
        self.assertIn('<>; its authorities: {p.members.join(", ")}</>', v)

    def test_a_region_file_that_holds_them_holds_each_member_once(self):
        d = os.path.join(ROOT, "site", "data", "siting", "regions")
        for name in sorted(os.listdir(d)):
            if not name.startswith("region-"):
                continue
            f = json.loads(src("site", "data", "siting", "regions", name))
            if "members_counted" not in f:
                continue          # a file built before chain 795
            self.assertEqual(sorted(f["members_counted"] + f["members_left_out"]), sorted(f["members"]), name)
            if f["code"] == "NW" and f["built"] < "2027-02":
                # BHBA, SWPW, WACM and WAUW report part of the year; the other five report no demand to EIA at all (session 30094)
                self.assertEqual(f["members_left_out"], ["AVRN", "BHBA", "GRID", "GWA", "SWPW", "WACM", "WAUE", "WAUW", "WWA"])


if __name__ == "__main__":
    unittest.main()
