"""Chain 1010, item TAX-15 (lane "sit", session 49101): Louisiana's oilfield site restoration fee is held for July 2026
to June 2027, and is "not held" before.

Energy Research Warehouse (ERW). The rules file held regulatory fees for Texas alone, and the lease tool's tip said
"No fee of Louisiana or New Mexico is held". The Department of Revenue's Revenue Information Bulletin No. 26-016
(4 August 2026, read on 29 December 2026) sets the fee for 1 July 2026 to 30 June 2027: USD 0.04 per barrel of crude
oil and condensate, USD 0.004 per Mcf of natural gas and casing head gas. The fee is reset each July 1 on the prices
of the year before, so a month outside that year has no fee here: its tax is shown and its fee says "not held".

The list's test: the sample lease's fees are 405.24.

    python -m unittest tests.test_c1010_tax15 -v
"""

import unittest

from tests.c1010_sev import NEEDS_NODE, draw, lease_file, rules, src

RIB = "https://dam.ldr.la.gov/lawspolicies/Oilfield%20Restoration%20Fee%20RIB.vF%208.4.26_1.pdf"


class TheRules(unittest.TestCase):
    def setUp(self):
        self.d = rules()
        self.la = self.d["states"]["LA"]["products"]

    def test_the_fee_of_each_product(self):
        for p, rate in (("oil", 0.04), ("condensate", 0.04), ("gas", 0.004)):
            fees = self.la[p]["fees"]
            self.assertEqual(len(fees), 1, p)
            f = fees[0]
            self.assertEqual(f["per_unit"], rate, p)
            self.assertEqual(f["periods"], [{"from": "2026-07", "to": "2027-06", "rate": rate}], p)
            self.assertEqual(f["effective"], "2026-07-01 to 2027-06-30", p)
            self.assertEqual(self.d["sources"][f["cite"]]["url"], RIB)
        self.assertEqual(len({self.la[p]["fees"][0]["id"] for p in self.la}), 3)

    def test_new_mexico_holds_none(self):
        for p in self.d["states"]["NM"]["products"].values():
            self.assertEqual(p["fees"], [])

    def test_the_method_no_longer_lists_it_as_left_out(self):
        note = src("docs", "methods", "severance.md")
        self.assertNotIn("- the oilfield site restoration fee (R.S. 30:87, amended by Act 662 of 2026), which is a fee, not severance tax;", note)
        self.assertIn("Oilfield Site Restoration Fee", note)
        self.assertIn("$405.24", note)
        self.assertNotIn(chr(0x2014), note)

    def test_the_tip_is_mended(self):
        t = src("site", "app", "severance", "lease", "LeaseTool.tsx")
        self.assertNotIn("No fee of Louisiana or New Mexico is held.", t)
        self.assertNotIn("The rules file holds regulatory fees for Texas only", t)
        self.assertIn("No fee of New Mexico is held.", t)


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        la = dict(state="LA", well_id="LA-X", oil_bbl=1000, oil_price=70, gas_mcf=10000, gas_price=3, well_type="oil")
        months = ("2026-06", "2026-07", "2026-08")
        cls.o = draw({
            # a price for each month only so that every line of the sample lease is computed: a fee is by volume, not by price
            "book": {"oil": {m: 70 for m in months}, "gas": {m: 3 for m in months}},
            "compute": {
                "oil": dict(state="LA", product="oil", volume=1000, price=70),
                "oil_aug": dict(state="LA", product="oil", volume=1000, price=70, month="2026-08"),
                "oil_june": dict(state="LA", product="oil", volume=1000, price=70, month="2026-06"),
                "gas_aug": dict(state="LA", product="gas", volume=10000, price=3, month="2026-08"),
                "cond_aug": dict(state="LA", product="condensate", volume=100, price=70, month="2026-08"),
            },
            "calc": {"gas": dict(state="LA", product="gas", volume=10000, price=3)},
            "analyze": {"sample": "SAMPLE", "before": lease_file([dict(la, month="2026-06")]),
                        "both": lease_file([dict(la, month="2026-06"), dict(la, month="2026-07")])},
            "lease": {"before": lease_file([dict(la, month="2026-06")]), "both": lease_file([dict(la, month="2026-06"), dict(la, month="2026-07")]),
                      "nm": lease_file([dict(state="NM", well_id="NM-X", month="2026-08", oil_bbl=100, oil_price=70)])},
        })

    def test_no_error(self):
        self.assertEqual(self.o["errors"], {})

    def test_the_sample_leases_fees(self):
        a = self.o["analyze"]["sample"]
        self.assertEqual(round(a["lease"]["fees"], 2), 405.24)
        la = sum(l["fees"] for l in a["lines"] if l["state"] == "LA")
        self.assertAlmostEqual(la, 331.44, places=6)       # 6,520 bbl of oil and 78 of condensate at 0.04; 16,880 Mcf at 0.004
        self.assertEqual(a["feeGaps"], [])

    def test_the_fee_of_a_month(self):
        c = self.o["compute"]
        self.assertAlmostEqual(c["oil"]["fees"][0]["amount"], 40.0, places=9)             # the calculator: the fee in force
        self.assertAlmostEqual(c["oil_aug"]["fees"][0]["amount"], 40.0, places=9)
        self.assertAlmostEqual(c["gas_aug"]["fees"][0]["amount"], 40.0, places=9)
        self.assertAlmostEqual(c["cond_aug"]["fees"][0]["amount"], 4.0, places=9)
        june = c["oil_june"]["fees"][0]
        self.assertEqual(june["amount"], 0)
        self.assertIn("no rate for 2026-06 is held", june["notHeld"])
        self.assertAlmostEqual(c["oil_june"]["baseTotal"], 8750.0, places=6)              # the tax stands: 12.5 percent of 70,000

    def test_a_month_before_july_2026_says_not_held(self):
        b = self.o["analyze"]["before"]
        self.assertEqual(b["lease"]["fees"], 0)
        self.assertTrue(b["feeGaps"] and all("2026-06" in g for g in b["feeGaps"]))
        self.assertEqual(b["feeLines"], 0)
        w = self.o["lease"]["before"]
        self.assertIn('data-fees-held="0"', w["html"])
        self.assertIn("Regulatory fees (not in the tax) not held", w["shut"])
        both = self.o["lease"]["both"]
        self.assertIn('data-fees-held="1"', both["html"])
        self.assertIn("$80.00", both["words"])                                             # July alone: 1,000 bbl x 0.04 + 10,000 Mcf x 0.004
        self.assertIn("no rate for 2026-06 is held", both["words"])

    def test_a_new_mexico_file_still_says_not_held(self):
        w = self.o["lease"]["nm"]
        self.assertIn('data-fees-held="0"', w["html"])
        self.assertIn("No fee of New Mexico is held.", w["words"])

    def test_the_calculator_lists_the_fee(self):
        w = self.o["calc"]["gas"]["words"]
        self.assertIn("Oilfield Site Restoration Fee", w)
        self.assertIn("$40.00", w)


if __name__ == "__main__":
    unittest.main()
