"""Session 11415 (chain 770, part D), finding 1 of docs/reviews/allgrids-model-audit-2026-11-28.md: the Northwest's
peak demand on the All grids tab (https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions) leaves out the
authorities that changed on 1 April 2026.

A region's demand is its members' sum, a member counted when it reports in at least 90 percent of the two years' hours
(docs/methods/siting_regions.md, decision `region-sum`). WACM and WAUW stopped reporting on 1 April 2026 and BHBA and
SWPW began that day (site/data/regions/index.json): none reports 90 percent of November 2024 to October 2026, so the
Northwest's peak, its prior peak, its growth and its imports are summed without any of the four. A year is summed on
that year alone, so the same file's 2025 counts WACM and WAUW: its 2025 peak is 64,107 MW where the highest month of
2025 in its own trend is 58,784 MW. The opened place still lists all 24 members as "its authorities".

A figure: for Samuel's ruling, not for landing. The test shows the gap; it passes on the files of 28 November.
"""
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "site", "data", "siting", "regions")


def load(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return json.load(fh)


class TheNorthwestLeavesOutTheAuthoritiesThatChanged(unittest.TestCase):
    def setUp(self):
        self.idx = load("site", "data", "siting", "regions", "index.json")
        if self.idx.get("example"):
            self.skipTest("the files are the contract's examples")
        self.nw = load("site", "data", "siting", "regions", "region-nw.json")
        self.grid = {b["code"]: b for b in load("site", "data", "regions", "index.json")["bas"]}

    def test_four_members_changed_inside_the_two_years(self):
        place = [p for p in self.idx["places"] if p["id"] == "region-nw"][0]
        for code in ("WACM", "WAUW", "BHBA", "SWPW"):
            self.assertIn(code, place["members"], f"{code} is a member of the Northwest in the index")
        # WACM and WAUW end on 1 April 2026, BHBA and SWPW begin then: each reports about 7 or 17 of the 24 months
        self.assertEqual(self.grid["WACM"]["retired"], "2026-04-01")
        self.assertEqual(self.grid["WAUW"]["retired"], "2026-04-01")
        self.assertTrue(self.grid["BHBA"]["first_hour"].startswith("2026-04-01"))
        self.assertTrue(self.grid["SWPW"]["first_hour"].startswith("2026-04-01"))

    def test_the_year_2025_counts_more_than_the_months_of_2025(self):
        pk = self.nw["sections"]["tightness"]["peak_mw"]
        months = dict(zip(pk["trend"]["months"], pk["trend"]["v"]))
        m2025 = max(v for m, v in months.items() if m.startswith("2025-") and v is not None)
        y2025 = dict(zip(pk["years"]["years"], pk["years"]["v"]))["2025"]
        self.assertEqual(m2025, 58784.0)
        self.assertEqual(y2025, 64107.0)
        gap = y2025 - m2025
        self.assertGreater(gap, 5000, "the year counts members the period's sum leaves out")
        self.assertAlmostEqual(gap / m2025 * 100, 9.06, places=1)

    def test_no_other_place_has_the_gap(self):
        for p in self.idx["places"]:
            if p["id"] == "region-nw":
                continue
            pk = load("site", "data", "siting", "regions", p["file"])["sections"]["tightness"]["peak_mw"]
            if not pk.get("trend") or not pk.get("years"):
                continue
            ms = [v for m, v in zip(pk["trend"]["months"], pk["trend"]["v"]) if m.startswith("2025-") and v is not None]
            y = dict(zip(pk["years"]["years"], pk["years"]["v"])).get("2025")
            if len(ms) == 12 and y is not None:
                self.assertLessEqual(abs(max(ms) - y), 0.5, p["id"])

    def test_the_opened_place_lists_every_member_as_its_authorities(self):
        with open(os.path.join(ROOT, "site", "app", "cost-of-power", "RegionsSection.tsx"), encoding="utf-8") as fh:
            code = fh.read()
        # the panel prints the index's members whole; the file holds no list of the members counted
        self.assertIn("its authorities: {p.members.join(\", \")}", code)
        self.assertNotIn("members_counted", json.dumps(self.nw)[:2000])


if __name__ == "__main__":
    unittest.main()
