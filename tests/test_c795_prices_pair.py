"""A hub's page, two hubs compared, A less B (ranked entry 113, decided by chain 795 on 29 November 2026:
docs/reviews/rulings-decided-2026-11-29.md). Energy Research Warehouse (ERW). The chooser is a list of the grid's hubs, every
table stands in a frame that scrolls sideways, and every difference is printed by one function (lib/format.ts, price). The
arithmetic and the drawing are held by site/scripts/test-prices-read.mjs, run here where site/node_modules is.

    python -m pytest -q tests/test_c795_prices_pair.py
"""
import os
import re
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TwoHubs(unittest.TestCase):
    def setUp(self):
        self.page = src("site", "app", "prices", "[entity]", "page.tsx")

    def test_the_chooser_is_a_list_and_no_box_is_typed_in(self):
        self.assertIn('<AutoSubmitSelect name="b" value={b}', self.page)
        self.assertNotIn("<input", self.page)
        self.assertIn("hubs.includes(bAsked)", self.page)   # an address naming no hub of the list draws nothing

    def test_the_page_is_not_prerendered_while_it_reads_its_address(self):
        # a page that declares generateStaticParams and reads searchParams fails when it is first asked for
        self.assertIn("searchParams }: PageProps", self.page)
        self.assertNotIn("generateStaticParams", self.page)

    def test_every_table_scrolls_inside_its_own_frame(self):
        self.assertEqual(len(re.findall(r'overflow-x-auto">\s*<table\b', self.page)), self.page.count("<table"))
        self.assertEqual(self.page.count("<table"), 2)
        self.assertIn("flex-wrap", self.page)

    def test_one_rounding(self):
        lib = src("site", "lib", "hubpair.ts")
        self.assertNotRegex(lib, r"toFixed|Math\.round\((?!60)")
        for f in ("min", "mean", "median", "max"):
            self.assertIn("{price(d.%s)}" % f, self.page)

    def test_the_note_says_what_the_page_does(self):
        n = src("docs", "methods", "power_prices.md")
        self.assertIn("### Two hubs compared, A less B", n)
        self.assertIn("decided by chain 795 on 29 November 2026", n)

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_the_drawing_and_the_arithmetic(self):
        out = subprocess.run(["node", "--import", "./scripts/prices-read-register.mjs", "scripts/test-prices-read.mjs"],
                             cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stdout[-3000:] + out.stderr[-2000:])
        self.assertIn("A less B: B less A is its negative", out.stdout)


if __name__ == "__main__":
    unittest.main()
