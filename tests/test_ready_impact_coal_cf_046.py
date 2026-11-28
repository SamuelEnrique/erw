"""Session 11416 (chain 770, part C): the ready branch wip/ready-impact-coal-cf-046, for Samuel's ruling on the
changed-since audit's /impact finding 5 (docs/reviews/changed-since-audit-2026-11-28.md; the test that showed it on main
is wip/audit-changed-5, tests/test_audit_changed_5.py, carried here and turned to assert the change).

The change: coal's capacity factor, the MWh a production or kWh tax falls on, is the US coal fleet's 2025 figure, 0.46
(EIA-923's 734,928,492 MWh of coal net generation over EIA-860M's coal nameplate, 181,826.5 to 184,452.5 MW: 0.455 to
0.461), in place of JEDI's workbook default 0.85, which site/data/forecast/coal.json keeps as jedi_default. The hover
(lib/forecastui.ts), the method note (docs/methods/forecast.md section 14) and forecast_tool_parameters' row (its
source now EIA's) say so.

Measured with lib/forecast.ts at the page's defaults, first operating year, USD: Iowa's generation tax on the 650 MW plant
2,903,940 on origin/main, 1,571,544 here; Montana's producer license tax 967,980 on origin/main, 523,848 here. At landing
the desk redraws replication/impact/page_figures.json (coal_ga_ia's Iowa figures move; this machine's
nlr_jedi_multipliers lacks the coal rows) and rebuilds forecast_tool_parameters.
"""
import csv
import json
import os
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
OUT = os.environ.get("ERW_OUTPUT_DIR", os.path.join(ROOT, "warehouse", "output"))
URL = lambda *p: "file:///" + os.path.join(SITE, *p).replace("\\", "/")   # noqa: E731
JS = """
const F = await import(process.argv[1]);
const D = await import(process.argv[2]);
const U = await import(process.argv[3]);
const P = D.params();
const out = {};
for (const st of ["ia", "mt"]) { const x = F.defaults(P, "coal", st); out[st] = F.propertyTax(P, x, 0).tax; out[st + ":cf"] = x.cf; }
console.log(JSON.stringify(out));
"""


def coal():
    with open(os.path.join(SITE, "data", "forecast", "coal.json"), encoding="utf-8") as f:
        return json.load(f)


class CoalTakesTheFleet(unittest.TestCase):
    def test_the_file_holds_046_and_keeps_jedis(self):
        c = coal()
        self.assertEqual(c["capacity_factor"], 0.46)
        self.assertEqual(c["capacity_factor_source"]["value"], 0.46)
        self.assertEqual(c["capacity_factor_source"]["source"], "eia:electricity/electric-power-operational-data")
        self.assertIn("734,928,492 MWh", c["capacity_factor_source"]["cells"])
        self.assertEqual(c["jedi_default"]["value"], 0.85)
        self.assertIn("ProjectData!B17", c["jedi_default"]["cells"])

    def test_the_hover_and_the_note_say_it(self):
        with open(os.path.join(SITE, "lib", "forecastui.ts"), encoding="utf-8") as f:
            self.assertIn("The US coal fleet's in 2025, ${P.coal?.capacity_factor", f.read())
        with open(os.path.join(ROOT, "docs", "methods", "forecast.md"), encoding="utf-8") as f:
            note = f.read()
        self.assertIn("| Capacity factor | 0.46, the US coal fleet's in 2025 (since session 11416", note)
        self.assertNotIn("| Capacity factor | 0.85, JEDI's default for its coal plant", note)

    @unittest.skipUnless(os.path.exists(os.path.join(OUT, "eia_state_generation_monthly.csv")), "EIA-923's monthly table is not beside this checkout")
    def test_the_fleet_figure_rounds_to_046(self):
        with open(os.path.join(OUT, "eia_state_generation_monthly.csv"), encoding="utf-8", newline="") as f:
            g = sum(float(r["value"]) for r in csv.DictReader(l for l in f if not l.startswith("#"))
                    if r["entity"] == "eia:generation:US:COW" and r["variable"] == "net_generation" and r["ts_utc"].startswith("2025-"))
        self.assertAlmostEqual(g, 734928492, delta=1)
        low, high = g / ((181826.5 + 2626.0) * 8760), g / (181826.5 * 8760)
        self.assertAlmostEqual(low, 0.4548, places=4)
        self.assertAlmostEqual(high, 0.4614, places=4)
        self.assertTrue(low < 0.46 < high)   # 0.46, the bracket's middle to two places

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_the_page_functions_give_the_measured_figures(self):
        out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS,
                              URL("lib", "forecast.ts"), URL("lib", "forecastdata.ts"), URL("lib", "forecastui.ts")],
                             cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        r = json.loads(out.stdout.strip().splitlines()[-1])
        self.assertEqual(r["ia:cf"], 0.46)
        self.assertAlmostEqual(r["ia"], 650 * 8760 * 0.46 * 0.60, places=4)   # 1,571,544 (2,903,940 at 0.85)
        self.assertAlmostEqual(r["mt"], 523848, delta=1)                       # 967,980 at 0.85


if __name__ == "__main__":
    unittest.main()
