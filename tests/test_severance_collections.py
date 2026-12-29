"""The hover by "Tax at the base rate" on /severance (decided by chain 795 on 29 November 2026; entry 102 of
docs/reviews/rulings-ranked-2026-11-17.md): the four Texas oil rows the page reads are the replication's cross-check's, to
the dollar, and the hover speaks of Texas oil. The drawn hover is read by site/scripts/test-severance-collections.mjs,
which needs the site's modules; it runs here where they are. No network, no model, no site build."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheCollectionsHover(unittest.TestCase):
    def test_the_rows_are_the_cross_checks(self):
        copy = json.loads(read("site", "data", "severance_collections.json"))["texas_oil"]
        rows = json.loads(read("replication", "severance", "crosscheck.json"))["rows"]
        self.assertEqual(len(copy), 4)
        for r in copy:
            price = "WTI Cushing monthly mean" if r["price"].startswith("WTI") else "Texas first purchase price"
            x = [c for c in rows if c["what"].startswith(f"Texas oil production tax, fiscal {r['fiscal_year']}:") and price in c["what"]]
            self.assertEqual([(c["ours"], c["theirs"]) for c in x], [(r["ours_usd"], r["collected_usd"])])
        self.assertEqual([round((r["ours_usd"] / r["collected_usd"] - 1) * 100, 1) for r in copy], [25.0, 22.8, 23.0, 22.1])

    def test_the_hover_speaks_of_texas_oil(self):
        page = read("site", "app", "severance", "Calculator.tsx")
        self.assertIn("It was measured for Texas oil", page)
        # chain 1010, TAX-03 (29 December 2026): the hover gives Texas gas too (the cross-check's two gas rows), so the
        # line that read "No other state's collections, nor gas, are in these figures." no longer says ", nor gas"
        self.assertIn("No other state&apos;s collections are in these figures.", page)
        self.assertIn("On Texas gas:", page)
        self.assertNotIn("is a ceiling", page)

    def test_the_drawn_hover(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            raise unittest.SkipTest("node or the site's modules are not here")
        r = subprocess.run([node, "--import", "./scripts/tsx-register.mjs", "scripts/test-severance-collections.mjs"], cwd=SITE,
                           capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])


if __name__ == "__main__":
    unittest.main()
