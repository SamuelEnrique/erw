"""Chain 820, session 15001 (part A): the CO2 a modeled battery moves, on the battery tab's internal view.

The data file and its builder agree with each other and with the replication CSV; the page draws the row only in the
internal view; no reviewer path reaches it. No network, no tables: the committed files only.
"""
import csv
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
DATA = os.path.join(SITE, "data", "battery_carbon.json")
HOURS = os.path.join(SITE, "public", "battery", "erw_2026_battery_carbon.csv")
MIRROR = os.path.join(SITE, "public", "battery", "erw_2026_battery_carbon_replication.py")
STEPS = os.path.join(SITE, "data", "battery_scenario_steps.json")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class CarbonFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(read(DATA))

    def test_every_case_and_step(self):
        steps = json.loads(read(STEPS))
        self.assertEqual(self.doc["rte_steps"], steps["rte_steps"])
        self.assertEqual(self.doc["cycle_steps"], steps["cycle_steps"])
        want = {f"{g}|{s}|{d}" for g in ("ercot", "caiso") for s in ("foresight", "dayahead") for d in (2, 4, 8)}
        self.assertEqual(set(self.doc["cases"]), want)
        keys = {f"{r}|{c:g}" for r in steps["rte_steps"] for c in steps["cycle_steps"]}
        for k, c in self.doc["cases"].items():
            self.assertEqual(set(c["summary"]), keys, k)
            self.assertEqual(len(c["months"]), 12, k)

    def test_sums_are_the_months(self):
        for k, c in self.doc["cases"].items():
            for step, s in c["summary"].items():
                cell = c["cells"][step]
                # session 15005 (FW16): the charge still stored at a day's end is left out of the charge
                kg = sum(cell["kg_discharged"]) - sum(cell["kg_charged"]) + sum(cell.get("kg_left", [0.0]))
                self.assertEqual(s["days_carbon"] + s["days_out"], s["days_solved"], (k, step))
                self.assertEqual(int(sum(cell["days_carbon"])), s["days_carbon"], (k, step))
                self.assertEqual(len(s["days_out_list"]), s["days_out"], (k, step))
                if s["t_avoided_per_mw"] is not None:
                    self.assertAlmostEqual(kg / 1000, s["t_avoided_per_mw"], delta=0.01, msg=(k, step))

    def test_default_revenue_is_the_table_snapshot(self):
        # the builder refuses to write unless the default cell equals battery_stack_monthly: the file keeps both
        for k, c in self.doc["cases"].items():
            for a, b in zip(c["cells"]["86|1"]["revenue"], c["table"]):
                self.assertAlmostEqual(a, b, delta=0.01, msg=k)

    def test_intensity_named(self):
        for k, c in self.doc["cases"].items():
            self.assertEqual(c["intensity"]["table"], "carbon_intensity_hourly")
            self.assertEqual(c["intensity"]["variable"], "intensity_demand")
            self.assertEqual(c["intensity"]["entity"], "eia930:ERCO" if k.startswith("ercot") else "eia930:CISO")


class Replication(unittest.TestCase):
    def test_mirror_prints_the_file_figure(self):
        doc = json.loads(read(DATA))
        want = doc["cases"]["ercot|foresight|4"]["summary"]["86|1"]["t_avoided_per_mw"]
        out = subprocess.run([sys.executable, MIRROR, HOURS], capture_output=True, text=True, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr)
        got = float(re.search(r"t CO2 avoided per MW: (-?[0-9.]+)", out.stdout).group(1))
        self.assertAlmostEqual(got, want, delta=0.001)

    def test_header_lines(self):
        with open(HOURS, encoding="utf-8") as f:
            lines = f.read().splitlines()
        self.assertTrue(all(ln.startswith("#") for ln in lines[:12]))
        self.assertEqual(lines[12], "hour_utc,local_day,local_month,day_left_out,charge_mw,discharge_mw,intensity_kg_per_mwh")


class Page(unittest.TestCase):
    def test_row_only_in_the_internal_view(self):
        page = read(os.path.join(SITE, "app", "cost-of-power", "battery", "page.tsx"))
        self.assertIn("carbon={internal ? carbonCase(", page)
        sc = read(os.path.join(SITE, "app", "cost-of-power", "battery", "Scenarios.tsx"))
        # session 15005 (FW9): the row is drawn whenever the internal view is on (carbonOn), with its cells "not held"
        # where the file holds no case; carbonOn is the internal view's alone
        self.assertIn('...(carbon || carbonOn ? [row("co2"', sc)
        self.assertIn("carbonOn={internal}", page)
        self.assertIn("not a marginal rate", sc)

    def test_no_em_dash(self):
        for p in (DATA, HOURS, MIRROR, os.path.join(ROOT, "docs", "methods", "battery_carbon.md"),
                  os.path.join(SITE, "lib", "battery", "carbon.ts"), os.path.join(ROOT, "warehouse", "derived", "battery_carbon.py")):
            self.assertNotIn(chr(0x2014), read(p), p)



class DayEnd(unittest.TestCase):
    """Session 15005 (the laptop's row FW16): the charge still stored at a day's end is left out of the day's tons."""

    def test_by_hand(self):
        import numpy as np
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
        import battery_carbon as bc
        # round trip 0.81, so 0.9 each way: 2 MWh in at 100 kg, 0.81 out at 300, idle at 200. Stored at the end:
        # 0.9 x 2 - 0.81 / 0.9 = 0.9 MWh, bought with 1 MWh of the 2 charged: half the charge's 200 kg is left out
        kd, kc, left, kl = bc.day_kg(np.array([2.0, 0.0, 0.0]), np.array([0.0, 0.81, 0.0]), np.array([100.0, 300.0, 200.0]), 0.81)
        self.assertAlmostEqual(kd, 243.0)
        self.assertAlmostEqual(kc, 200.0)
        self.assertAlmostEqual(left, 1.0)
        self.assertAlmostEqual(kl, 100.0)
        # a day that ends empty leaves nothing out
        kd, kc, left, kl = bc.day_kg(np.array([1.0, 0.0]), np.array([0.0, 0.81]), np.array([100.0, 300.0]), 0.81)
        self.assertAlmostEqual(left, 0.0)
        self.assertAlmostEqual(kl, 0.0)

    def test_half_cycle_sign_is_not_the_day_boundarys(self):
        doc = json.loads(read(DATA))
        s = doc["cases"]["ercot|foresight|4"]["summary"]
        for step in ("86|1", "86|0.5"):
            self.assertIn("mwh_left_per_mw", s[step])
            self.assertIn("t_left_per_mw", s[step])
        # more is left at the day's end at half a cycle than at one (the cap binds on discharge)
        self.assertGreater(s["86|0.5"]["mwh_left_per_mw"], s["86|1"]["mwh_left_per_mw"])


if __name__ == "__main__":
    unittest.main()
