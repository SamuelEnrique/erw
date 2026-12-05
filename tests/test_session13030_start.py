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
        for k in ("tables", "rows", "publishers", "refresh"):
            self.assertIn(f'data-start-count="{k}">{{v.{k}}}</span>', self.page, k)
        # each value is the cells' own expression, read from the catalogue and the registry, never typed
        self.assertIn("Object.fromEntries(cells.map(([k, , value]) => [k, value] as const))", self.page)
        self.assertIn('c ? c.tables.toLocaleString("en-US")', self.page)
        sentence = re.search(r'data-start-counts="1">(.*?)</p>', self.page, flags=re.S).group(1)
        words = re.sub(r"\{.*?\}", "", sentence)
        self.assertIsNone(re.search(r"\d", words), words)

    def test_no_tip_word_is_lost(self):
        # the tips' words stand in the Fold at the foot, from the same cells
        self.assertIn('<Fold label="How these are counted">', self.page)
        self.assertIn("{cells.map(([k, label, , tip]) => (", self.page)
        self.assertIn("<dd>{tip}</dd>", self.page)
        for words in ("(the catalogue on Data and methods)", "(the source registry on Terms)", "The latest time a table on the site was loaded."):
            self.assertIn(words, self.page)

    def test_two_wide_doors_then_a_ruled_list_each_with_its_steps_folded(self):
        self.assertIn('const WIDE = ["grid", "datacenters"];', self.page)
        self.assertIn('data-start-wide="1"', self.page)
        self.assertIn('data-start-rest="1"', self.page)
        self.assertIn('<Fold label="Try this"', self.page)
        self.assertNotIn("uppercase", self.page)
        self.assertIn('import { Fold } from "@/components/look";', self.page)
        # a door title in the smaller list is a brand h2 unless its classes carry ! (tokens.css stands outside the layers)
        self.assertIn("font-sans! text-sm! font-medium!", self.page)

    def test_first_visit_cuts(self):
        self.assertIn('className="underline decoration-1 underline-offset-2">{d.title}</Link>', self.page)  # S2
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
