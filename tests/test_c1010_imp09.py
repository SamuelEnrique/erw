"""Chain 1010, item IMP-09 (lane "sit", session 49101): /impact's income tax can be worked on the wages' share of earnings.

Energy Research Warehouse (ERW). JEDI's earnings are wages, salaries and benefits. /impact taxed each job's whole average
earnings as one single filer's wages, which is more than a state taxes. The list asks for the tax on 70 percent of the
earnings, the Bureau of Labor Statistics' share of wages in compensation. That 70 could not be worked out again: the
ERW holds no document with it and the Bureau's site refuses an automated reader. So the share is a parameter of the model,
the downloads and the replication (site/data/forecast/earnings_wages.json), it holds no number, and the page says the
tax on the whole of the earnings is an upper reading.

  1. the model taxes the share it is given: with 0.70, 300 MW of solar in Virginia at JEDI's own operating spending
     pays USD 14.53 million of income tax over the life, the list's figure (22.77 million on the whole); at the page's
     default operating spending since IMP-07 (42 percent) it is 9.00 million;
  2. with no share typed the figures are the ones the page had;
  3. the file holds no number, and the page's hover says "upper reading" and marks the share as 1;
  4. the downloaded Python and the replication work the same share.

    python -m unittest tests.test_c1010_imp09 -v
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
DATA = os.path.join(SITE, "data", "forecast")
LIB = "file:///" + os.path.join(SITE, "lib").replace("\\", "/") + "/"
ROWS = os.path.join(ROOT, "tests", "fixtures", "forecast", "jedi_rows.json")
JS = """
const F = await import(process.argv[1] + "forecast.ts");
const X = await import(process.argv[1] + "forecastfiles.ts");
const fs = await import("node:fs");
const data = (n) => JSON.parse(fs.readFileSync(process.argv[2] + "/" + n, "utf-8"));
const P = { jediCosts: data("jedi_costs.json"), eiaCapex: data("eia_capex.json"), deflator: data("deflator.json"), capacity: data("capacity_factors.json"),
  sales: data("sales_tax.json"), income: data("income_tax.json"), property: data("property_rules.json"), taxable: data("jedi_taxable.json"), gas: data("gas.json"),
  exemptions: data("sales_exemptions.json"), solarOm: data("solar_om.json") };
const file = data("earnings_wages.json");
const rows = JSON.parse(fs.readFileSync(process.argv[3], "utf-8")).rows.filter((r) => r.entity.includes(":utility_pv:va:"));
const P70 = { ...P, wages: { share: 0.7 } }, Pfile = { ...P, wages: { share: file.wages_share_of_earnings } };
const x = { ...F.defaults(P, "utility_pv", "va"), mw: 300 }, x100 = { ...x, om: 100 };
const run = (p, y) => F.run(y, rows, p, null);
const byHand = (y, s) => run(P, y).years.reduce((t, q) => t + (q.jobs.total > 0 ? q.jobs.total * F.incomeTax(P.income.states.va, s * q.earnings.total / q.jobs.total) : 0), 0);
const r70 = run(P70, x100);
console.log(JSON.stringify({
  om: x.om, whole100: run(P, x100).sums.income, at70_100: r70.sums.income, hand70_100: byHand(x100, 0.7),
  whole: run(P, x).sums.income, at70: run(P70, x).sums.income, file: run(Pfile, x).sums.income,
  earnings: [run(P, x100).sums.earnings, r70.sums.earnings], jobs: [run(P, x100).sums.jobs, r70.sums.jobs],
  shares: [F.wageShare(P), F.wageShare(P70), F.wageShare({ ...P, wages: { share: null } }), F.wageShare({ ...P, wages: { share: 0 } }), F.wageShare({ ...P, wages: { share: 1.2 } })],
  python: X.pythonOf(P70, { a: x100, b: x }, { a: rows, b: rows }, { a: r70, b: run(P70, x) }),
  stata: X.stataOf(P70, { a: x100, b: x }, { a: rows, b: rows }, { a: r70, b: run(P70, x) }),
  stataWhole: X.stataOf(P, { a: x100, b: x }, { a: rows, b: rows }, { a: run(P, x100), b: run(P, x) }),
}));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


M = lambda v: round(v / 1e6, 2)


@unittest.skipUnless(NODE, "node is not on this machine")
class TheModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", JS, LIB, DATA, ROWS], capture_output=True, text=True, encoding="utf-8", timeout=300)
        if out.returncode != 0:
            raise AssertionError(out.stderr[-3000:])
        cls.r = json.loads(out.stdout.strip().splitlines()[-1])
        print({k: v for k, v in cls.r.items() if k not in ("python", "stata", "stataWhole")})

    def test_the_lists_figure_at_70_percent(self):
        r = self.r
        self.assertEqual(M(r["at70_100"]), 14.53)
        self.assertEqual(M(r["whole100"]), 22.77)
        self.assertAlmostEqual(r["at70_100"], r["hand70_100"], delta=1e-6 * r["at70_100"])

    def test_at_the_pages_default_operating_spending(self):
        r = self.r
        self.assertEqual(r["om"], 42)
        self.assertEqual(M(r["at70"]), 9.0)
        self.assertEqual(M(r["whole"]), 14.1)

    def test_only_the_income_tax_moves(self):
        self.assertEqual(self.r["earnings"][0], self.r["earnings"][1])
        self.assertEqual(self.r["jobs"][0], self.r["jobs"][1])

    def test_no_share_typed_is_the_whole(self):
        self.assertEqual(self.r["file"], self.r["whole"])
        self.assertEqual(self.r["shares"], [1, 0.7, 1, 1, 1])

    def test_the_downloaded_python_works_the_share(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = os.path.join(tmp, "run.py")
            with open(f, "w", encoding="utf-8") as h:
                h.write(self.r["python"])
            out = subprocess.run([sys.executable, "-I", f], capture_output=True, text=True, encoding="utf-8", timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        self.assertNotIn("DIFFERENT", out.stdout)
        self.assertEqual(out.stdout.count("same"), 14, out.stdout)
        self.assertIn('d["wage_share"] * earn / jobs', self.r["python"])
        self.assertIn('wage_share\\":0.7', self.r["python"])   # the data are one JSON string inside the script

    def test_the_downloaded_stata_works_the_share(self):
        self.assertIn("gen double w = earnings / jobs * 0.7", self.r["stata"])
        self.assertIn("gen double w = earnings / jobs * 1", self.r["stataWhole"])


class TheFileAndTheWords(unittest.TestCase):
    def test_the_file_types_no_number(self):
        f = json.loads(src("site", "data", "forecast", "earnings_wages.json"))
        self.assertIsNone(f["wages_share_of_earnings"])
        self.assertIsNone(f["source"])
        self.assertIsNone(f["url"])
        self.assertIn("not_read", f)

    def test_the_page_reads_the_file(self):
        self.assertIn('import earningsWages from "@/data/forecast/earnings_wages.json";', src("site", "lib", "forecastdata.ts"))
        self.assertIn("wages: { share: earningsWages.wages_share_of_earnings", src("site", "lib", "forecastdata.ts"))

    def test_the_replication(self):
        code = "import sys; sys.path.insert(0, sys.argv[1]); import replicate as r; print(r.wage_share(), r.wage_share(0.7), r.wage_share(0), r.wage_share(3))"
        out = subprocess.run([sys.executable, "-c", code, os.path.join(ROOT, "replication", "impact")], capture_output=True, text=True, timeout=120, cwd=ROOT)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        self.assertEqual(out.stdout.split(), ["1.0", "0.7", "1.0", "1.0"])
        self.assertEqual(src("replication", "impact", "replicate.py").count("income_tax(inc, ws * earn / jobs)"), 2)

    def test_the_method_note(self):
        note = src("docs", "methods", "forecast.md")
        self.assertIn("the share of wages and salaries in the earnings", note)
        self.assertIn("an upper reading of the income tax", note)

    @unittest.skipUnless(NODE and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's modules are not on this machine")
    def test_the_drawn_page_says_upper_reading(self):
        out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/c1010-impact-draw.mjs", "tech=utility_pv&state=va&mw=300"],
                             capture_output=True, text=True, encoding="utf-8", timeout=300, cwd=SITE)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        html = json.loads(out.stdout.strip().splitlines()[-1])["html"]
        self.assertIn('data-wages-share="1"', html)
        at = html.index('data-wages-share="1"')
        words = html[at:at + 400]
        self.assertIn("wages, salaries and benefits", words)
        self.assertIn("an upper reading", words)
        self.assertNotIn("percent of the earnings", html)   # the words of a typed share are not drawn


if __name__ == "__main__":
    unittest.main()
