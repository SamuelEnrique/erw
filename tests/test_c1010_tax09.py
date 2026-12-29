"""Chain 1010, item TAX-09 (lane "sit", session 49101): Texas oil and condensate from a restimulation well are exempt,
as its gas is.

Energy Research Warehouse (ERW). The rules file held the restimulation exemption for Texas gas alone (tx_restim), and
cited it to Sec. 202.062(c) of the Tax Code, which is in the oil chapter and speaks of the well's hydrocarbons and of
the taxes exempted "under Chapter 201 and this chapter". The option is copied to Texas oil and to Texas condensate,
limits and all: until the earlier of the last day of the 36th consecutive month after the well first produces
following the treatment, or the date the exempted taxes reach the lesser of the restimulation costs or USD 750,000.

The list's test: with the option the tax is 0.

    python -m unittest tests.test_c1010_tax09 -v
"""

import json
import unittest

from tests.c1010_sev import NEEDS_NODE, draw, rules, src

IDS = {"oil": "tx_oil_restim", "condensate": "tx_cond_restim"}


class TheRules(unittest.TestCase):
    def setUp(self):
        self.tx = rules()["states"]["TX"]["products"]
        self.gas = next(o for o in self.tx["gas"]["options"] if o["id"] == "tx_restim")

    def test_the_option_is_copied_limits_and_all(self):
        for product, oid in IDS.items():
            o = next((x for x in self.tx[product]["options"] if x["id"] == oid), None)
            self.assertIsNotNone(o, product)
            self.assertEqual((o["group"], o["kind"], o["rate"]), ("rate", "rate", 0))
            self.assertEqual(o["how_long"], self.gas["how_long"])
            self.assertIn("36th consecutive month", o["how_long"])
            self.assertIn("$750,000", o["how_long"])
            self.assertEqual(o["code"]["section"], "Sec. 202.062(c)")
            self.assertEqual(o["code"]["quote"], self.gas["code"]["quote"])
            self.assertEqual(o["cite"], "tx_code_202")
            self.assertIn(o["quote"], o["code"]["quote"])          # the passage quoted is the section's own words

    def test_one_id_a_rule_in_the_state(self):
        ids = [o["id"] for p in self.tx.values() for o in p["options"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_the_replication_has_a_case_for_each(self):
        cases = {c["id"] for c in json.loads(src("replication", "severance", "cases.json"))["cases"]}
        self.assertIn("TX-oil-tx_oil_restim", cases)
        self.assertIn("TX-condensate-tx_cond_restim", cases)

    def test_the_method_says_it(self):
        note = src("docs", "methods", "severance.md")
        self.assertIn("tx_oil_restim", note)
        self.assertIn("tx_cond_restim", note)
        self.assertNotIn(chr(0x2014), note)


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = draw({
            "compute": {p: dict(state="TX", product=p, volume=1000, price=89.38, option=dict(id=i)) for p, i in IDS.items()},
            "calc": {p: dict(state="TX", product=p, volume=1000, price=89.38, option=i) for p, i in IDS.items()},
        })

    def test_no_error(self):
        self.assertEqual(self.o["errors"], {})

    def test_with_the_option_the_tax_is_nothing(self):
        for p in IDS:
            r = self.o["compute"][p]
            self.assertAlmostEqual(r["baseTotal"], 4111.48, places=6)      # 4.6 percent of 89,380
            self.assertEqual(r["withTotal"], 0)
            self.assertAlmostEqual(r["savings"], 4111.48, places=6)

    def test_the_calculator_lists_it_with_its_limits_and_its_section(self):
        for p in IDS:
            w = self.o["calc"][p]["shut"]
            self.assertIn("restimulation", w)
            self.assertIn("36th consecutive month", w)
            self.assertIn("$750,000", w)
            self.assertIn("Sec. 202.062(c)", w)
            self.assertIn("Tax with the exemptions chosen $0.00", w)


if __name__ == "__main__":
    unittest.main()
