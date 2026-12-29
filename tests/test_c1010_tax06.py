"""Chain 1010, item TAX-06, an OWNER item (lane "sit", session 49101): Louisiana condensate takes the transport
deduction oil takes.

Energy Research Warehouse (ERW). For Samuel's ruling: this reverses what he landed on 29 November 2026 (chain 795,
the severance audit's finding 2), which taxed condensate on its gross value with no deduction because paragraph (A)(4)
of La. R.S. 47:633 says "gross value". The paragraph's second sentence, read again on 29 December 2026, says how that
gross value is found: "For the levy of this tax, gross value shall be determined in accordance with the provisions of
Subparagraph (3)(a) of this Subsection." Subparagraph (3)(a) is oil's: the higher of the first purchaser's gross
receipts less charges for trucking, barging, and pipeline fees, or the posted field price. So condensate's value takes
the same deduction.

The list's case: with USD 2 of trucking, 1,000 barrels at USD 89.38 owe 10,922.50 at the old rate (11,172.50 with none).

    python -m unittest tests.test_c1010_tax06 -v
"""

import unittest

from tests.c1010_sev import NEEDS_NODE, draw, lease_file, rules, src

SECOND = "For the levy of this tax, gross value shall be determined in accordance with the provisions of Subparagraph (3)(a) of this Subsection."


class TheRules(unittest.TestCase):
    def setUp(self):
        self.la = rules()["states"]["LA"]

    def test_the_deduction_is_oils_and_condensates(self):
        self.assertEqual(self.la["value_deduction"]["products"], ["oil", "condensate"])
        self.assertEqual(self.la["value_deduction"]["quote2"], SECOND)

    def test_the_basis_note_says_why(self):
        self.assertIn("second sentence", self.la["basis_note"])
        self.assertNotIn("with no deduction", self.la["basis_note"])
        self.assertNotIn("applies to oil only", self.la["basis_note"])

    def test_the_words(self):
        d = src("site", "app", "severance", "Decisions.tsx")
        self.assertIn("fees on oil and condensate", d)
        self.assertNotIn("condensate is taxed on its gross value, with no deduction", d)
        lease = src("site", "lib", "lease.ts")
        self.assertIn("Louisiana oil and condensate: trucking, barging and pipeline fees, USD per bbl", lease)
        note = src("docs", "methods", "severance.md")
        self.assertIn("Subparagraph (3)(a)", note)
        self.assertIn("29 November 2026", note)        # what was landed then is kept as history
        for p in (("site", "app", "severance", "Decisions.tsx"), ("site", "lib", "lease.ts"), ("docs", "methods", "severance.md"),
                  ("site", "data", "severance_rules.json")):
            self.assertNotIn(chr(0x2014), src(*p), p[-1])


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        c = dict(state="LA", product="condensate", volume=1000, price=89.38, variant="la_oil_pre2025")
        row = dict(state="LA", month="2026-08", condensate_bbl=1000, condensate_price=89.38, completion_date="2012-06-01")
        cls.o = draw({
            "compute": {"none": dict(c, transport=0), "two": dict(c, transport=2), "new": dict(c, transport=2, variant="la_oil_post2025"),
                        "oil": dict(c, product="oil", transport=2)},
            "calc": {"cond": dict(c, transport=2), "tx": dict(c, state="TX")},
            "analyze": {"wells": lease_file([dict(row, well_id="TWO", transport_per_bbl=2), dict(row, well_id="NONE")])},
            "decisions": True,
        })

    def test_no_error(self):
        self.assertEqual(self.o["errors"], {})

    def test_the_lists_case(self):
        c = self.o["compute"]
        self.assertAlmostEqual(c["none"]["baseTotal"], 11172.50, places=6)
        self.assertAlmostEqual(c["two"]["baseTotal"], 10922.50, places=6)     # 12.5 percent of (89.38 - 2) x 1,000
        self.assertAlmostEqual(c["two"]["taxable"], 87380.0, places=6)
        self.assertAlmostEqual(c["new"]["baseTotal"], 5679.70, places=6)      # 6.5 percent of the same value
        self.assertAlmostEqual(c["oil"]["baseTotal"], 10922.50, places=6)     # as oil

    def test_the_calculator_draws_the_fee_box_for_condensate(self):
        cond, tx = self.o["calc"]["cond"], self.o["calc"]["tx"]
        self.assertIn("Trucking, barging and pipeline fees, USD per bbl", cond["shut"])
        self.assertIn("$10,922.50", cond["shut"])
        self.assertIn("$87,380.00", cond["shut"])
        self.assertNotIn("Trucking, barging and pipeline fees", tx["shut"])

    def test_the_lease_tool_deducts_it(self):
        by = {l["well"]: l for l in self.o["analyze"]["wells"]["lines"]}
        self.assertAlmostEqual(by["TWO"]["base"], 10922.50, places=6)
        self.assertAlmostEqual(by["NONE"]["base"], 11172.50, places=6)

    def test_the_choice_is_drawn(self):
        d = next(x for x in self.o["decisions"]["list"] if x["key"] == "deductions")
        self.assertIn("Louisiana's trucking, barging and pipeline fees on oil and condensate", d["text"])
        self.assertIn("47:633(A)(4)", d["source"])


if __name__ == "__main__":
    unittest.main()
