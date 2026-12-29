"""Chain 1010, item PRI-01: /congestion leads with the limit's average shadow price, not with a sum called a cost.

Energy Research Warehouse (ERW). The page opened with "the costliest limit was X: its shadow price summed to N USD per
MWh over the H hours it bound". A sum of prices over hours is not a price per MWh and it is not a cost: no flow is
published. The owner's list (chain 1010, PRI-01): lead with "the limit with the highest average shadow price was <name>:
<avg> USD per MWh over every hour of the period, <mean> over the <n> hours it bound", the average being the sum over
the hours held; keep the summed column, headed "Summed, USD per MW"; remove "costliest". Its test: the default view holds
38.55 on the file of 25 December and no "summed to"; SPP 2025 gives 63.25.

  1. the arithmetic: the sum over the hours of the days held, 24 a day. The file of 25 December 2026 (built
     00:31 UTC, the list's file) held 358 days of 2026 and a sum of 331,252.7 for SPP's first limit: 38.55. SPP's 2025,
     on the committed file: 63.25;
  2. the page drawn (node, without a build; skipped where node or the site's packages are absent): each view's lead
     holds the average worked out here from the committed file, the mean and the hours of the same limit, and neither
     "summed to" nor "costliest"; the summed column is headed "Summed, USD per MW" and still holds the sum;
  3. the builder's rule in words and the method note say what the sum is and what the average is.

    python -m unittest tests.test_c1010_pri01 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def page_file():
    return json.loads(src("site", "data", "conditions", "congestion.json"))


def average(cost, days):
    """The sum over the hours it bound, over every hour of the days held."""
    return cost / (days * 24)


def first_by_cost(F, op, year):
    O = F["constraints"][op]
    k = O["top"][year]["by_cost"][0]
    c = O["constraints"][k]
    y = c if year == "all" else c["by_year"][year]
    days = sum(O["days_held"].values()) if year == "all" else O["days_held"][year]
    return k, y, days


class TheArithmetic(unittest.TestCase):
    def test_the_file_of_25_december(self):
        # the list's file (main at 324251b, built 2026-12-25T00:31:28Z): SPP's first limit of 2026, 358 days held
        self.assertEqual(f"{average(331252.7, 358):.2f}", "38.55")

    def test_spp_2025_on_the_committed_file(self):
        k, y, days = first_by_cost(page_file(), "spp", "2025")
        self.assertEqual(k.split("|")[0], "spp:OSAWEBCLESOO")
        self.assertEqual(days, 365)
        self.assertEqual(f"{average(y['cost'], days):.2f}", "63.25")

    def test_the_order_by_sum_is_the_order_by_average(self):
        # one period, one divisor: the list ranked by the sum is the list ranked by the average, so the lead names the
        # first row of the page's own "cost" list
        F = page_file()
        for op in ("spp", "caiso"):
            O = F["constraints"][op]
            year = O["years"][-1]
            costs = [O["constraints"][k]["by_year"][year]["cost"] for k in O["top"][year]["by_cost"]]
            self.assertEqual(costs, sorted(costs, reverse=True), op)


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")), "node or the site's packages are absent")
class ThePageDrawn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        qs = [{}, {"op": "spp", "year": "2025"}, {"op": "caiso"}, {"op": "spp", "year": "all"}]
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/draw-congestion-lead.mjs"] + [json.dumps(q) for q in qs],
                           capture_output=True, text=True, encoding="utf-8", timeout=300, cwd=SITE)
        cls.err = r.stderr[-1500:]
        cls.code = r.returncode
        cls.lines = [json.loads(x) for x in r.stdout.splitlines() if x.startswith("{")]
        cls.qs = qs

    def test_each_lead(self):
        self.assertEqual(self.code, 0, self.err)
        self.assertEqual(len(self.lines), len(self.qs))
        F = page_file()
        for d in self.lines:
            op = d["q"].get("op", "spp")
            year = d["q"].get("year", F["constraints"][op]["years"][-1])
            k, y, days = first_by_cost(F, op, year)
            lead = d["lead"]
            self.assertIn("the limit with the highest average shadow price was ", lead)
            self.assertIn(f": {average(y['cost'], days):,.2f} USD per MWh over every hour of the period, {y['abs_mean']:,.2f} over the {y['hours']:,} hours it bound.", lead)
            self.assertNotIn("summed to", lead)
            self.assertNotIn("costliest", lead)
            hours, cost = d["tables"]
            self.assertEqual(cost["head"][1], "Summed, USD per MW")
            self.assertEqual(hours["head"][4], "Summed, USD per MW")
            self.assertEqual(cost["first"][1], f"{round(y['cost']):,}")          # the sum is still in its column

    def test_spp_2025_reads_63_25(self):
        d = next(x for x in self.lines if x["q"] == {"op": "spp", "year": "2025"})
        self.assertIn(": 63.25 USD per MWh over every hour of the period, 255.43 over the 2,169 hours it bound.", d["lead"])


class TheWords(unittest.TestCase):
    def test_the_page(self):
        p = src("site", "app", "congestion", "page.tsx")
        self.assertNotIn("costliest", p)
        self.assertNotIn("summed to", p)
        self.assertIn('"Summed, USD per MW"', p)
        self.assertIn("periodAverage(", p)
        lib = src("site", "lib", "congestion.ts")
        self.assertIn("export function periodAverage(cost: number | null, days: number): number | null", lib)
        self.assertIn("cost / (days * 24)", lib)

    def test_the_builders_rule(self):
        b = src("warehouse", "derived", "congestion_page.py")
        self.assertIn("in USD per MW", b)
        self.assertIn("average shadow price", b)
        self.assertNotIn("A constraint's cost here is", b)

    def test_the_decision_and_the_note(self):
        d = src("site", "app", "congestion", "Decisions.tsx")
        self.assertIn("average shadow price over every hour of the period", d)
        n = src("docs", "methods", "grid_congestion.md")
        self.assertIn("average shadow price over every hour of the period", n)

    def test_no_em_dash(self):
        for p in (("site", "app", "congestion", "page.tsx"), ("site", "app", "congestion", "Decisions.tsx"), ("site", "lib", "congestion.ts"),
                  ("warehouse", "derived", "congestion_page.py"), ("docs", "methods", "grid_congestion.md"), ("tests", "test_c1010_pri01.py"),
                  ("site", "scripts", "draw-congestion-lead.mjs")):
            self.assertNotIn(EM, src(*p), "/".join(p))


if __name__ == "__main__":
    unittest.main()
