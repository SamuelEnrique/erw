"""Louisiana condensate on its gross value, on /severance (session 11408, chain 770 part C; weekend page 2026-11-28, part
3.3; audit docs/reviews/severance-model-audit-2026-11-26.md, finding 2; decided by chain 795 on 29 November 2026).

Louisiana condensate is taxed without the trucking, barging and pipeline deduction, as the statute's "gross
value" reads (site/data/severance_rules.json, LA value_deduction products oil only). Measured through the page's own
library: 1,000 bbl at USD 102.07 with USD 2 a barrel owed USD 12,508.75 until then and owe 12,758.75 now (+250.00);
with no fee typed (the default) they owe 12,758.75, as before. Louisiana oil keeps its deduction.

Turned round by chain 1010 (item TAX-06, 29 December 2026, an OWNER item: it reverses the landing above and waits for
Samuel's ruling). The second sentence of La. R.S. 47:633(A)(4) says condensate's gross value "shall be determined in
accordance with the provisions of Subparagraph (3)(a)", oil's rule, which takes the fees off. So this file now holds
the other reading: the deduction is oil's and condensate's, and 1,000 bbl at USD 102.07 with USD 2 a barrel owe
12,508.75 again. tests/test_c1010_tax06.py holds the item's own case."""
import json
import os
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LIB = "file:///" + os.path.join(ROOT, "site", "lib", "severance.ts").replace("\\", "/")
RULES = os.path.join(ROOT, "site", "data", "severance_rules.json")
JS = """
const { compute } = await import(process.argv[1]);
const fs = await import("node:fs");
const rules = JSON.parse(fs.readFileSync(process.argv[2], "utf-8"));
const c = { state: "LA", product: "condensate", volume: 1000, price: 102.07 };
const o = { ...c, product: "oil" };
console.log(JSON.stringify({ none: compute(rules, { ...c, transport: 0 }).baseTotal, two: compute(rules, { ...c, transport: 2 }).baseTotal,
  oilNone: compute(rules, { ...o, transport: 0 }).baseTotal, oilTwo: compute(rules, { ...o, transport: 2 }).baseTotal }));
"""


class LouisianaCondensateOnGrossValue(unittest.TestCase):
    def setUp(self):
        with open(RULES, encoding="utf-8") as f:
            self.la = json.load(f)["states"]["LA"]

    def test_the_rules(self):
        self.assertEqual(self.la["value_deduction"]["products"], ["oil", "condensate"])
        self.assertIn("condensate on its gross value at the time and place of severance, which the second sentence of La. R.S. 47:633(A)(4) "
                      "says is determined as oil's value is", self.la["basis_note"])
        self.assertIn("or the posted field price", self.la["basis_note"])
        self.assertIn("twelve and one-half percent of gross value", self.la["products"]["condensate"]["base"][0]["quote"])

    def test_the_words(self):
        with open(os.path.join(ROOT, "site", "app", "severance", "Decisions.tsx"), encoding="utf-8") as f:
            self.assertIn("fees on oil and condensate (the statute says condensate's gross value is determined as oil's value is)", f.read())
        with open(os.path.join(ROOT, "docs", "methods", "severance.md"), encoding="utf-8") as f:
            self.assertIn("Louisiana condensate: the same deduction as oil since chain 1010", f.read())

        with open(os.path.join(ROOT, "site", "lib", "lease.ts"), encoding="utf-8") as f:
            lease = f.read()
        self.assertIn("Louisiana oil and condensate: trucking, barging and pipeline fees, USD per bbl", lease)
        self.assertNotIn("condensate is taxed on its gross value", lease)

    def test_the_figures(self):
        out = subprocess.run(["node", "--input-type=module", "-e", JS, LIB, RULES], capture_output=True, text=True, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr)
        r = json.loads(out.stdout.strip().splitlines()[-1])
        self.assertAlmostEqual(r["none"], 12758.75, places=6)
        self.assertAlmostEqual(r["two"], 12508.75, places=6)               # the deduction on condensate, as on oil (chain 1010, TAX-06)
        self.assertAlmostEqual(r["oilNone"] - r["oilTwo"], 250.0, places=6)  # oil keeps it: 12.5 percent of USD 2 x 1,000 bbl


if __name__ == "__main__":
    unittest.main()
