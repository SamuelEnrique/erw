"""Chain 1010, item PRI-06 (session 49101): the negative-prices card says "the most" of ERCOT's hubs only.

Energy Research Warehouse (ERW). The card "HOURS BELOW ZERO, HUB BY HUB" (warehouse/analysis/findings/
negative_prices_west.py) draws five hubs: four of ERCOT's and SPP's North hub. Its subtitle read "ERCOT's West hub
still had the most hours below zero in 2025", and the card's own rows give SPP's North hub more: 1,044 hours against
West's 638. The subtitle now begins "Of ERCOT's hubs" and gives SPP North's count beside it.

The test builds the card's words from the card's own committed rows (site/public/findings/
erw_2026_negative_hours_hubs.csv) with the builder's card(), so every figure is counted from the rows; no table of
the warehouse is read. The stored card and its pictures are rewritten by the builder's next run ("needs rebuild").

    python -m unittest tests.test_c1010_pri06 -v
"""

import csv
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FINDINGS = os.path.join(ROOT, "warehouse", "analysis", "findings")
ROWS = os.path.join(ROOT, "site", "public", "findings", "erw_2026_negative_hours_hubs.csv")
CARD = os.path.join(ROOT, "site", "data", "findings", "negative_prices_west.json")


def module():
    if FINDINGS not in sys.path:
        sys.path.insert(0, FINDINGS)
    import negative_prices_west
    return negative_prices_west


def rows():
    with open(ROWS, encoding="utf-8", newline="") as f:
        lines = [ln for i, ln in enumerate(f) if i >= 4]          # four header lines, skipped by count
    out = []
    for r in csv.DictReader(lines):
        num = lambda k, kind: None if r[k] == "" else kind(float(r[k]))
        out.append({"hub": r["hub"], "words": r["words"], "year": int(r["year"]), "n_hours": num("n_hours", int),
                    "negative_hours": num("negative_hours", int), "share_pct": num("share_pct", float),
                    "negative_intervals": num("negative_intervals", int), "n_intervals": num("n_intervals", int),
                    "first_day": r["first_day"] or None, "last_day": r["last_day"] or None})
    return out


def meta():
    with open(CARD, encoding="utf-8") as f:
        return json.load(f)["meta"]


class TheSubtitle(unittest.TestCase):
    def setUp(self):
        self.m = module()
        self.rows = rows()
        self.card = self.m.card(self.rows, {"first_year": 2019, "threshold": 0}, meta())
        self.n = self.card["numbers"]

    def test_the_rows_say_spp_north_had_more_than_west(self):
        self.assertEqual((self.n["last_full_year"], self.n["ercot_west_last"], self.n["spp_north_last"]), (2025, 638, 1044))
        self.assertGreater(self.n["spp_north_last"], max(self.n[f"ercot_{h}_last"] for h in ("west", "houston", "north", "south")))

    def test_it_begins_of_ercots_hubs_and_gives_spp_norths_count(self):
        sub = self.card["subtitle"]
        self.assertTrue(sub.startswith("Of ERCOT's hubs, West still had the most hours below zero in 2025"), sub)
        self.assertIn("SPP's North hub had 1,044 that year", sub)
        self.assertNotIn("ERCOT's West hub still had the most", sub)
        self.assertIn("Houston, North and South grew faster from 2019", sub)       # what the subtitle had, and test 12410's pin

    def test_the_count_is_read_from_the_rows_not_typed(self):
        moved = [dict(r, negative_hours=900) if (r["hub"], r["year"]) == ("spp_north", 2025) else r for r in self.rows]
        sub = self.m.card(moved, {"first_year": 2019, "threshold": 0}, meta())["subtitle"]
        self.assertIn("SPP's North hub had 900 that year", sub)
        with open(self.m.SOURCE_PATH, encoding="utf-8") as f:
            code = f.read().split('"""', 2)[2]                    # the builder's code, after its opening note
        self.assertNotIn("1,044", code)
        self.assertNotIn("1044", code)

    def test_every_branch_begins_the_same_way(self):
        # West with the most and nothing growing faster; another hub with the most; SPP's hub not held
        def with_counts(counts):
            out = []
            for r in self.rows:
                k = (r["hub"], r["year"])
                out.append(dict(r, negative_hours=counts[k]) if k in counts else r)
            return out
        fastest = self.m.card(with_counts({("ercot_west", 2025): 5000}), {"first_year": 2019, "threshold": 0}, meta())["subtitle"]
        self.assertTrue(fastest.startswith("Of ERCOT's hubs, West had the most hours below zero in 2025 and grew fastest from 2019"), fastest)
        other = self.m.card(with_counts({("ercot_south", 2025): 5000}), {"first_year": 2019, "threshold": 0}, meta())["subtitle"]
        self.assertTrue(other.startswith("Of ERCOT's hubs, South had the most hours below zero in 2025"), other)
        no_spp = [r for r in self.rows if r["hub"] != "spp_north"] + \
                 [dict(r, n_hours=None, negative_hours=None, share_pct=None, negative_intervals=None, n_intervals=None)
                  for r in self.rows if r["hub"] == "spp_north"]
        sub = self.m.card(no_spp, {"first_year": 2019, "threshold": 0}, meta())["subtitle"]
        self.assertTrue(sub.startswith("Of ERCOT's hubs, West still had the most"), sub)
        self.assertNotIn("SPP", sub)

    def test_the_stored_card_carries_the_builders_subtitle(self):
        # second commit of PRI-06: the stored card's subtitle is the one the builder writes from the card's own rows
        with open(CARD, encoding="utf-8") as f:
            stored = json.load(f)
        self.assertEqual(stored["subtitle"], self.card["subtitle"])
        self.assertEqual(stored["why"], self.card["why"])          # the rows and the stored card are of one run
        self.assertIn("grew faster", stored["subtitle"])           # test 12410's pin on the stored card

    def test_no_em_dash(self):
        with open(self.m.SOURCE_PATH, encoding="utf-8") as f:
            self.assertNotIn(chr(0x2014), f.read())


if __name__ == "__main__":
    unittest.main()
