"""Chain 1010, item TAX-01 (lane "sit", session 49101): Louisiana condensate from a well first completed on or after
1 July 2025 is taxed at 6.5 percent, the rate on the Department of Revenue's return.

Energy Research Warehouse (ERW). The rules file taxed every barrel of Louisiana condensate at 12.5 percent, the words of
La. R.S. 47:633(A)(4). The Department of Revenue's return for oil and condensate (Form R-9015i, 7/26, read on
29 December 2026) has one rate code for both: code 1, 12.5 percent of value, for wells completed before July 1, 2025,
and code 1N, 6.5 percent, for wells completed after it. Condensate now takes the oil product's two variants, the
calculator draws the completion list for any product that has variants, and the lease tool passes the well's
completion for condensate as it does for oil. The page says in words that the statute's paragraph still reads 12.5.

The list's own case: 1,000 barrels at USD 89.38 owe 5,809.70 from a new well and 11,172.50 from an old one.

    python -m unittest tests.test_c1010_tax01 -v
"""

import unittest

from tests.c1010_sev import NEEDS_NODE, draw, lease_file, rules, src

WORDS = ("Condensate from a well first completed on or after 1 July 2025 is taxed here at 6.5 percent, the rate on the "
         "Department of Revenue's return (code 1N). Paragraph (A)(4) of the statute still reads 12.5 percent.")
RETURN = "https://dam.ldr.la.gov/taxforms/9015i-7-26.pdf"


class TheRules(unittest.TestCase):
    def setUp(self):
        self.d = rules()
        self.c = self.d["states"]["LA"]["products"]["condensate"]

    def test_condensate_has_the_oil_products_two_variants(self):
        self.assertEqual([(v["id"], v["rate"]) for v in self.c.get("variants", [])],
                         [("la_oil_pre2025", 0.125), ("la_oil_post2025", 0.065)])
        self.assertEqual(self.c["base"][0]["rate"], "variant")

    def test_the_return_is_cited_with_its_link_and_the_statute_is_kept(self):
        b = self.c["base"][0]
        self.assertEqual(b["cite"], "la_rs_47_633")
        self.assertIn("twelve and one-half percent of gross value", b["quote"])
        s = self.d["sources"][b["cite2"]]
        self.assertEqual(s["url"], RETURN)
        self.assertIn("R-9015i", s["title"])
        self.assertIn("6.5% of value", b["quote2"])
        self.assertEqual(self.c["variant_note"], WORDS)

    def test_no_long_dash(self):
        for p in (("site", "data", "severance_rules.json"), ("site", "app", "severance", "Calculator.tsx"), ("site", "lib", "lease.ts"),
                  ("docs", "methods", "severance.md")):
            self.assertNotIn(chr(0x2014), src(*p), p[-1])


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        row = dict(state="LA", month="2026-08", condensate_bbl=1000, condensate_price=89.38)
        cls.o = draw({
            "compute": {
                "new": dict(state="LA", product="condensate", volume=1000, price=89.38, variant="la_oil_post2025"),
                "old": dict(state="LA", product="condensate", volume=1000, price=89.38, variant="la_oil_pre2025"),
                "none": dict(state="LA", product="condensate", volume=1000, price=89.38),
            },
            "calc": {
                "new": dict(state="LA", product="condensate", volume=1000, price=89.38, variant="la_oil_post2025"),
                "old": dict(state="LA", product="condensate", volume=1000, price=89.38),
                "tx": dict(state="TX", product="condensate", volume=1000, price=89.38),
            },
            "analyze": {"wells": lease_file([dict(row, well_id="NEW", completion_date="2025-07-01"), dict(row, well_id="OLD", completion_date="2025-06-30"),
                                             dict(row, well_id="BLANK")])},
        })

    def test_no_error(self):
        self.assertEqual(self.o["errors"], {})

    def test_the_lists_case(self):
        c = self.o["compute"]
        self.assertAlmostEqual(c["new"]["baseTotal"], 5809.70, places=6)
        self.assertAlmostEqual(c["old"]["baseTotal"], 11172.50, places=6)
        self.assertAlmostEqual(c["none"]["baseTotal"], 11172.50, places=6)   # no completion given: the statute's rate

    def test_the_calculator_draws_the_completion_list_for_condensate(self):
        new, old, tx = (self.o["calc"][k] for k in ("new", "old", "tx"))
        self.assertIn("Well completion", new["shut"])
        self.assertIn("Well completed on or after July 1, 2025 (6.5%)", new["shut"])
        self.assertIn("$5,809.70", new["shut"])
        self.assertIn("$11,172.50", old["shut"])
        self.assertNotIn("Well completion", tx["shut"])        # Texas condensate has no variants

    def test_the_sentence_is_drawn_outside_any_fold_or_hover(self):
        self.assertIn(WORDS, self.o["calc"]["new"]["shut"])
        self.assertIn(WORDS, self.o["calc"]["old"]["shut"])
        self.assertIn('href="' + RETURN + '"', self.o["calc"]["new"]["html"])

    def test_the_lease_tool_passes_the_completion_for_condensate(self):
        by = {l["well"]: l for l in self.o["analyze"]["wells"]["lines"]}
        self.assertAlmostEqual(by["NEW"]["base"], 5809.70, places=6)
        self.assertAlmostEqual(by["OLD"]["base"], 11172.50, places=6)
        self.assertAlmostEqual(by["BLANK"]["base"], 11172.50, places=6)
        self.assertTrue(any("completed 2025-07-01: 6.5%" in n for n in by["NEW"]["notes"]), by["NEW"]["notes"])
        self.assertTrue(any("completion_date not given: 12.5%" in n for n in by["BLANK"]["notes"]), by["BLANK"]["notes"])


class TheNote(unittest.TestCase):
    def test_the_method_says_it(self):
        note = src("docs", "methods", "severance.md")
        self.assertIn("code 1N", note)
        self.assertIn("R-9015i", note)

    def test_the_tax_rules_builder_keeps_one_id_a_row(self):
        # the same two variant ids now stand under two products: the builder's event_id must tell them apart
        self.assertIn("condensate", src("warehouse", "derived", "impact_tax_rules.py").split("for v in p.get(\"variants\", [])")[1][:900])


if __name__ == "__main__":
    unittest.main()
