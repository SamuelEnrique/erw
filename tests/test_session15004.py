"""Chain 820, session 15004 (part C): Texas curtailment by zone and hour from ERCOT's 60-day SCED disclosure.

warehouse/derived/ercot_sced_curtailment.py, its page file site/data/curtailment/ercot_zones.json, the internal view's
section on /curtailment (site/app/curtailment/TexasZones.tsx) and docs/methods/ercot_sced_curtailment.md. The
replication of one day from its zip runs only where the saved zips are (the data machine); GitHub skips it.
"""
import datetime as dt
import glob
import importlib.util
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPT = os.path.join(ROOT, "warehouse", "derived", "ercot_sced_curtailment.py")
PAGE = os.path.join(ROOT, "site", "data", "curtailment", "ercot_zones.json")


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def module():
    spec = importlib.util.spec_from_file_location("ercot_sced_curtailment_t", SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TheMeasure(unittest.TestCase):
    def test_definitions(self):
        s = read("warehouse", "derived", "ercot_sced_curtailment.py")
        self.assertIn('(df["HSL"] - df["Base Point"]).clip(lower=0)', s)
        self.assertIn('(df["HSL"] - df["Telemetered Net Output"]).clip(lower=0)', s)
        self.assertIn('TYPES = {"WIND": "wind", "PVGR": "solar"}', s)
        self.assertIn('OFF = {"OFF", "OUT"}', s)
        self.assertIn('YEARS = ("2025", "2026")', s)
        # the operating day from the stamps, not the file name (the name carries the posting day, 60 days later)
        self.assertIn("def operating_day(z, gen_name)", s)
        # no request: the script reads saved zips only
        self.assertNotRegex(s, r"\brequests\b|urlopen|fetch_raw")

    def test_placing_never_guesses(self):
        m = module()
        units, stations = {"ALPHA_WIND1": "WEST", "BETA_SOLAR1": "SOUTH"}, {"ALPHA": "WEST", "BETA": "SOUTH"}
        self.assertEqual(m.place("ALPHA_WIND1", units, stations), ("WEST", "unit"))
        self.assertEqual(m.place("ALPHA_WIND9", units, stations), ("WEST", "station"))
        self.assertEqual(m.place("GAMMA_WIND1", units, stations), ("not placed", "none"))


class ThePageFile(unittest.TestCase):
    def setUp(self):
        with open(PAGE, encoding="utf-8") as f:
            self.d = json.load(f)

    def test_shape(self):
        d = self.d
        self.assertEqual(d["table"], "ercot_sced_curtailment_hourly")
        self.assertEqual(d["built_by"], "warehouse/derived/ercot_sced_curtailment.py")
        self.assertTrue(os.path.exists(os.path.join(ROOT, d["method"])))
        self.assertGreaterEqual(d["first"], "2025-01-01")
        self.assertLessEqual(d["last"], "2026-12-31")
        self.assertEqual(len(d["months"]), len(set(d["months"])))
        for z in d["zones"]:
            self.assertEqual(len(d["by_hour_mw"][z]), 24, z)

    def test_all_is_the_sum_of_the_zones(self):
        d = self.d
        for fuel in ("wind", "solar"):
            for mo in d["months"]:
                whole = d["by_month"]["ALL"][fuel][mo]
                parts = [d["by_month"][z][fuel][mo] for z in d["zones"] if mo in d["by_month"].get(z, {}).get(fuel, {})]
                for i in range(4):
                    self.assertAlmostEqual(whole[i], sum(p[i] for p in parts), delta=1.0 + 1e-6 * whole[i], msg=(fuel, mo, i))

    def test_below_never_above_the_limit(self):
        for z, fuels in self.d["by_month"].items():
            for fuel, months in fuels.items():
                for mo, v in months.items():
                    self.assertLessEqual(v[2], v[0] + 1e-6, (z, fuel, mo))
                    self.assertLessEqual(v[3], v[0] + 1e-6, (z, fuel, mo))
                    self.assertGreaterEqual(v[2], 0)


class ThePage(unittest.TestCase):
    def test_internal_view_only(self):
        p = read("site", "app", "curtailment", "page.tsx")
        self.assertIn('{c.grid === "ercot" && internal ? <TexasZones file={zonesJson as unknown as ZonesFile} /> : null}', p)
        self.assertIn("const internal = await internalRequest();", p)
        self.assertIn('export const dynamic = "force-dynamic";', p)
        t = read("site", "app", "curtailment", "TexasZones.tsx")
        self.assertIn("not a curtailment figure of ERCOT&apos;s", t)
        self.assertIn("this stays internal", t)

    def test_no_em_dash(self):
        for p in (("warehouse", "derived", "ercot_sced_curtailment.py"), ("site", "app", "curtailment", "TexasZones.tsx"),
                  ("docs", "methods", "ercot_sced_curtailment.md"), ("tests", "test_session15004.py")):
            s = read(*p)
            self.assertNotIn(chr(0x2014), s, p)
            self.assertNotIn(chr(0x2013), s, p)

    def test_method_note(self):
        s = read("docs", "methods", "ercot_sced_curtailment.md")
        for w in ("High Sustained Limit", "Base Point", "not placed", "9.8 TWh", "internal"):
            self.assertIn(w, s)


ZIPS = os.path.join(ROOT, "warehouse", "raw", "ercot_60d_sced", "zips")
DAYS = os.path.join(ROOT, "warehouse", "raw", "ercot_60d_sced", "curtail_days")
CDR = os.path.join(ROOT, "warehouse", "output", "ercot_cdr_units.csv")
ZIP_0827 = "ext.00013052.0000000000000000.20261026.053352583.60_Day_SCED_Disclosure.zip"


@unittest.skipUnless(os.path.exists(os.path.join(ZIPS, ZIP_0827)) and os.path.exists(CDR), "the saved zips are on the data machine only")
class OneDayAgain(unittest.TestCase):
    """27 August 2026 reduced again from its zip: the method note's hand figures, and the stored day file."""

    def test_27_august(self):
        m = module()
        units, stations = m.zone_map(os.path.dirname(CDR))
        day, g, _ = m.reduce_zip(os.path.join(ZIPS, ZIP_0827), units, stations)
        self.assertEqual(day, dt.date(2026, 8, 27))
        s = g.groupby("fuel")[["hsl_mwh", "below_dispatch_mwh"]].sum()
        self.assertAlmostEqual(s.loc["wind", "below_dispatch_mwh"], 1946.4, delta=0.1)
        self.assertAlmostEqual(s.loc["solar", "below_dispatch_mwh"], 2508.5, delta=0.1)
        self.assertAlmostEqual(s.loc["wind", "hsl_mwh"], 185411.7, delta=0.1)
        self.assertAlmostEqual(s.loc["solar", "hsl_mwh"], 295813.6, delta=0.1)
        stored = os.path.join(DAYS, "2026-08-27.csv")
        if os.path.exists(stored):
            import pandas as pd
            t = pd.read_csv(stored).groupby("fuel")["below_dispatch_mwh"].sum()
            self.assertAlmostEqual(t["wind"], s.loc["wind", "below_dispatch_mwh"], delta=0.5)


if __name__ == "__main__":
    unittest.main()
