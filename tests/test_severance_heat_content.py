"""A thousand cubic feet of gas at EIA's 1,034 Btu a cubic foot (2024) on /severance (decided by chain 795 on 29 November 2026;
entry 65 of docs/reviews/rulings-ranked-2026-11-17.md, first built in sessions 7702 and 11405 for the calculator alone).

Energy Research Warehouse (ERW). Henry Hub is quoted per MMBtu and gas is taxed per Mcf. One constant in one place,
site/data/forecast/gas.json's btu_per_cf, which /impact already prices with, now gives the price per Mcf on the calculator,
the Lease tab and the lease finder (warehouse/derived/severance_screen.py) together; one Mcf was priced as one MMBtu until
then. The page's own functions, no network:

- one well's 46,500 Mcf of Texas gas at Henry Hub's USD 2.99: USD 10,427.63 before, 10,782.16 after; New Mexico 11,039.38
  before, 11,414.72 after; Louisiana, per Mcf, 7,040.10 both ways; oil not moved;
- the Lease tab's 1,860 Mcf of August 2026 at USD 2.79: 389.21 before, 402.44 after;
- /impact's figure is the same: its heat content is this file's.

    python -m unittest tests.test_severance_heat_content -v
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
JS = """
process.env.SUPABASE_URL = "http://localhost:9/rest/v1/"; process.env.SUPABASE_ANON_KEY = "stand-in";
const day = (entity, m, d, value) => ({ entity, variable: "spot_price", ts_utc: `${m}-${d}T00:00:00Z`, value, unit: "x", freq: "P1D" });
const rows = [["2026-08", 2.79], ["2026-10", 2.99], ["2026-11", 3]].flatMap(([m, v]) => [day("eia:henry_hub", m, "03", v), day("eia:wti_cushing", m, "03", 80)]);
globalThis.fetch = async (url) => { const q = new URL(String(url)).searchParams; const e = (q.get("entity") ?? "").replace(/^eq\\./, "");
  return new Response(JSON.stringify(rows.filter((r) => r.entity === e).slice(Number(q.get("offset") ?? 0))), { status: 200, headers: { "content-type": "application/json" } }); };
const P = await import("./lib/leaseprices.ts");
const S = await import("./lib/severance.ts");
const L = await import("./lib/lease.ts");
const D = await import("./lib/forecastdata.ts");
const fs = await import("node:fs");
const rules = JSON.parse(fs.readFileSync("data/severance_rules.json", "utf8"));
const cents = (v) => Math.round(Math.round(v * 1e6) / 1e4) / 100;
const tax = (state, product, volume, price) => cents(S.compute(rules, { state, product, volume, price }).baseTotal);
const book = { oil: await P.monthMeans("eia:wti_cushing", "WTI Cushing", "per barrel", ""), gas: await P.gasMonthMeans() };
const row = L.COLUMNS.map((c) => ({ state: "TX", well_id: "G", month: "2026-08", gas_mcf: 1860, well_type: "gas" })[c] ?? "").join(",");
const typedRow = L.COLUMNS.map((c) => ({ state: "TX", well_id: "G", month: "2026-08", gas_mcf: 1860, gas_price: 2.79, well_type: "gas" })[c] ?? "").join(",");
const lease = (r) => L.analyzeLease(rules, S, L.parseLease([L.COLUMNS.join(","), r].join("\\n"), rules).rows, { prices: book, ticks: {} }).lines[0];
const a = lease(row), t = lease(typedRow);
console.log(JSON.stringify({ k: P.MMBTU_PER_MCF, impact: D.params().gas.btu_per_cf, oct: P.perMcf(2.99), words: P.perMcfWords(2.99), book: book.gas, oil: book.oil["2026-10"].value,
  tx: [tax("TX", "gas", 46500, 2.99), tax("TX", "gas", 46500, P.perMcf(2.99))], nm: [tax("NM", "gas", 46500, 2.99), tax("NM", "gas", 46500, P.perMcf(2.99))],
  la: [tax("LA", "gas", 46500, 2.99), tax("LA", "gas", 46500, P.perMcf(2.99))], aug: [tax("TX", "gas", 1860, 2.79), tax("TX", "gas", 1860, P.perMcf(2.79))],
  lease: cents(a.base), leaseLabel: a.priceSource, leaseTyped: cents(t.base) }));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class OnePlace(unittest.TestCase):
    def test_the_constant_is_gas_json_and_the_three_surfaces_read_it(self):
        g = json.loads(src("site", "data", "forecast", "gas.json"))
        self.assertEqual((g["btu_per_cf"], g["btu_per_cf_source"]["year"]), (1034, 2024))
        self.assertIn("gasData.btu_per_cf", src("site", "lib", "leaseprices.ts"))
        self.assertIn("perMcf(h.value)", src("site", "app", "severance", "page.tsx"))
        self.assertEqual(src("site", "app", "severance", "lease", "view.tsx").count("attempt(gasMonthMeans)"), 1)
        self.assertEqual(src("site", "app", "severance", "lease", "real", "page.tsx").count("attempt(gasMonthMeans)"), 2)
        self.assertIn('GAS_JSON = os.path.join(ROOT, "site", "data", "forecast", "gas.json")', src("warehouse", "derived", "severance_screen.py"))
        self.assertIn('json.load(f)["btu_per_cf"] / 1000', src("warehouse", "derived", "severance_screen.py"))

    def test_no_word_says_one_to_one(self):
        for p in (("site", "app", "severance", "page.tsx"), ("site", "app", "severance", "lease", "view.tsx"), ("site", "app", "severance", "lease", "real", "page.tsx"),
                  ("site", "app", "severance", "Decisions.tsx"), ("warehouse", "derived", "severance_screen.py")):
            self.assertNotIn("as if one Mcf held one MMBtu", src(*p), p)
        self.assertIn("1,034 Btu a cubic foot, 2024", src("site", "app", "severance", "Decisions.tsx"))
        self.assertIn("times 1.034 MMBtu per Mcf", src("site", "lib", "lease.ts"))
        note = src("docs", "methods", "severance.md")
        self.assertNotIn("as if one Mcf held one MMBtu", note)
        self.assertIn("| One Mcf is priced as 1.034 MMBtu |", note)

    def test_the_replication(self):
        spec = importlib.util.spec_from_file_location("severance_replicate_heat", os.path.join(ROOT, "replication", "severance", "replicate.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        self.assertEqual(m.per_mcf(2.99), 3.09166)
        rules = m.Rules(os.path.join(SITE, "data", "severance_rules.json"))
        self.assertAlmostEqual(m.tax(rules, "TX", "gas", 46500, m.per_mcf(2.99))["base"], 10782.16425, places=5)
        do = src("replication", "severance", "replicate.do")
        self.assertIn("10000 * gas * 1.034 * 0.075", do)
        self.assertIn("* heat * 0.075", src("replication", "severance", "crosscheck.py"))
        self.assertTrue(re.search(r"2318\.74 \(2318\.745", do))


@unittest.skipUnless(shutil.which("node"), "node is not on this machine")
class TheFigures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = subprocess.run([shutil.which("node"), "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
        if p.returncode != 0:
            raise AssertionError(p.stderr[-2000:])
        cls.r = json.loads(p.stdout.strip().splitlines()[-1])

    def test_the_constant_and_impacts(self):
        self.assertEqual((self.r["k"], self.r["impact"], self.r["oct"]), (1.034, 1034, 3.09166))
        self.assertEqual(self.r["words"], ", times 1.034 MMBtu per Mcf (EIA's heat content of natural gas, 1,034 Btu a cubic foot, 2024): $3.09166 per Mcf")

    def test_the_calculator(self):
        self.assertEqual(self.r["tx"], [10427.63, 10782.16])
        self.assertEqual(self.r["nm"], [11039.38, 11414.72])
        self.assertEqual(self.r["la"], [7040.1, 7040.1])

    def test_the_lease_tab(self):
        self.assertEqual(self.r["aug"], [389.21, 402.44])
        self.assertEqual(self.r["lease"], 402.44)                       # the Lease tab's, the calculator's for the month
        self.assertIn("$2.79 per MMBtu, times 1.034 MMBtu per Mcf", self.r["leaseLabel"])
        self.assertEqual(self.r["leaseTyped"], 389.21)                  # a file's own price is per Mcf and is not moved
        self.assertEqual((self.r["book"]["2026-10"]["value"], self.r["oil"]), (3.09166, 80))


if __name__ == "__main__":
    unittest.main()
