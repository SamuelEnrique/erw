"""Changed since its audit, /states, finding 1, words only (session 11412, docs/reviews/changed-since-audit-2026-11-28.md;
the states audit is docs/reviews/states-model-audit-2026-11-26.md).

Commit f86b669e0 ended each state's twelve retail months at the newest month with sales: EIA's prices reached September
2026 while the sales ended in August. The figures are right (restated to the digit). Three sentences no longer said what
the code does: every retail hover read "as the ERW's table eia_retail_sales_monthly holds it (newest: 2026-09)", the
part's one vintage being the prices' month (23 hovers on the default view, Texas); the decision "twelve-months" and the
method note said the sector table is "the newest twelve months the file holds". The fix names each table with its own
newest month, read from the file's arrays (retailNewest in site/lib/states.ts), and says the sector table ends at the
newest month with sales. No figure moves.

1. The rebuilt files: the twelve months end in August 2026, the file's vintage and newest month drawn are September,
   and no sales figure is held for September. Passes on main.
2. The page, the decision, the note and the contract say so. Fails on main."""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def flat(s):
    return " ".join(s.split())


class RetailNewestMonths(unittest.TestCase):
    def test_the_files(self):
        r = json.loads(src("site", "data", "states", "tx.json"))["retail"]
        # the files of 28 November ended a month before their newest month, whose sales EIA had not filed; since 29 November
        # (chain 790) the test follows the files: the twelve months end at the newest month every sector has sales for
        whole = [m for i, m in enumerate(r["months"]) if all(arr[i] is not None for arr in r["sales_mwh"].values())]
        self.assertEqual(r["last12"]["to"], whole[-1])
        self.assertEqual(r["last12"]["from"], whole[-12])
        self.assertIsNotNone(r["price_usd_per_mwh"]["all"][-1])

    def test_the_words(self):
        page = flat(src("site", "app", "states", "page.tsx"))
        self.assertIn("const retailSrcOf = (r: Retail, more?: string) =>", page)
        self.assertIn("(sales${sales ? `, newest: ${sales}` : \"\"}) and ${r.price_table} (prices${price ? `, newest: ${price}` : \"\"}) hold them.", page)
        self.assertNotIn("srcOf(A.retail", page.replace("retailSrcOf(A.retail", ""))
        self.assertNotIn("srcOf(a.retail", page.replace("retailSrcOf(a.retail", ""))
        self.assertIn("const src = retailSrcOf(r, r.revenue_note);", page)
        lib = flat(src("site", "lib", "states.ts"))
        self.assertIn("export function retailNewest(", lib)
        self.assertIn("what each sector bought and paid ends at the newest month with sales", flat(src("site", "app", "states", "Decisions.tsx")))
        self.assertIn("The retail part's window ends at the newest month with sales", flat(src("docs", "methods", "states_page.md")))
        self.assertIn("for the newest twelve months with sales in any of the page's sectors", flat(src("docs", "state", "page_files_states.md")))


if __name__ == "__main__":
    unittest.main()
