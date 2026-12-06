"""Session 13030 (chain 800, desktop window 1): look B on the reviewer's start page, /start (Samuel's choice of
5 December 2026; docs/reviews/scv-2026-12-04/look-parts.md, wiring-start.patch applied by hand). The four counts are one
sentence, still read (data-start-count on each); the tips' words are kept word for word in a Fold at the foot; two
wide doors and a ruled list of four, each door's steps in a Fold; the first-visit cuts S2, S3, S4, S12 and S15
(first-visit/start.md). Read from the source files. Energy Research Warehouse (ERW). No request, no model call."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class LookB(unittest.TestCase):
    def setUp(self):
        self.page = src("site", "app", "start", "page.tsx")
        self.lib = src("site", "lib", "start.ts")

    def test_the_counts_are_one_sentence_and_still_read(self):
        self.assertNotIn("<dl className=\"mb-6 grid", self.page)   # the four boxes are gone
        self.assertNotIn("<Tip ", self.page)
        # session 14000 (the mockup "Start"): the warehouse's counts lead (components/look/WarehouseCounts.tsx, from
        # STATUS.md); the four site counts keep data-start-count, each with its tip, in the Fold at the foot
        self.assertIn('data-start-count={k}>{value}</span>', self.page)
        self.assertIn('c ? c.tables.toLocaleString("en-US")', self.page)
        self.assertIn("<WarehouseCounts status={DOCS.warehouse_status}", self.page)

    def test_no_tip_word_is_lost(self):
        # the tips' words stand in the Fold at the foot, from the same cells
        self.assertIn('<Fold label="How these are counted">', self.page)
        self.assertIn("{cells.map(([k, label, value, tip]) => (", self.page)   # session 14000: the value beside its label
        self.assertIn("<dd>{tip}</dd>", self.page)
        for words in ("(the catalogue on Data and methods)", "(the source registry on Terms)", "The latest time a table on the site was loaded."):
            self.assertIn(words, self.page)

    def test_two_wide_doors_then_a_ruled_list_each_with_its_steps_folded(self):
        # session 14000 (the mockup "Start"): the doors became the five tools' table; every door's line and three steps
        # stand in one Fold at the foot, so nothing a reader reached is lost
        self.assertIn('<Fold label="Try this"', self.page)
        # session 14100 (ruling B1): drawn by doorsFor, whose Thesis steps follow the reviewer's showcase
        self.assertIn("{doorsFor(showcaseFor(true).length).map((d) => <Steps key={d.id} d={d} />)}", self.page)
        self.assertNotIn("uppercase", self.page)
        self.assertIn('data-start-tools="1"', self.page)

    def test_first_visit_cuts(self):
        self.assertIn('<Link href={d.href}>{d.title}</Link>', self.page)  # S2 (session 14000: a link in the Fold's text)
        self.assertIn('title: { absolute: "Energy Research Warehouse" }', self.page)                          # S3
        self.assertIn('line: "What a datacenter pays for power, grid by grid.",', self.lib)                   # S4
        self.assertIn('["refresh", "Last updated",', self.page)                                               # S12
        self.assertIn('"Rows in those tables, as last counted."', self.page)                                  # S15, as challenged
        self.assertNotIn("Newest refresh", self.page)

    def test_no_dash(self):
        for t in (self.page, self.lib, src("tests", "test_session13030_start.py")):
            self.assertNotIn(chr(0x2014), t)
            self.assertNotIn(chr(0x2013), t)


if __name__ == "__main__":
    unittest.main()
