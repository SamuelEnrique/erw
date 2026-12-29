"""Chain 1010, item TEA-08 (session 49101): "Prices and your bill" question 2 ranks four public hubs outside California.

Energy Research Warehouse (ERW). Question 2 ranked every hub of the table's public rows by its shape premium (the
load-weighted price less the simple mean), California's NP15 and SP15 among them, and SP15 came out smallest: -0.84
USD/MWh in November 2026. That is not a fact about California's load. EIA's demand for California counts the power
batteries draw to charge, most of it in the middle of the day when prices are lowest, so a price weighted by that
demand reads low: with the charging taken out of the weights (CAISO's own hourly battery output) the same month's
premium is about +1.10.

Now the question ranks the public hubs outside California (four: ERCOT's hub average, its Houston and North load
zones, SPP North) and its first step says why California's are left out. The replication follows, and counts a hub's
hours as the page does.

    python -m unittest tests.test_c1010_tea08 -v
"""

import importlib.util
import os
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAIN_TABLES = os.environ.get("ERW_TABLES") or os.path.join(ROOT, "warehouse", "output")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def replicate():
    spec = importlib.util.spec_from_file_location("ps_replicate", os.path.join(ROOT, "replication", "problem_sets", "replicate.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TEA08(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = src("site", "lib", "problems.ts")
        cls.b2 = p[p.index("const pub = [...new Set(all.map((r) => r.entity))].sort();"):p.index('const w = async (s: "CA" | "TX")')] if "const pub = " in p else ""

    def test_the_ranking_is_of_the_hubs_outside_california(self):
        self.assertIn('const california = pub.filter((e) => e.startsWith("caiso:")), ents = pub.filter((e) => !e.startsWith("caiso:"));', self.b2)
        self.assertIn("The table's public rows hold ${ents.length} hubs outside California: ${ents.map(hubName).join(\", \")}.", self.b2)
        self.assertIn("const prem = ents.map((e) => by(e, \"rt_shape_premium\").find((r) => r.ts_utc === common)!);", self.b2)

    def test_the_reason_is_the_first_step(self):
        steps = self.b2[self.b2.index("steps: ["):]
        reason = ("EIA's demand for California counts the power batteries draw to charge, most of it in the middle of the day when prices are "
                  "lowest, so a price weighted by that demand reads low and its premium cannot be set beside the others.")
        self.assertIn(reason, steps)
        self.assertLess(steps.index(reason), steps.index("Find the latest month in which every hub's"))
        self.assertIn("Leave out California's ${california.length === 1 ? \"hub\" : \"hubs\"} (${california.map(hubName).join(\" and \")}).", steps)

    def test_the_names_of_the_four(self):
        p = src("site", "lib", "problems.ts")
        for name in ('"ercot:HB_HUBAVG": "ERCOT hub average"', '"ercot:LZ_HOUSTON": "ERCOT Houston load zone"', '"ercot:LZ_NORTH": "ERCOT North load zone"',
                     '"spp:SPPNORTH_HUB": "SPP North hub"'):
            self.assertIn(name, p)
            self.assertIn(name, src("replication", "problem_sets", "replicate.py"))

    def test_the_replication_follows(self):
        m = replicate()
        rows = {}
        for ent, var, v in (("ercot:HB_HUBAVG", "rt_hours", 721), ("ercot:HB_HUBAVG", "rt_load_hours", 721), ("ercot:HB_HUBAVG", "hours_in_month", 721),
                            ("spp:SPPNORTH_HUB", "rt_hours", 721), ("spp:SPPNORTH_HUB", "rt_load_hours", 697), ("spp:SPPNORTH_HUB", "hours_in_month", 721),
                            ("isone:X", "rt_hours", 700), ("isone:X", "hours_in_month", 721)):
            rows[("cost_of_power_monthly", "", ent, var, "2026-11-01T00:00:00+00:00")] = v
        M = m.Rows(rows, "cost_of_power_monthly")
        t = "2026-11-01T00:00:00+00:00"
        self.assertEqual(m.load_hours(M, "spp:SPPNORTH_HUB")[t], ("rt_load_hours", 697))        # the hours with a price and demand
        self.assertEqual(m.load_hours(M, "isone:X")[t], ("rt_hours", 700))                      # a table built before keeps rt_hours
        self.assertEqual(m.full_months(M, "ercot:HB_HUBAVG"), [t])
        self.assertEqual(m.full_months(M, "spp:SPPNORTH_HUB"), [])
        r = src("replication", "problem_sets", "replicate.py")
        self.assertIn('ents = [e for e in M.entities() if not e.startswith("caiso:")]', r)
        self.assertIn('f"{len(ents)} hubs outside California"', r)

    def test_the_note_and_the_decisions(self):
        note = src("docs", "methods", "problem_sets.md")
        self.assertIn("Every hub of the public rows outside California (four: ERCOT's hub average, its Houston and North load zones, SPP North)", note)
        self.assertIn("SP15's premium is -0.84 USD/MWh on EIA's demand and about +1.10 with the charging taken out of the weights", note)
        self.assertIn("California's hubs are left out: EIA's demand for California counts the power batteries draw to charge",
                      src("site", "app", "learn", "problems", "Decisions.tsx"))

    def test_the_reason_on_the_tables_when_they_are_here(self):
        need = ("iso_hub_prices_history", "iso_rtm_hub_prices", "eia930_ba_demand_hourly", "caiso_fuel_supply")
        script = os.path.join(ROOT, "runs", "c1010", "orch", "tea08.py")
        if not all(os.path.isfile(os.path.join(MAIN_TABLES, t + ".csv")) for t in need) or not os.path.isfile(script):
            self.skipTest("the four tables or the chain's scratch check are not on this machine")
        r = subprocess.run([sys.executable, script, MAIN_TABLES, "2026-11"], capture_output=True, text=True, timeout=900)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        sp15 = r.stdout[r.stdout.index("TH_SP15_GEN-APND"):r.stdout.index("TH_NP15_GEN-APND")]
        self.assertIn("premium -0.8188 on EIA's demand; 1.0997 with charging taken out", sp15)


if __name__ == "__main__":
    unittest.main()
