"""Chain 1010, item BIL-07 (session 49101): the bill's "Everything else" is split in two.

Energy Research Warehouse (ERW). Under the bar of /learn/bill's calculator, "Everything else" was one sum, described as
wires, poles, fixed charges and programs. On a Texas bill most of it is none of those: it is the retailer's energy
charge above the wholesale price. The sentence now gives the two parts: the charge for power above the wholesale price
(in the words of the problem set: its contracts and hedges, the grid's reserves, the energy lost on the wires, its
margin) and the rest. Oncor's default bill draws 30.72 and 40.85.

A bill whose tariff gives one total rate for delivery and power (SDG&E's) has no such line: the sentence says so.

    python -m unittest tests.test_c1010_bil07 -v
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


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def case(cid):
    figs = json.loads(src("replication", "bill", "page_figures.json"))
    return {f["key"]: f for f in next(c for c in figs["cases"] if c["id"] == cid)["figures"]}


class TheFigures(unittest.TestCase):
    def test_oncor_draws_30_72_and_40_85(self):
        f = case("tx_default")
        self.assertIn("bar|power_above_usd", f)
        # BIL-08 moved both, as the list says ("BIL-07's test moves with it"): they were $30.72 and $40.85 at BIL-07's own commit, on
        # the energy charge of 0.0907 and the delivery lines read in September 2026
        self.assertEqual(f["bar|power_above_usd"]["shown"], "$28.50")
        self.assertEqual(f["bar|other_usd"]["shown"], "$43.08")

    def test_the_parts_are_the_bills_own_lines(self):
        for cid in ("tx_default", "txc_default", "sce_default", "ca_default"):
            f = case(cid)
            power = sum(v["value"] for k, v in f.items() if k in ("line|Energy charge (your retail electric provider)", "line|Generation",
                                                                    "line|Bundled Power Charge Indifference Adjustment"))
            self.assertAlmostEqual(f["bar|power_above_usd"]["value"], power - f["bar|wholesale_usd"]["value"], delta=0.02, msg=cid)
            self.assertAlmostEqual(f["bar|other_usd"]["value"], f["total"]["value"] - power, delta=0.02, msg=cid)
            self.assertAlmostEqual(f["bar|power_above_usd"]["value"] + f["bar|other_usd"]["value"], f["bar|rest_usd"]["value"], delta=0.02, msg=cid)

    def test_a_bill_with_one_total_rate_has_no_split(self):
        f = case("sdge_default")
        self.assertNotIn("bar|power_above_usd", f)
        self.assertIn("bar|rest_usd", f)                                          # "Everything else" is still drawn

    def test_the_replication_recomputes_them(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "replication", "bill", "replicate.py")], cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-500:])
        self.assertIn("bar|power_above_usd", src("replication", "bill", "replicate.py"))


@unittest.skipUnless(NODE, "node is not installed")
@unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
class ThePage(unittest.TestCase):
    def test_the_sentence_is_drawn_outside_a_fold(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-bill-render.mjs"], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, r.stdout[-2500:] + r.stderr[-800:])
        for words in ("Oncor: the charge for power above the wholesale price and the rest, outside a fold", "Oncor: the two parts sum to everything else",
                      "SDG&E: one total rate, so no split, and the page says so"):
            self.assertIn(words, r.stdout, words)

    def test_the_page_prints_the_committed_figures(self):
        r = subprocess.run([NODE, "--no-warnings", "--import", "./scripts/battery-awards-page-register.mjs", "scripts/bill-figures.mjs", "--check"], cwd=SITE,
                           capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-800:])
        self.assertIn("as committed", r.stdout)


class TheWords(unittest.TestCase):
    def test_the_words_are_the_problem_sets(self):
        calc = src("site", "app", "learn", "bill", "BillCalc.tsx")
        prob = src("site", "lib", "problems.ts")
        for words in ("its contracts and hedges, the grid", "the energy lost on the wires, its margin"):
            self.assertIn(words, prob.replace("&apos;", "'"), words)
            self.assertIn(words, calc.replace("&apos;", "'"), words)
        self.assertIn("the charge for power above the wholesale price", calc)
        self.assertIn("the wires and poles that carry power to the home", calc)   # what the sentence had is kept
        self.assertIn("the charge for power above the wholesale price", src("docs", "methods", "bill.md"))


if __name__ == "__main__":
    unittest.main()
