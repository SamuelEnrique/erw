"""Session 11415 (chain 770, part D), finding 5 of docs/reviews/allgrids-model-audit-2026-11-28.md: three faults of
the regions files of the All grids tab (https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions), chain 760's
builder `warehouse/derived/siting_regions.py`, none of which moves a figure a reader sees:

1. A held market's price source is written license "public" with no hold (`op-isone.json`, `sources.iso_prices_isone`;
   data request 90, still so on gate 3's head), while every price cell it feeds is held.
2. A held market's hours of negative price name the curtailment table (CAISO and SPP) as their source: the hover of
   ISO-NE's count read "Source: erw:iso_curtailment_monthly; Publisher: CAISO; SPP".
3. A hub held "too few" (CAISO's ZP26) carries its months, where the contract's dated line of 28 November (2) says a
   held cell's trend is all null. The page draws no trend of a held cell, so nothing showed.

The first part of each test reads the files of the head (the faults as they stand); the second runs the builder's own
functions on small frames (the fix). The files change at the builder's next run.

    python -m pytest tests/test_audit_allgrids_5.py
"""
import json
import os
import sys
import unittest
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
DIR = os.path.join(ROOT, "site", "data", "siting", "regions")


def load(name):
    with open(os.path.join(DIR, name), encoding="utf-8") as fh:
        return json.load(fh)


class TheFilesOfTheHead(unittest.TestCase):
    def setUp(self):
        if load("index.json").get("example"):
            self.skipTest("the files are the contract's examples")

    def test_the_faults_as_built_on_28_november(self):
        isone = load("op-isone.json")
        if isone["sources"]["iso_prices_isone"]["license"] == "internal":
            self.skipTest("the files are built by the mended builder")
        self.assertEqual((isone["sources"]["iso_prices_isone"]["license"], isone["sources"]["iso_prices_isone"]["held"]), ("public", None))
        self.assertTrue(isone["sections"]["price"]["status"].startswith("license needed"))
        self.assertEqual(isone["sections"]["spare"]["negative_price_hours"]["src"], "curtailment")
        zp = [h for h in load("op-caiso.json")["sections"]["price"]["hubs"] if h["hub_id"] == "caiso:TH_ZP26_GEN-APND"]
        self.assertTrue(zp and all(h["mean"]["held"].startswith("too few") for h in zp))
        self.assertTrue(any(v is not None for h in zp for v in h["mean"]["trend"]["v"]))


class TheBuilderMended(unittest.TestCase):
    def setUp(self):
        try:
            import pandas  # noqa: F401
        except ImportError:
            self.skipTest("pandas is not installed")
        import siting_regions as sr
        self.sr = sr
        self.P = sr.Periods(date(2026, 11, 28))

    def test_a_held_markets_source_says_it_is_held_and_its_negative_hours_name_it(self):
        import pandas as pd
        sr = self.sr
        for op, code in (("isone", "ISNE"), ("pjm", "PJM"), ("miso", "MISO")):
            S = sr.Sources({}, {})
            place = {"id": f"op-{op}", "kind": "operator", "op": op, "members": [code], "name": op.upper()}
            price, ref, neg = sr.build_price(place, self.P, S, {}, {})
            self.assertIsNone(ref)
            key = sr.price_source(price)
            self.assertEqual(key, f"iso_prices_{op}")
            self.assertEqual(S.used[key]["license"], "internal")
            self.assertEqual(S.used[key]["held"], sr.HELD_OP[op])
            spare = sr.build_spare(place, self.P, S, pd.DataFrame(columns=["entity", "variable", "ts_utc", "v"]), neg, price["status"], key)
            self.assertEqual(spare["negative_price_hours"]["src"], key)
            self.assertEqual(spare["negative_price_hours"]["held"], sr.HELD_OP[op])

    def test_a_place_with_no_price_keeps_its_old_source(self):
        import pandas as pd
        sr = self.sr
        S = sr.Sources({}, {})
        place = {"id": "ba-soco", "kind": "ba", "members": ["SOCO"], "name": "Southern"}
        price, _ref, neg = sr.build_price(place, self.P, S, {}, {})
        self.assertIsNone(sr.price_source(price))
        spare = sr.build_spare(place, self.P, S, pd.DataFrame(columns=["entity", "variable", "ts_utc", "v"]), neg, price["status"], None)
        self.assertEqual(spare["negative_price_hours"]["src"], "curtailment")
        self.assertTrue(spare["negative_price_hours"]["held"].startswith("not a market"))

    def test_a_hub_held_too_few_carries_no_month(self):
        import pandas as pd
        sr = self.sr
        hours = pd.date_range("2024-11-01", "2026-10-31 23:00", freq="h").strftime("%Y-%m-%dT%H")
        north = pd.DataFrame({"entity": "spp:SPPNORTH_HUB", "hour": hours, "v": 30.0})
        south = pd.DataFrame({"entity": "spp:SPPSOUTH_HUB", "hour": hours[-500:], "v": 40.0})   # 500 hours: too few
        frames = []
        for mk in ("day-ahead", "real-time"):
            for f in (north, south):
                g = f.copy()
                g["market"] = mk
                frames.append(g)
        prices = {"spp": pd.concat(frames, ignore_index=True)}
        S = sr.Sources({}, {})
        place = {"id": "op-spp", "kind": "operator", "op": "spp", "members": ["SWPP"], "name": "SPP"}
        price, ref, _neg = sr.build_price(place, self.P, S, prices, {})
        self.assertEqual(ref, "spp:SPPNORTH_HUB")
        for h in price["hubs"]:
            m = h["mean"]
            if h["hub_id"] == "spp:SPPSOUTH_HUB":
                self.assertTrue(m["held"].startswith("too few"))
                self.assertTrue(all(v is None for v in m["trend"]["v"]))
                self.assertTrue(all(v is None for v in m["years"]["v"]))
            else:
                self.assertIsNone(m["held"])
                self.assertEqual(m["v"], 30.0)
                self.assertTrue(all(v == 30.0 for v in m["trend"]["v"]))


if __name__ == "__main__":
    unittest.main()
