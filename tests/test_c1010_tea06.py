"""Chain 1010, item TEA-06 (session 49101): "Where energy goes" question 1, where the electrical loss is.

Energy Research Warehouse (ERW). The question closed with "Electricity loses energy on its way from the power plant".
Most of the loss is not on the way: it is heat at the power plant, and the wires lose about 5 percent. In the newest
month of the page file (September 2026) the industrial sector's share of electrical system losses is 419.598 TBtu
beside 309.482 TBtu of electricity delivered to it: 1.36 units lost for each unit delivered, which the wires alone
could not lose.

Now the question closes with "Most of this loss is heat at the power plant. The wires lose about 5 percent.", and
prints the electricity delivered in the same month (electricity_retail_sales, with its page-file key) and the losses
over it. The 5 percent is EIA's, named in the steps; the ERW's own table of EIA's international statistics gives 4.8
percent for 2024 (212,029,386 MWh lost of 4,392,552,346 MWh generated and 33,254,488 MWh imported).

    python -m unittest tests.test_c1010_tea06 -v
"""

import csv
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAIN_TABLES = os.environ.get("ERW_TABLES") or os.path.join(ROOT, "warehouse", "output")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA06(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        w = src("site", "lib", "problemsets", "where-energy-goes.ts")
        cls.q1 = w[w.index("// ---------------------------------------------------------------- i1"):w.index("// ---------------------------------------------------------------- i2")]

    def test_the_closing_sentence(self):
        self.assertIn('why: "Most of this loss is heat at the power plant. The wires lose about 5 percent. ', self.q1)
        self.assertNotIn('why: "Electricity loses energy on its way from the power plant', self.q1)
        self.assertIn("its end use counts only what reached it.", self.q1)                     # what the sentence had is kept

    def test_the_electricity_delivered_is_printed_with_its_key(self):
        self.assertIn('const elec = mf("electricity_retail_sales", j), perUnit = calc("ratio", loss, elec, "times");', self.q1)
        self.assertIn('". The electricity delivered was ", elec, ": the losses were ", perUnit, " the electricity delivered."]', self.q1)
        self.assertIn("and with the electricity delivered to the sector in the same month.", self.q1)
        self.assertIn("mo.labels.electricity_retail_sales", self.q1)

    def test_the_five_percent_names_its_publisher(self):
        self.assertIn("EIA puts the losses in the wires at about 5 percent of the electricity transmitted and distributed (Frequently Asked Questions, "
                      '\\"How much electricity is lost in electricity transmission and distribution in the United States?\\")', self.q1)

    def test_the_files_figures(self):
        mo = json.loads(src("site", "data", "industry.json"))["monthly"]
        j = max(k for k, v in enumerate(mo["by_source"]["total"]) if isinstance(v, (int, float)))
        loss, elec = mo["by_source"]["electrical_system_losses"][j], mo["by_source"]["electricity_retail_sales"][j]
        self.assertEqual(mo["labels"]["electricity_retail_sales"], "electricity sold to industrial customers")
        # the claim itself, on the file: the loss is larger than the electricity delivered, so the wires' 5 percent is a small part of it
        self.assertGreater(loss, elec)
        self.assertLess(0.05 * elec / 0.95, 0.1 * loss)
        rows = list(csv.DictReader(ln for ln in src("replication", "problem_sets", "country_answers.csv").splitlines() if not ln.startswith("#")))
        got = {r["figure"]: r for r in rows if r["set"] == "where-energy-goes" and r["question"] == "i1"}
        self.assertEqual(float(got["electricity"]["value"]), elec)
        self.assertAlmostEqual(float(got["per_unit"]["value"]), loss / elec, places=9)
        self.assertEqual((got["per_unit"]["op"], got["per_unit"]["a"], got["per_unit"]["b"]), ("ratio", "losses", "electricity"))

    def test_the_replication_writes_the_kept_files(self):
        before = {n: src("replication", "problem_sets", n) for n in ("country_inputs.csv", "country_answers.csv")}
        r = subprocess.run([sys.executable, os.path.join(ROOT, "replication", "problem_sets", "replicate_country.py")],
                           capture_output=True, text=True, cwd=ROOT, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-800:] + r.stderr[-800:])
        for n, text in before.items():
            self.assertEqual(src("replication", "problem_sets", n), text, n)

    def test_about_five_percent_on_the_erws_own_table(self):
        path = os.path.join(MAIN_TABLES, "eia_world_electricity_annual.csv")
        if not os.path.isfile(path):
            self.skipTest("eia_world_electricity_annual is not on this machine (set ERW_TABLES to read it)")
        got = {}
        with open(path, encoding="utf-8", newline="") as f:
            for line in f:
                if line.startswith("eia_intl:USA:2,") and ",2024-01-01T00:00:00Z," in line:
                    row = next(csv.reader([line]))
                    got[row[1]] = float(row[3])
        share = 100 * got["distribution_losses"] / (got["generation"] + got["imports"])
        self.assertAlmostEqual(share, 4.79, places=2)


if __name__ == "__main__":
    unittest.main()
