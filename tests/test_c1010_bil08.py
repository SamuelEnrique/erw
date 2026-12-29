"""Chain 1010, item BIL-08 (session 49101): Oncor's delivery lines are the tariff's as it stands.

Energy Research Warehouse (ERW). /learn/bill's Oncor bill carried the transmission factor of August 2026 (0.019046), a
distribution factor of zero, the Mobile Generation Rider every month and the Interim Surcharge. In Oncor's Tariff for
Retail Delivery Service as read on 29 December 2026:

- Rider TCRF, residential, from October 4, 2026: 0.021669 USD a kWh;
- Rider DCRF, residential, from October 4, 2026: 0.005755;
- Rider MG "shall be effective each December calendar month": charged once a year, not in a month's lines;
- Rider IS "shall remain in effect through December 2026": not on a bill for use from 1 January 2027.

Delivery at 600 kWh is USD 43.08 (the list's test). The default energy charge follows its own stated derivation (EIA's
July 2026 Texas average less the delivery charges at 600 kWh), so the default bill still equals that average. The two
riders left out of the lines are named under the table, each with its reason.

    python -m unittest tests.test_c1010_bil08 -v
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


RULES = json.loads(src("site", "data", "bill_rules.json"))
T = RULES["bills"]["TX"]
PER = {c["id"]: c for c in T["per_kwh"]}


def replicate(*args):
    r = subprocess.run([sys.executable, os.path.join(ROOT, "replication", "bill", "replicate.py"), *args], cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", timeout=300)
    return r.returncode, r.stdout + r.stderr


class TheRules(unittest.TestCase):
    def test_the_two_factors_of_4_october_2026(self):
        self.assertEqual(PER["onc_tcrf"]["rate"], 0.021669)
        self.assertTrue(PER["onc_tcrf"]["effective"].startswith("2026-10-04"))
        self.assertIn("Oct. 4, 2026 0.021669", PER["onc_tcrf"]["quote"])
        self.assertEqual(PER["onc_dcrf"]["rate"], 0.005755)
        self.assertTrue(PER["onc_dcrf"]["effective"].startswith("2026-10-04"))
        self.assertIn("Oct. 4, 2026 0.005755", PER["onc_dcrf"]["quote"])

    def test_the_two_riders_are_out_of_the_monthly_lines_with_a_note(self):
        self.assertNotIn("onc_mg", PER)
        self.assertNotIn("onc_is", PER)
        out = {c["id"]: c for c in T.get("not_monthly", [])}
        self.assertEqual(sorted(out), ["onc_is", "onc_mg"])
        self.assertEqual(out["onc_mg"]["rate"], 0.001027)                        # what the lines had is kept, as a note
        self.assertIn("effective each December calendar month", out["onc_mg"]["rule"])
        self.assertEqual(out["onc_is"]["rate"], 0.003633)
        self.assertIn("in effect through December 2026", out["onc_is"]["rule"])
        for c in out.values():
            self.assertTrue(c["note"] and RULES["sources"][c["cite"]]["url"].startswith("https://"))

    def test_delivery_at_600_kwh_is_43_08(self):
        delivery = sum(f["rate"] for f in T["fixed"]) + 600 * sum(c["rate"] for c in T["per_kwh"])
        self.assertEqual(f"{delivery:.2f}", "43.08")

    def test_the_default_energy_charge_follows_its_derivation(self):
        eia = T["energy_default"]["eia_row"]["value"] / 1000
        derived = eia - sum(c["rate"] for c in T["per_kwh"]) - sum(f["rate"] for f in T["fixed"]) / 600
        self.assertEqual(T["energy_default"]["rate"], round(derived, 4))
        self.assertIn(f"{derived:.6f}", T["energy_default"]["arithmetic"])
        bill = 600 * T["energy_default"]["rate"] + sum(f["rate"] for f in T["fixed"]) + 600 * sum(c["rate"] for c in T["per_kwh"])
        self.assertEqual(f"{bill:.2f}", f"{600 * eia:.2f}")                      # "so the default bill at 600 kWh matches that average"
        code, out = replicate("--texas-default")
        self.assertEqual(code, 0)
        self.assertIn(f"= {derived:.6f}; the file holds {T['energy_default']['rate']}", out)


class TheFigures(unittest.TestCase):
    def test_the_replication_holds(self):
        code, out = replicate()
        self.assertEqual(code, 0, out[-1500:])

    def test_bil07s_figures_move_with_it(self):
        figs = json.loads(src("replication", "bill", "page_figures.json"))
        f = {x["key"]: x for x in next(c for c in figs["cases"] if c["id"] == "tx_default")["figures"]}
        self.assertEqual(f["bar|other_usd"]["shown"], "$43.08")
        self.assertAlmostEqual(f["bar|power_above_usd"]["value"], f["line|Energy charge (your retail electric provider)"]["value"] - f["bar|wholesale_usd"]["value"], delta=0.011)
        self.assertNotIn("line|Interim Surcharge (IS)", f)
        self.assertNotIn("line|Mobile Generation Rider (MG)", f)


@unittest.skipUnless(NODE, "node is not installed")
@unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
class ThePage(unittest.TestCase):
    def test_the_note_is_drawn_under_the_lines(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-bill-render.mjs"], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, r.stdout[-2500:] + r.stderr[-800:])
        for words in ("Oncor: the two riders are not lines, and the note under the table names both with their reasons", "CenterPoint: no such note"):
            self.assertIn(words, r.stdout, words)

    def test_the_hand_sums(self):
        r = subprocess.run([NODE, "--no-warnings", "--import", "./scripts/alias-register.mjs", "scripts/test-bill.mjs"], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-800:])


class TheWords(unittest.TestCase):
    def test_the_page_and_the_note_say_it(self):
        self.assertIn("2026-12-29 (Oncor", src("site", "app", "learn", "bill", "page.tsx"))
        note = src("docs", "methods", "bill.md")
        for words in ("0.021669", "0.005755", "effective each December calendar month", "in effect through December 2026", "43.08"):
            self.assertIn(words, note, words)

    def test_no_em_dash(self):
        self.assertNotIn(chr(0x2014), src("site", "data", "bill_rules.json"))


if __name__ == "__main__":
    unittest.main()
