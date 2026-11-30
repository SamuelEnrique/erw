"""Washington's geothermal plant on /impact by the state's steam and gas column (decided by chain 795 on 29 November 2026;
entry 17 of docs/reviews/rulings-ranked-2026-11-17.md, first built in session 7706).

Energy Research Warehouse (ERW). wa_geothermal_property (site/data/forecast/property_rules.json) takes the Department of
Revenue's Trend I column 7.5, the gas plants' column, read through the Department's 2026 Decision Flow Chart; until then
the plant was held at its capital cost. Pinned with the page's own functions, Washington geothermal as opened (50 MW, levy
8.96, the state's average): property over the life USD 80.89 to 34.66 million, the first year 2.02 to 1.87; with JEDI's
rows, taxes, present value 25.20 to 15.48 million.

    python -m unittest tests.test_impact_washington_geothermal -v
"""
import json
import os
import shutil
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from impact_cases import JEDI_CSV, M, SITE, run_cases  # noqa: E402

JS = """
const F = await import("./lib/forecast.ts");
const D = await import("./lib/forecastdata.ts");
const P = D.params();
const x = F.defaults(P, "geothermal", "wa");
let sum = 0;
for (let i = 0; i < x.life; i++) sum += F.propertyTax(P, x, i).tax;
console.log(JSON.stringify({ mw: x.mw, life: x.life, levy: x.levy, y1: F.propertyTax(P, x, 0).tax, sum }));
"""


class TheRule(unittest.TestCase):
    def test_the_column_and_the_hover(self):
        with open(os.path.join(SITE, "data", "forecast", "property_rules.json"), encoding="utf-8") as f:
            rules = {r["id"]: r for r in json.load(f)["states"]["wa"]["rules"]}
        geo, gas = rules["wa_geothermal_property"], rules["wa_gas_property"]
        self.assertEqual((geo["schedule_pct"], geo["then_pct"]), (gas["schedule_pct"], 15))
        self.assertIn("read through their Decision Flow Chart", geo["tip"])
        self.assertIn("is a reading, not the Department's words", geo["tip"])
        self.assertNotIn("not the Department's assignment", geo["tip"])


@unittest.skipUnless(shutil.which("node"), "node is not on this machine")
class ThePropertyTax(unittest.TestCase):
    def test_as_opened(self):
        p = subprocess.run([shutil.which("node"), "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS],
                           cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(p.returncode, 0, p.stderr[-2000:])
        r = json.loads(p.stdout.strip().splitlines()[-1])
        self.assertEqual((r["mw"], r["levy"], M(r["sum"]), M(r["y1"])), (50, 8.96, 34.66, 1.87))


@unittest.skipUnless(JEDI_CSV, "nlr_jedi_multipliers.csv is not on this machine")
class TheTaxesTogether(unittest.TestCase):
    def test_washington_geothermal(self):
        f = run_cases([{"id": "wa", "tech": "geothermal", "state": "wa", "given": {}}])["wa"]
        self.assertEqual((M(f["sums"]["property"]), M(f["y1"]["property"]), M(f["pv"]["taxes"])), (34.66, 1.87, 15.48))


if __name__ == "__main__":
    unittest.main()
