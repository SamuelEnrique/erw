"""Chain 1010, group E's last commit (lane "sit", session 49101): the severance replication's kept figures are those of
the rules file as group E left it.

Energy Research Warehouse (ERW). Items TAX-01, 06, 09, 10, 11, 12, 14, 15 and 22 changed the rules file and the
arithmetic; each ran the replication (every figure inside its tolerance) and left its two kept files as they were, so
that they are written once. This test reads only the kept files: their rules version is the rules file's, the cases
group E added are there, every figure is inside its tolerance, and the do-file states the lines it should print.

    python -m unittest tests.test_c1010_taxfig -v
"""

import csv
import json
import os
import unittest

from tests.c1010_sev import rules, src

HERE = os.path.dirname(os.path.abspath(__file__))
REP = os.path.join(os.path.dirname(HERE), "replication", "severance")


class TheKeptFigures(unittest.TestCase):
    def setUp(self):
        self.j = json.loads(src("replication", "severance", "page_figures.json"))
        self.f = {r["key"]: r for r in self.j["figures"]}

    def test_the_version_is_the_rules_files(self):
        v = rules()["version"]
        self.assertEqual(self.j["rules_version"], v)
        self.assertEqual(json.loads(src("replication", "severance", "cases.json"))["rules_version"], v)

    def test_every_figure_is_inside(self):
        self.assertEqual((self.j["differ"], self.j["named"]), (0, 0))
        self.assertEqual(self.j["inside"], len(self.j["figures"]))
        self.assertTrue(all(r["state"] == "inside" for r in self.j["figures"]))
        self.assertTrue(all(w["replication"] == w["page"] for w in self.j["words"].values()))
        with open(os.path.join(REP, "page_figures.csv"), encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual([r["key"] for r in rows], [r["key"] for r in self.j["figures"]])

    def test_the_cases_group_e_added(self):
        # TAX-09: the restimulation exemption on Texas oil and condensate; TAX-01: Louisiana condensate from a well
        # completed on or after 1 July 2025; TAX-15: Louisiana's fee, 1,000 bbl at 0.04 and 10,000 Mcf at 0.004
        self.assertEqual(self.f["calc|TX-oil-tx_oil_restim|with"]["page"], 0)
        self.assertEqual(self.f["calc|TX-condensate-tx_cond_restim|with"]["page"], 0)
        post, base = self.f["calc|LA-condensate-post2025|base"]["page"], self.f["calc|LA-condensate-base|base"]["page"]
        self.assertAlmostEqual(post / base, 0.065 / 0.125, places=9)
        for k in ("calc|LA-oil-base|fee|la_oil_osr", "calc|LA-gas-base|fee|la_gas_osr", "calc|LA-condensate-base|fee|la_cond_osr"):
            self.assertAlmostEqual(self.f[k]["page"], 40.0, places=9, msg=k)

    def test_the_sample_leases_fees(self):
        self.assertEqual(round(self.f["lease|sample|fees"]["page"], 2), 405.24)
        self.assertEqual(round(self.f["lease|sample|fees"]["replication"], 2), 405.24)

    def test_the_do_file_states_the_days_lines(self):
        do = src("replication", "severance", "replicate.do")
        month = self.j["words"]["price|oil|month"]["page"]
        self.assertIn('local month "%s"' % month, do)
        for key in ("price|oil|value", "price|gas|value", "calc|default|base", "calc|TX-gas-base|base", "calc|LA-oil-base|base", "calc|NM-oil-base|base"):
            self.assertIn("%.2f" % self.f[key]["replication"], do, key)
        self.assertNotIn(chr(0x2014), do)


if __name__ == "__main__":
    unittest.main()
