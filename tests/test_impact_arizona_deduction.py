"""Arizona's standard deduction on /impact (decided by chain 795 on 29 November 2026; data request 71).

Energy Research Warehouse (ERW). The state income tax takes the statute's USD 15,750 for a single filer (A.R.S. 43-1041,
read on 28 November 2026, docs/reviews/answers-c760-2026-11-28/ars_43_1041.htm), before its yearly adjustment for inflation,
in place of the Tax Foundation table's 8,350, below the statute's own base. Pinned with the page's own code: Project Blue's
income tax over the life, as picked (its document's wage and split), USD 14.79 to 13.01 million; at Census County Business
Patterns' wage 17.91 to 16.14 (9.9 percent less).

    python -m unittest tests.test_impact_arizona_deduction -v
"""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
JS = """
const FD = await import("./lib/forecastdata.ts");
const D = await import("./lib/dcimpact.ts");
const F = await import("./lib/forecast.ts");
const P = FD.params(), P2 = FD.dcParams();
const p = FD.dcProjectList().find((q) => q.id === "az_beale_pima_2025");
const set = { invest: p.invest, perm: p.perm, cons: p.cons };
const r = (ded, s) => { const Q = JSON.parse(JSON.stringify(P2)); Q.income.states.az.standard_deduction_single = ded; return D.dcRun(D.dcDefaults(Q, "az", s), Q).sums.income; };
const own = { ...set, opwage: p.opwage, ...p.split };
console.log(JSON.stringify({ tip: P.income.states.az.tip, held: P.income.states.az.standard_deduction_single, job: F.incomeTax(P.income.states.az, 60000),
  cbp: [r(8350, set), r(15750, set)], picked: [r(8350, own), r(15750, own)], page: D.dcRun(D.dcDefaults(P2, "az", own), P2).sums.income,
  tips: Object.entries(P.income.states).filter(([, v]) => v.tip).map(([s]) => s) }));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFigure(unittest.TestCase):
    def test_the_file_is_the_statutes_and_its_builders(self):
        az = json.loads(src("site", "data", "forecast", "income_tax.json"))["states"]["az"]
        off = json.loads(src("warehouse", "forecast", "income_official.json"))["az"]
        self.assertEqual(az["standard_deduction_single"], 15750)
        self.assertEqual(az["official"], off["official"])
        self.assertEqual(az["standard_deduction_text"], "$8,350")   # the table's words stay beside it
        self.assertIn(az["official"]["quote"], re.sub(r"\s+", " ", src("docs", "reviews", "answers-c760-2026-11-28", "ars_43_1041.htm")))

    def test_the_hover_says_before_the_adjustment(self):
        tip = json.loads(src("site", "data", "forecast", "income_tax.json"))["states"]["az"]["tip"]
        self.assertIn("before its yearly adjustment for inflation", tip)
        self.assertIn("incomeWords(views.map((p) => sc[p].x.state), P)", src("site", "app", "impact", "Forecast.tsx"))


@unittest.skipUnless(shutil.which("node"), "node is not on this machine")
class TheTax(unittest.TestCase):
    def test_project_blue_and_one_job(self):
        p = subprocess.run([shutil.which("node"), "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS],
                           cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(p.returncode, 0, p.stderr[-2000:])
        r = json.loads(p.stdout.strip().splitlines()[-1])
        self.assertEqual(r["held"], 15750)
        self.assertAlmostEqual(r["job"], (60000 - 15750) * 0.025, places=6)
        self.assertEqual(r["tips"], ["az"])
        self.assertIn("43-1041", r["tip"])
        self.assertEqual([round(v / 1e6, 2) for v in r["cbp"]], [17.91, 16.14])
        self.assertEqual([round(v / 1e6, 2) for v in r["picked"]], [14.79, 13.01])
        self.assertAlmostEqual(r["page"], r["picked"][1], places=4)


if __name__ == "__main__":
    unittest.main()
