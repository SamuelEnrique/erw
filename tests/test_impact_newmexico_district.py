"""New Mexico's district production tax on /impact (decided by chain 795 on 29 November 2026; entry 51 of
docs/reviews/rulings-ranked-2026-11-17.md).

Energy Research Warehouse (ERW). New Mexico's ad valorem production tax is by district and the forecast gives none: a gas
plant's severance counts it at the statewide average the Legislative Finance Committee prints, 0.88 percent of value
(site/data/forecast/gas.json, district_production_tax), where it was not counted before. Pinned with the page's own code:
New Mexico's default gas plant with all its fuel from the state, USD 12.26 million a year before, 13.62 after; Texas and
Louisiana as before; /severance's own rules, which keep the reader's district, not touched.

    python -m unittest tests.test_impact_newmexico_district -v
"""
import json
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
JS = """
const F = await import("./lib/forecast.ts");
const D = await import("./lib/forecastdata.ts");
const S = await import("./lib/severance.ts");
const fs = await import("node:fs");
const P = D.params();
const plain = JSON.parse(fs.readFileSync("data/severance_rules.json", "utf8"));
const tax = (rules, st, v, p) => { const r = S.compute(rules, { state: st, product: "gas", volume: v, price: p }); return r.baseTotal + r.fees.reduce((a, f) => a + f.amount, 0); };
const out = {};
for (const st of ["tx", "la", "nm"]) {
  const x = F.defaults(P, "natural_gas", st);
  const mcf = x.mw * 8760 * x.cf * x.heat / 1000 / (P.gas.btu_per_cf / 1000), price = x.gasprice * (P.gas.btu_per_cf / 1000);
  out[st] = { value: mcf * price, before: tax(plain, st.toUpperCase(), mcf, price), after: tax(D.gasSeverance(), st.toUpperCase(), mcf, price), mcf, price,
    check: tax(F.withDistrictAverage(plain, P.gas), st.toUpperCase(), mcf, price) };
}
console.log(JSON.stringify(out));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheRate(unittest.TestCase):
    def test_the_rate_and_its_document(self):
        r = json.loads(src("site", "data", "forecast", "gas.json"))["district_production_tax"]
        self.assertEqual(list(r), ["nm"])
        self.assertEqual(r["nm"]["rate_pct"], 0.88)
        self.assertIn("Legislative Finance Committee", r["nm"]["source"])
        self.assertTrue(r["nm"]["url"].startswith("https://www.nmlegis.gov/handouts/"))

    def test_the_page_and_the_note_name_the_document(self):
        for path in (("site", "app", "impact", "Forecast.tsx"), ("site", "lib", "forecastui.ts"), ("docs", "methods", "forecast.md")):
            text = src(*path)
            self.assertIn("0.88 percent of value", text, path)
            self.assertIn("Severance Taxes and the Permanent Fund", text, path)
        self.assertNotIn("no district is given: it is not counted", src("docs", "methods", "forecast.md"))


@unittest.skipUnless(shutil.which("node"), "node is not on this machine")
class TheTax(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = subprocess.run([shutil.which("node"), "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS],
                           cwd=SITE, capture_output=True, text=True, timeout=600)
        if p.returncode != 0:
            raise AssertionError(p.stderr[-2000:])
        cls.r = json.loads(p.stdout.strip().splitlines()[-1])

    def test_new_mexico(self):
        nm = self.r["nm"]
        self.assertEqual((round(nm["before"] / 1e6, 2), round(nm["after"] / 1e6, 2)), (12.26, 13.62))
        self.assertAlmostEqual(nm["after"] - nm["before"], nm["value"] * 0.0088, places=2)
        self.assertAlmostEqual(nm["check"], nm["after"], places=2)   # what check-values recomputes with

    def test_texas_and_louisiana_as_before(self):
        for st in ("tx", "la"):
            self.assertEqual(self.r[st]["after"], self.r[st]["before"], st)

    def test_the_replication_agrees(self):
        sys.path.insert(0, os.path.join(ROOT, "replication", "impact"))
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("impact_replicate_nm", os.path.join(ROOT, "replication", "impact", "replicate.py"))
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
        finally:
            sys.path.pop(0)
        P = m.Params()
        for st in ("tx", "la", "nm"):
            self.assertAlmostEqual(m.severance(P, st, self.r[st]["mcf"], self.r[st]["price"]), self.r[st]["after"], places=2, msg=st)


if __name__ == "__main__":
    unittest.main()
