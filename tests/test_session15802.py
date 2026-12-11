"""Chain 840, sessions 15801 and 15802 (part A): carbon at the marginal rate.

The EPA AVERT connector's parsing and its check against EPA's published rate (run on the saved files when the machine
holds them, skipped otherwise); the battery tab's marginal file against the average file (same cases, months, dispatch
and days) and against its replication CSV; the generator and decision files; the page rows in the internal view only.
No network.
"""
import csv
import glob
import io
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
AVG = os.path.join(SITE, "data", "battery_carbon.json")
MARG = os.path.join(SITE, "data", "battery_carbon_marginal.json")
HOURS = os.path.join(SITE, "public", "battery", "erw_2026_battery_carbon_marginal.csv")
MIRROR = os.path.join(SITE, "public", "battery", "erw_2026_battery_carbon_marginal_replication.py")
DOFILE = os.path.join(SITE, "public", "battery", "erw_2026_battery_carbon_marginal_replication.do")
SELLER = os.path.join(SITE, "data", "seller", "carbon_marginal.json")
SELLER_AVG = os.path.join(SITE, "data", "seller", "carbon.json")
WORKED = os.path.join(SITE, "data", "decisions", "worked.json")
WORKED_M = os.path.join(SITE, "data", "decisions", "worked_marginal.json")
RAW = os.path.join(ROOT, "warehouse", "raw", "epa_avert")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class Connector(unittest.TestCase):
    def test_region_names_and_slugs(self):
        import epa_avert as ea
        self.assertEqual(len(ea.REGIONS), 14)
        self.assertEqual(ea.slug("Mid-Atlantic"), "mid_atlantic")
        self.assertEqual(ea.slug("Rocky Mountains"), "rocky_mountains")
        self.assertEqual(set(ea.RDF), {"texas", "california"})
        self.assertEqual(ea.RDF["texas"][1], -6)
        self.assertEqual(ea.RDF["california"][1], -8)

    def test_saved_files_parse_and_replicate_epa(self):
        files = glob.glob(os.path.join(RAW, "*", "*_avert_emission_rates_*.xlsx"))
        tx = glob.glob(os.path.join(RAW, "*", "*avert-rdf-2023-*texas*"))
        if not files or not tx:
            self.skipTest("the saved AVERT files are not on this machine")
        import epa_avert as ea
        base = dict(source="t", source_url="t", retrieved_at="", vintage="")
        s, by_year = ea.annual_table(open(files[0], "rb").read(), base)
        self.assertEqual(sorted(by_year), list(range(2017, 2024)))
        self.assertAlmostEqual(by_year[2023][("texas", "utility_pv")], 1245.18, delta=0.01)
        self.assertNotIn(("texas", "offshore_wind"), by_year[2023])
        pub = {r: by_year[2023][("texas", r)] for r in ("uniform_ee", "distributed_pv", "utility_pv")}
        h, check, d = ea.rdf_rates(open(tx[0], "rb").read(), "texas", -6, pub)
        self.assertEqual(len(h), 8760)
        self.assertIn("-0.17 percent", check)
        self.assertEqual(h.ts_utc.iloc[0], "2023-01-01T06:00:00Z")


class BatteryMarginal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.avg = json.loads(read(AVG))
        cls.m = json.loads(read(MARG))

    def test_same_cases_and_steps(self):
        self.assertEqual(set(self.m["cases"]), set(self.avg["cases"]))
        self.assertEqual(self.m["rte_steps"], self.avg["rte_steps"])
        self.assertEqual(self.m["rate"]["kind"], "marginal")
        self.assertEqual(self.m["rate"]["table"], "epa_avert_marginal_co2_hourly")
        for k, c in self.m["cases"].items():
            self.assertEqual(set(c["summary"]), set(self.avg["cases"][k]["summary"]), k)
            self.assertEqual(c["intensity"]["table"], "epa_avert_marginal_co2_hourly", k)
            self.assertEqual(c["intensity"]["days_as"]["table"], "carbon_intensity_hourly", k)

    def test_same_dispatch_where_months_agree(self):
        # the same model and days: where both files cover the same months, the MWh moved are the same, and the revenue
        for k, c in self.m["cases"].items():
            a = self.avg["cases"][k]
            if a["months"] != c["months"]:
                continue
            self.assertEqual(c["table"], a["table"], k)
            for step, s in c["summary"].items():
                if s["days_carbon"] == a["summary"][step]["days_carbon"]:
                    self.assertAlmostEqual(s["mwh_charged_per_mw"], a["summary"][step]["mwh_charged_per_mw"], delta=1e-3, msg=(k, step))

    def test_sums_are_the_months(self):
        for k, c in self.m["cases"].items():
            for step, s in c["summary"].items():
                cell = c["cells"][step]
                kg = sum(cell["kg_discharged"]) - sum(cell["kg_charged"]) + sum(cell["kg_left"])
                if s["t_avoided_per_mw"] is not None:
                    self.assertAlmostEqual(kg / 1000, s["t_avoided_per_mw"], delta=0.01, msg=(k, step))

    def test_replication_prints_both_figures(self):
        out = subprocess.run([sys.executable, MIRROR, HOURS], capture_output=True, text=True, check=True).stdout
        got = [float(x) for x in re.findall(r"t CO2 avoided per MW: (-?[0-9.]+)", out)]
        self.assertEqual(len(got), 2, out)
        d = self.m["cases"]["ercot|foresight|4"]["summary"]["86|1"]
        self.assertAlmostEqual(got[1], d["t_avoided_per_mw"], delta=0.0005)
        a = self.avg["cases"]["ercot|foresight|4"]
        if a["months"] == self.m["cases"]["ercot|foresight|4"]["months"]:
            self.assertAlmostEqual(got[0], a["summary"]["86|1"]["t_avoided_per_mw"], delta=0.0005)

    def test_hours_csv_header_and_do_file(self):
        lines = read(HOURS).splitlines()
        self.assertEqual(lines[13], "hour_utc,local_day,local_month,day_left_out,charge_mw,discharge_mw,average_kg_per_mwh,marginal_kg_per_mwh")
        self.assertTrue(all(ln.startswith("#") for ln in lines[:13]))
        do = read(DOFILE)
        self.assertIn("varnames(14) rowrange(15)", do)
        self.assertIn("foreach r in average marginal", do)


class GeneratorAndDecisions(unittest.TestCase):
    def test_generator_marginal_beside_average(self):
        m, a = json.loads(read(SELLER)), json.loads(read(SELLER_AVG))
        for g in ("ercot", "caiso"):
            for f in ("solar", "wind"):
                x, y = a["cases"][g][f], m["cases"][g][f]
                self.assertEqual(x["months"], y["months"])
                self.assertEqual(x["days_out_list"], y["days_out_list"])
                self.assertAlmostEqual(x["mwh_per_mw_carbon"], y["mwh_per_mw_carbon"], delta=1e-6)
                # the hour-of-day rates weighted by the model's output stay within 2 percent of EPA's published rate
                self.assertLess(abs(y["kg_per_mwh"] / y["epa_rate_kg_per_mwh"] - 1), 0.02, (g, f))

    def test_worked_marginal_same_records(self):
        w, m = json.loads(read(WORKED)), json.loads(read(WORKED_M))
        self.assertEqual([r["kind"] for r in w["records"]], [r["kind"] for r in m["records"]])
        self.assertEqual(w["records"][0]["options"][0]["days_carbon"], m["records"][0]["options"][0]["days_carbon"])
        self.assertEqual([o["hours"] for o in w["records"][2]["options"]], [o["hours"] for o in m["records"][2]["options"]])


class Pages(unittest.TestCase):
    def test_rows_in_the_internal_view_only(self):
        page = read(os.path.join(SITE, "app", "cost-of-power", "battery", "page.tsx"))
        self.assertIn("carbonMarginal={internal ? carbonCase(carbonMarginalData", page)
        seller = read(os.path.join(SITE, "app", "cost-of-power", "seller", "page.tsx"))
        self.assertIn("carbonMarginal={internal &&", seller)
        sc = read(os.path.join(SITE, "app", "cost-of-power", "battery", "Scenarios.tsx"))
        self.assertIn('row("co2m", "CO2 avoided at the marginal rate, last twelve months"', sc)
        self.assertIn("for the hour of day and month", sc)

    def test_no_dashes(self):
        for p in (MARG, HOURS, MIRROR, DOFILE, SELLER, WORKED_M, os.path.join(ROOT, "warehouse", "connectors", "epa_avert.py"),
                  os.path.join(ROOT, "warehouse", "derived", "battery_carbon_marginal.py"),
                  os.path.join(ROOT, "warehouse", "derived", "generator_carbon_marginal.py")):
            t = read(p)
            self.assertNotIn(chr(0x2014), t, p)
            self.assertNotIn(chr(0x2013), t, p)


if __name__ == "__main__":
    unittest.main()
