"""Chain 1010, item TAX-13 (session 49101): the problem sets tax a Texas gas well on a price per Mcf.

Energy Research Warehouse (ERW). Set D's question 5 valued 2,400 Mcf of gas at Henry Hub's monthly mean, a price per
MMBtu, "applied per Mcf". Gas is taxed by the Mcf and one Mcf holds 1.034 MMBtu (EIA's heat content, the one constant
/severance uses, site/lib/leaseprices.ts perMcf). The question now turns the month's mean, rounded to the cent as
/severance rounds it, into USD per Mcf before the 7.5 percent. At a mean of 2.79 the tax is USD 519.27 (it was 502.20).

    python -m unittest tests.test_c1010_tax13 -v
"""

import json
import os
import re
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
BTU = json.load(open(os.path.join(SITE, "data", "forecast", "gas.json"), encoding="utf-8"))["btu_per_cf"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def per_mcf(per_mmbtu):
    """site/lib/leaseprices.ts perMcf: Math.round(p * btu * 100) / 1e5."""
    return int(per_mmbtu * BTU * 100 + 0.5) / 1e5


class TheArithmetic(unittest.TestCase):
    def test_519_27_at_a_mean_of_2_79(self):
        self.assertEqual(BTU, 1034)
        self.assertEqual(per_mcf(2.79), 2.88486)
        self.assertEqual(f"{2400 * per_mcf(2.79) * 0.075:.2f}", "519.27")
        self.assertEqual(f"{2400 * 2.79 * 0.075:.2f}", "502.20")           # what the question gave before

    def test_the_question_uses_severances_own_conversion(self):
        lib = src("site", "lib", "problems.ts")
        self.assertRegex(lib, r'import \{[^}]*\bperMcf\b[^}]*\} from "@/lib/leaseprices"')
        self.assertIn("perMcf(Math.round(hh.v * 100) / 100)", lib)
        q5 = re.search(r'const q5: Question = \{\s*id: "d5".*?\n  \};', lib, re.S).group(0)
        self.assertNotIn("applied per Mcf", q5)                              # the question's own words (a comment above keeps the history)
        self.assertIn("perMcfWords(", q5)                                    # the step says how the price becomes a price per Mcf


class TheKeptRecord(unittest.TestCase):
    def setUp(self):
        self.d5 = next(q for q in json.loads(src("replication", "problem_sets", "page_figures.json"))["sets"]["storage-and-taxes"]["questions"] if q["id"] == "d5")

    def test_the_kept_question_is_taxed_per_mcf(self):
        text = json.dumps(self.d5)
        mean = float(re.search(r"daily Henry Hub spot prices: ([\d.]+) USD/MMBtu", text).group(1))
        figs = {}

        def walk(x):
            if isinstance(x, dict):
                if "k" in x and "v" in x:
                    figs[x["k"]] = x["v"]
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(self.d5)
        base = next(v for k, v in figs.items() if k.startswith("sev|TX|gas|2400|") and k.endswith("|base"))
        self.assertAlmostEqual(base, 2400 * per_mcf(mean) * 0.075, delta=0.005)
        self.assertGreater(base, 2400 * mean * 0.075 + 1)                    # not the per-MMBtu price any more
        self.assertIn(f"${per_mcf(mean)} per Mcf", text)
        self.assertIn("times 1.034 MMBtu per Mcf", text)

    def test_the_replication_holds(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "replication", "problem_sets", "replicate.py")], cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-1500:])


class ThePinsAndTheWords(unittest.TestCase):
    def test_the_value_check_and_the_replication_convert(self):
        self.assertIn("chain 1010 (TAX-13)", src("site", "scripts", "check-values.mjs"))
        rep = src("replication", "problem_sets", "replicate.py")
        self.assertIn("def per_mcf(", rep)
        self.assertIn("GAS_PER_MCF_FROM", rep)                               # the dated editions built before keep their rule

    def test_the_dated_editions_of_before_are_left_alone(self):
        r = subprocess.run(["git", "diff", "--stat", "HEAD~1", "HEAD", "--", "site/data/problem_editions/2026-10-15.json", "site/data/problem_editions/2026-11-20.json",
                            "site/data/problem_editions/2026-11-21.json"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.stdout.strip(), "")

    def test_the_decisions_row_and_the_note(self):
        row = src("site", "app", "learn", "problems", "Decisions.tsx")
        self.assertNotIn("a gas price per MMBtu is applied per Mcf", row)
        self.assertIn("times 1.034 MMBtu per Mcf", row)
        self.assertIn("1.034 MMBtu per Mcf", src("docs", "methods", "problem_sets.md"))


if __name__ == "__main__":
    unittest.main()
