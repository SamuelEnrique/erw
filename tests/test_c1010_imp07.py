"""Chain 1010, item IMP-07 (lane "sit", session 49101): /impact's solar plant runs at EIA's running cost, not JEDI's of 2010.

Energy Research Warehouse (ERW). A solar plant's operating jobs, earnings and output are JEDI's per-MW operating
figures, which rest on the model's own running cost of 2010, USD 19.93 a kW of DC nameplate. EIA's capital cost study
for AEO2025 (case 16, 150 MW AC, DC to AC ratio 1.3) puts fixed operation and maintenance at USD 3,035,000 a year, of
which 800,000 is the land lease, which pays a landowner and hires nobody. Without the lease that is USD 14.90 a kW AC,
or 11.46 a kW DC, in 2023 dollars: 42 percent of JEDI's figure once both are in the same year's dollars.

  1. the share is computed from the typed publisher's figures (site/data/forecast/solar_om.json, each with its document)
     and the page's own price index, and comes to 42 (0.4209);
  2. the model's default "Operating spending" for solar is that share, and stays 100 for every other technology;
  3. the list's test: 150 MW of solar in Texas gives 24.7 operating jobs a year within 0.5 (58.7 at JEDI's own cost),
     with the JEDI rows of tests/fixtures/forecast;
  4. the field's hover says "EIA's running cost without the land lease, 42 percent of the model's 2010 figure." with the
     42 computed, and the replication's own default (replication/impact/replicate.py) is the same.

    python -m unittest tests.test_c1010_imp07 -v
"""

import json
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
DATA = os.path.join(SITE, "data", "forecast")
URL = "file:///" + os.path.join(SITE, "lib", "forecast.ts").replace("\\", "/")
UI = "file:///" + os.path.join(SITE, "lib", "forecastui.ts").replace("\\", "/")
ROWS = os.path.join(ROOT, "tests", "fixtures", "forecast", "jedi_rows.json")
JS = """
const F = await import(process.argv[1]);
const fs = await import("node:fs");
const data = (n) => JSON.parse(fs.readFileSync(process.argv[2] + "/" + n, "utf-8"));
const P = { jediCosts: data("jedi_costs.json"), eiaCapex: data("eia_capex.json"), deflator: data("deflator.json"), capacity: data("capacity_factors.json"),
  sales: data("sales_tax.json"), income: data("income_tax.json"), property: data("property_rules.json"), taxable: data("jedi_taxable.json"), gas: data("gas.json"),
  exemptions: data("sales_exemptions.json"), solarOm: data("solar_om.json") };
const rows = JSON.parse(fs.readFileSync(process.argv[3], "utf-8")).rows;
const x = F.defaults(P, "utility_pv", "tx");
const r = F.run(x, rows, P, null), r100 = F.run({ ...x, om: 100 }, rows, P, null);
const others = Object.fromEntries(F.TECH_KEYS.filter((t) => t !== "utility_pv").map((t) => [t, F.defaults(P, t, "tx").om]));
console.log(JSON.stringify({ mw: x.mw, om: x.om, share: F.solarOmShare(P), jobs: F.stat(r, "o:jobs:total"), jobs100: F.stat(r100, "o:jobs:total"),
  cjobs: F.stat(r, "c:jobs:total"), cjobs100: F.stat(r100, "c:jobs:total"), others, va: F.defaults(P, "utility_pv", "va").om }));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheShare(unittest.TestCase):
    def test_the_file_holds_the_publishers_figures_with_their_documents(self):
        f = json.loads(src("site", "data", "forecast", "solar_om.json"))
        e, j = f["eia"], f["jedi"]
        self.assertEqual((e["fixed_om_usd_per_year"], e["land_lease_usd_per_year"], e["mw_ac"], e["dc_ac_ratio"], e["dollar_year"]), (3035000, 800000, 150, 1.3, 2023))
        self.assertEqual((j["om_usd_per_kw_dc"], j["dollar_year"]), (19.93, 2010))
        self.assertTrue(e["url"].startswith("https://www.eia.gov/"))
        self.assertTrue(j["url"].startswith("https://www.nlr.gov/"))
        self.assertNotIn("share", f)   # the 42 is computed, not typed

    def test_worked_out_here(self):
        f = json.loads(src("site", "data", "forecast", "solar_om.json"))
        d = json.loads(src("site", "data", "forecast", "deflator.json"))["index"]
        e, j = f["eia"], f["jedi"]
        eia = (e["fixed_om_usd_per_year"] - e["land_lease_usd_per_year"]) / (e["mw_ac"] * 1000) / e["dc_ac_ratio"] / d[str(e["dollar_year"])]
        jedi = j["om_usd_per_kw_dc"] / d[str(j["dollar_year"])]
        self.assertAlmostEqual(eia / jedi, 0.4209, places=4)
        self.assertEqual(round(100 * eia / jedi), 42)


@unittest.skipUnless(NODE, "node is not on this machine")
class TheModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = subprocess.run(["node", "--input-type=module", "-e", JS, URL, DATA, ROWS], capture_output=True, text=True, encoding="utf-8", timeout=300)
        if out.returncode != 0:
            raise AssertionError(out.stderr[-3000:])
        cls.r = json.loads(out.stdout.strip().splitlines()[-1])
        print(json.dumps(cls.r))

    def test_solars_default(self):
        self.assertAlmostEqual(self.r["share"], 0.4209, places=4)
        self.assertEqual(self.r["om"], 42)
        self.assertEqual(self.r["va"], 42)
        self.assertEqual(self.r["mw"], 150)

    def test_every_other_technology_keeps_jedis_own(self):
        self.assertEqual(set(self.r["others"].values()), {100})

    def test_150_mw_in_texas(self):
        self.assertAlmostEqual(self.r["jobs"], 24.7, delta=0.5)
        self.assertAlmostEqual(self.r["jobs"], self.r["jobs100"] * 0.42, places=6)
        # construction does not move
        self.assertEqual(self.r["cjobs"], self.r["cjobs100"])


class TheWords(unittest.TestCase):
    def test_the_hover(self):
        ui = src("site", "lib", "forecastui.ts")
        self.assertIn("EIA's running cost without the land lease, ${Math.round(100 * solarOmShare(P))} percent of the model's ${", ui)

    def test_the_hover_links_both_documents(self):
        ui, view = src("site", "lib", "forecastui.ts"), src("site", "app", "impact", "Forecast.tsx")
        self.assertIn("{ href: P.solarOm.eia.url, text:", ui)
        self.assertIn("{ href: P.solarOm.jedi.url, text:", ui)
        self.assertIn("data-source-link={k}", view)

    def test_the_replication_has_the_same_default(self):
        rep = src("replication", "impact", "replicate.py")
        self.assertIn("solar_om.json", rep)
        self.assertIn("def solar_om_pct(", rep)

    @unittest.skipUnless(NODE, "node is not on this machine")
    def test_the_replications_default_is_42(self):
        code = "import sys; sys.path.insert(0, sys.argv[1]); import replicate as r; print(r.solar_om_pct())"
        out = subprocess.run([sys.executable, "-c", code, os.path.join(ROOT, "replication", "impact")], capture_output=True, text=True, timeout=120, cwd=ROOT)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        self.assertEqual(out.stdout.strip().splitlines()[-1], "42")


if __name__ == "__main__":
    unittest.main()
