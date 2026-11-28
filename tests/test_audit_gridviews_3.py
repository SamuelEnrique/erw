"""Session 11410 (the grid views' second audit, finding 3): which edition of each figure the two pages draw.

/congestion said "the operators' figures as published" and /conditions "every strip is a published figure", and neither
said which edition. The code: grid_congestion.py and grid_outages.py read a day again only while it is within four days
of the run (`stale`), then reuse the saved copy, so a correction posted later is not taken; SPP's prices reposted after
Winter Storm Uri are not read (the method note's decision 9). EIA-930 demand is the table's `value`, EIA's adjusted series
(after its checks and imputation) where EIA prints one, else as reported, and each build reads EIA's newest files, so a
past day can change. Between the page files of 20 and 28 November 2026 nothing before November changed on either page.

The first class shows the code and the files (passes on main). The second holds the words (fails on main).
"""
import json
import os
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def at(rev, path):
    try:
        out = subprocess.run(["git", "-C", ROOT, "show", f"{rev}:{path}"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return json.loads(out.stdout.decode("utf-8"))


class TheEditionInTheCode(unittest.TestCase):
    def test_a_day_is_read_again_for_four_days_then_kept(self):
        c = src("warehouse", "connectors", "grid_congestion.py")
        self.assertIn("pd.Timedelta(days=4)", c)
        self.assertIn('fresh=stale(d)', c)
        self.assertIn("fresh = stale(m1 - pd.Timedelta(days=1))", c)
        self.assertIn("fresh=gc.stale(", src("warehouse", "connectors", "grid_outages.py"))
        self.assertIn("if offline or not fresh:\n        hit = raw_cached(connector, url)", src("warehouse", "connectors", "iso_prices.py"))

    def test_spp_repriced_hours_are_not_read(self):
        self.assertIn("(a repriced file) not read; the day as first published is", src("warehouse", "connectors", "grid_congestion.py"))

    def test_demand_is_eia_s_adjusted_value_where_printed(self):
        e = src("warehouse", "connectors", "eia930_region_hourly.py")
        self.assertIn("`value` is the adjusted value where EIA prints one, else the reported value", e)
        self.assertIn("EIA's published series after its own checks and imputation", src("docs", "methods", "eia930_region_hourly.md"))

    def test_nothing_before_november_changed_between_the_builds_of_20_and_28_november(self):
        old = at("3b1ad41e8", "site/data/conditions/ercot.json")
        new = at("15511cb2e", "site/data/conditions/ercot.json")
        if old is None or new is None:
            self.skipTest("the two builds are not in this clone")
        nd = {r[0]: r for r in new["daily"]}
        same = [r == nd[r[0]] for r in old["daily"] if r[0] < "2026-11-01" and r[0] in nd]
        self.assertGreater(len(same), 3000)
        self.assertTrue(all(same))


class TheWordsSayWhichEdition(unittest.TestCase):
    def test_congestion(self):
        d = src("site", "app", "congestion", "Decisions.tsx")
        self.assertIn("Which edition: each operating day is read again on each run for about four days after it, then kept as read, so a correction an operator posts later is not taken", d)
        self.assertIn("those days stand as SPP first published them", d)
        self.assertIn("Which edition, for every day:", src("docs", "methods", "grid_congestion.md"))

    def test_conditions(self):
        d = src("site", "app", "conditions", "Decisions.tsx")
        self.assertIn("Which edition: demand is EIA's adjusted series", d)
        self.assertIn("so a past day can change when EIA revises it; the forecast is as reported", d)
        self.assertIn("each as last read", d)
        self.assertIn("Which edition: demand is `eia930_ba_demand_hourly`", src("docs", "methods", "grid_conditions.md"))


if __name__ == "__main__":
    unittest.main()
