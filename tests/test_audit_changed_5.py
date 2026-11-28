"""Session 11412 (chain 770, part E, the changes since the audits, /impact finding 5, for the owner): coal's capacity
factor, 0.85, is JEDI's 2016 workbook default, near twice what the US coal fleet ran at in 2025.

/impact takes 0.85 for coal (site/data/forecast/coal.json, JEDI's coal model, ProjectData!B17) and it sets the MWh a
production or kWh tax falls on: Iowa's replacement generation tax (437A.6, USD 0.60 a MWh), Montana's producer license
tax and South Carolina's kWh excise. The fleet: EIA-923's US coal net generation for 2025, 734,928,492 MWh
(eia_state_generation_monthly, eia:generation:US:COW), over the coal nameplate of EIA-860M (181,826.5 MW operating in
September 2026, 2,626.0 MW more retired from January 2025) gives 0.455 to 0.461
(docs/reviews/changed-since-audit-2026-11-28/impact/coal_cf.out). Measured on the page's own case coal_ga_ia, B in Iowa:
USD 2,903,940 a year at 0.85, 1,576,349 at 0.461, 1,553,907 at 0.455.

The hover says the figure is JEDI's default, so the page does not misstate it; replacing it would move figures a reader
sees, so it is not made: for Samuel's ruling, default "left as it is". These tests show it on main (they pass there).
"""
import csv
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.environ.get("ERW_OUTPUT_DIR", os.path.join(ROOT, "warehouse", "output"))


class CoalCapacityFactor(unittest.TestCase):
    def test_the_page_takes_jedis_085(self):
        with open(os.path.join(ROOT, "site", "data", "forecast", "coal.json"), encoding="utf-8") as f:
            coal = json.load(f)
        self.assertEqual(coal["capacity_factor"], 0.85)
        self.assertIn("ProjectData!B17", coal["capacity_factor_source"]["cells"])
        with open(os.path.join(ROOT, "replication", "impact", "page_figures.json"), encoding="utf-8") as f:
            figs = json.load(f)
        y1 = next(x for x in figs["figures"] if x["case"] == "coal_ga_ia" and x["scenario"] == "b" and x["figure"] == "y1:property")
        self.assertAlmostEqual(y1["page"], 650 * 8760 * 0.85 * 0.60, places=4)

    @unittest.skipUnless(os.path.exists(os.path.join(OUT, "eia_state_generation_monthly.csv")), "EIA-923's monthly table is not beside this checkout")
    def test_the_fleet_ran_below_half(self):
        with open(os.path.join(OUT, "eia_state_generation_monthly.csv"), encoding="utf-8", newline="") as f:
            g = sum(float(r["value"]) for r in csv.DictReader(l for l in f if not l.startswith("#"))
                    if r["entity"] == "eia:generation:US:COW" and r["variable"] == "net_generation" and r["ts_utc"].startswith("2025-"))
        self.assertGreater(g, 0)
        # against the larger fleet named above, the factor is still below 0.47, and against any fleet of 150 GW or more below 0.56
        self.assertLess(g / ((181826.5 + 2626.0) * 8760), 0.47)
        self.assertLess(g / (150000 * 8760), 0.56)


if __name__ == "__main__":
    unittest.main()
