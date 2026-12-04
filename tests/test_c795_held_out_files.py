"""Chain 795, Samuel's yes of 30 November 2026 to item 2 of docs/reviews/for-samuel-2026-11-30.md, place one: the page files of
the public repository that held a held grid's prices, or a figure computed from them (group 1 of
docs/reviews/held-public-2026-11-30.md: 11 yearly files of /cost-of-power, the battery's review snapshot, the generator's
snapshot and New York's mix file). On main the 14 files fail every count below; here every count is 0. The warehouse's own
tables are not touched. The public grids' figures are the files' own, to the digit."""

import csv
import json
import os
import re
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DC = os.path.join(ROOT, "site", "data", "datacenter")
for p in (os.path.join(ROOT, "warehouse", "derived"), os.path.join(ROOT, "warehouse", "connectors"), os.path.join(ROOT, "warehouse", "metadata")):
    sys.path.insert(0, p)
import datacenter_page as dp  # noqa: E402
import license_status as lstat  # noqa: E402

CODE = {"NYISO": "nyiso", "ISO-NE": "isone", "MISO": "miso", "PJM": "pjm"}


def held():
    return {CODE[g] for g in lstat.held_grids() if g in CODE}


def js(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return json.load(f)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def numbers(x):
    """How many numbers a JSON value holds."""
    if isinstance(x, bool) or x is None or isinstance(x, str):
        return 0
    if isinstance(x, (int, float)):
        return 1
    return sum(numbers(v) for v in (x.values() if isinstance(x, dict) else x))


class TheFiles(unittest.TestCase):
    def test_no_yearly_file_of_a_held_grid(self):
        left = [n for n in os.listdir(DC) if re.match(r"(nyiso|isone|miso|pjm)_\d{4}\.json$", n) and n.split("_")[0] in held()]
        self.assertEqual(left, [])

    def test_the_index_names_a_held_grid_with_the_words_and_no_figure(self):
        index = js("site", "data", "datacenter", "index.json")
        self.assertEqual(held() & set(index["grids"]), set())
        for g in held() & set(dp.GRIDS):
            b = index["blank"][g]
            self.assertEqual((b["words"], b["main"], b["std_hours_behind_utc"]), ("license needed", dp.GRIDS[g]["main"], dp.GRIDS[g]["std"]))
            self.assertIn(b["main"], b["regions"])
            self.assertEqual(numbers(b), 1)       # the clock, hours behind UTC, and nothing else
        self.assertEqual([t for t in index["tables"] if t.split("_")[0] in held()], [])
        self.assertTrue({"ercot", "caiso", "spp"} <= set(index["grids"]))

    def test_the_generators_snapshot_holds_no_held_grid(self):
        self.assertEqual(held() & set(js("site", "data", "merchant_snapshot.json")["isos"]), set())

    def test_the_batterys_review_snapshot_holds_no_held_grid(self):
        snap = js("site", "data", "battery_stack_review.json")
        self.assertEqual(held() & set(snap["grids"]), set())
        self.assertGreater(len(snap["grids"]["spp"]["rows"]), 1000)

    def test_the_mix_files_hold_no_cost_of_a_held_grid(self):
        for g in sorted(held() - {"miso", "pjm"}):
            f = js("site", "data", "clean", f"{g}.json")
            left = [k for part in (f["months"], f["years"]) for d in part.values() for k in d if "cost" in k]
            self.assertEqual(left, [], g)
            self.assertTrue(f["no_price"].startswith("license needed"), g)
            self.assertGreater(sum("carbon_free_share_pct" in d for d in f["months"].values()), 60, g)   # EIA's public figures stay
        for g in ("ercot", "caiso", "spp"):
            f = js("site", "data", "clean", f"{g}.json")
            self.assertTrue(any("flat_cost_usd_per_mwh" in d for d in f["months"].values()), g)

    def test_none_of_the_14_is_on_the_known_list_for_a_held_price(self):
        with open(os.path.join(ROOT, "warehouse", "metadata", "held_public_known.csv"), encoding="utf-8", newline="") as f:
            rows = [r for r in csv.DictReader(f) if re.match(r"site/data/(datacenter/(nyiso|isone)_|battery_stack_review|merchant_snapshot|clean/(nyiso|isone))", r["where"])
                    and not r["note"].startswith("computed from EIA")]
        self.assertEqual(rows, [])


class TheBuilders(unittest.TestCase):
    def test_the_datacenter_builder_writes_no_held_grid(self):
        self.assertEqual(dp.held_isos(), held() & set(dp.GRIDS))
        text = src("warehouse", "derived", "datacenter_page.py")
        self.assertIn('x = x[~x["iso"].isin(held)]', text)
        self.assertIn('index["blank"][iso] = held_entry(iso, nodes_held[iso], old_whole)', text)
        old = {"grids": {"nyiso": {"regions": [{"id": "WEST"}]}}, "blank": {}}
        self.assertEqual(dp.held_entry("nyiso", ["N.Y.C."], old), {"name": "NYISO", "words": "license needed", "main": "N.Y.C.", "std_hours_behind_utc": 5, "regions": ["N.Y.C.", "WEST"]})

    def test_the_other_builders_leave_a_held_grid_out(self):
        self.assertIn('if m["label"] in held:\n            continue', src("warehouse", "derived", "battery_stack.py").replace("\r\n", "\n"))
        import merchant_revenue as mr
        self.assertTrue(held() - {"pjm"} <= mr.held_snapshot_isos())
        import mix_clean as mc
        self.assertEqual(mc.held_cost("ercot"), None)
        self.assertEqual({g for g in mc.mp.GRIDS if mc.held_cost(g)}, held() - set(mc.NO_PRICE))
        m, y = mc.without_cost({"2025-01": {"a": 1, "flat_cost_usd_per_mwh": 2, "cost_days": 3}}, {"2025": {"shift10_cost_change_pct": 1, "b": 2}})
        self.assertEqual((m, y), ({"2025-01": {"a": 1}}, {"2025": {"b": 2}}))


class ThePages(unittest.TestCase):
    def test_the_battery_offers_a_held_grid_to_nobody(self):
        lib = src("site", "lib", "batterystack.ts")
        line = next(x for x in lib.splitlines() if 'id: "nyiso", name: "NYISO"' in x)
        self.assertNotIn("review: true", line)
        self.assertIn('why: "held, not shown: license needed"', line)

    def test_the_mix_words(self):
        self.assertEqual(src("site", "components", "mix", "views.tsx").count('/^license needed/.test(noPrice) ? "license needed"'), 2)


if __name__ == "__main__":
    unittest.main()
