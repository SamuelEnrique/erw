"""The severance calculator's price box follows the report period (decided by chain 795 on 29 November 2026; entry 54 of
docs/reviews/rulings-ranked-2026-11-17.md, first built in session 7702).

Energy Research Warehouse (ERW). The page's own functions (site/lib/severance.ts boxPrice and compute) on the rules file,
with October 2026's means as the price the page opened on (gas USD 2.99, oil 102.07) and the months' own means beside it:

- the box follows the period: 1,860 Mcf of Texas gas in August 2026, tax at the base rate USD 417.11 before, 389.21 after;
  1,000 barrels of Texas oil, 4,695.22 before, 3,859.40 after;
- a price the reader typed is never replaced by a period, nor is an emptied box filled;
- with no credit ticked, or a month not held, the box holds the price the page opened on.

    python -m unittest tests.test_severance_price_box -v
"""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
JS = """
const S = await import("./lib/severance.ts");
const fs = await import("node:fs");
const rules = JSON.parse(fs.readFileSync("data/severance_rules.json", "utf8"));
const means = { gas: { "2026-07": { value: 2.91, label: "July" }, "2026-08": { value: 2.79, label: "August" } }, oil: { "2026-08": { value: 83.9, label: "August" } } };
const start = { gas: 2.99, oil: 102.07 };
const cents = (v) => Math.round(Math.round(v * 1e6) / 1e4) / 100;
const tax = (product, volume, b) => b.price === "" ? null : cents(S.compute(rules, { state: "TX", product, volume, price: b.price }).baseTotal);
const at = (product, volume, typed, period) => { const b = S.boxPrice(typed, period, means[product], start[product]); return { ...b, tax: tax(product, volume, b) }; };
console.log(JSON.stringify({
  open_gas: at("gas", 1860, null, undefined), open_oil: at("oil", 1000, null, undefined),
  august_gas: at("gas", 1860, null, "2026-08"), august_oil: at("oil", 1000, null, "2026-08"), july_gas: at("gas", 1860, null, "2026-07"),
  not_held: at("gas", 1860, null, "2020-01"), typed: at("gas", 1860, 2.5, "2026-08"), typed_other: at("gas", 1860, 2.5, "2026-07"),
  typed_same: at("gas", 1860, 2.99, "2026-08"), typed_zero: at("gas", 1860, 0, "2026-08"), emptied: at("gas", 1860, "", "2026-08"),
  none: S.boxPrice(null, undefined, undefined, null) }));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheWords(unittest.TestCase):
    def test_the_page_the_fold_and_the_note_say_it(self):
        calc = src("site", "app", "severance", "Calculator.tsx")
        self.assertIn("A price you typed is never replaced", calc)
        self.assertIn("boxPrice(typed, inForce, means?.[kind]", calc)
        self.assertNotIn("The price box is not changed by this list.", calc)
        self.assertIn("a price the reader typed is never replaced", src("site", "app", "severance", "Decisions.tsx"))
        self.assertIn("is never replaced by the period", src("docs", "methods", "severance.md"))
        self.assertIn("means={means}", src("site", "app", "severance", "page.tsx"))


@unittest.skipUnless(shutil.which("node"), "node is not on this machine")
class TheBox(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = subprocess.run([shutil.which("node"), "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS],
                           cwd=SITE, capture_output=True, text=True, timeout=600)
        if p.returncode != 0:
            raise AssertionError(p.stderr[-2000:])
        cls.r = json.loads(p.stdout.strip().splitlines()[-1])

    def test_it_follows_the_report_period(self):
        self.assertEqual((self.r["august_gas"]["price"], self.r["august_gas"]["from"], self.r["august_gas"]["tax"]), (2.79, "period", 389.21))
        self.assertEqual((self.r["july_gas"]["price"], self.r["july_gas"]["tax"]), (2.91, 405.95))
        self.assertEqual((self.r["august_oil"]["price"], self.r["august_oil"]["tax"]), (83.9, 3859.4))

    def test_a_typed_price_is_never_replaced(self):
        for k, v in (("typed", 2.5), ("typed_other", 2.5), ("typed_same", 2.99), ("typed_zero", 0)):
            self.assertEqual((self.r[k]["price"], self.r[k]["from"]), (v, "typed"), k)
        self.assertEqual((self.r["emptied"]["price"], self.r["emptied"]["from"]), ("", "typed"))

    def test_the_page_as_it_opens_does_not_move(self):
        self.assertEqual((self.r["open_gas"]["tax"], self.r["open_oil"]["tax"]), (417.11, 4695.22))
        self.assertEqual((self.r["not_held"]["price"], self.r["not_held"]["from"]), (2.99, "start"))
        self.assertEqual(self.r["none"], {"price": "", "from": "start"})


if __name__ == "__main__":
    unittest.main()
