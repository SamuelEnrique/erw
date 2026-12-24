"""Session 12202 (chain 800, part E): the reviewer's start page, /start (site/app/start/page.tsx, site/lib/start.ts).
Samuel's sentence word for word, the live counts read from the catalogue and the source registry, six doors with three
steps each, no battery or held grid named, and the page in review like every other.
Energy Research Warehouse (ERW). No request, no model call."""
import os
import re
import unittest

from open_pages import release_line  # noqa: E402  (session 30079: the one list)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


SENTENCE = "The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools."


class TheWords(unittest.TestCase):
    def setUp(self):
        self.lib = src("site", "lib", "start.ts")
        self.page = src("site", "app", "start", "page.tsx")

    def test_samuels_sentence_word_for_word(self):
        self.assertIn(f'export const ERW_SENTENCE = "{SENTENCE}";', self.lib)
        self.assertIn("ERW_SENTENCE", self.page)

    def test_six_doors_three_steps_each(self):
        doors = re.findall(r'id: "(\w+)", href: "([^"]+)"', self.lib)
        self.assertEqual([d[0] for d in doors], ["grid", "datacenters", "ask", "research", "thesis", "about"])
        self.assertEqual([d[1] for d in doors], ["/grid", "/cost-of-power", "/ask", "/research", "/thesis", "/about"])
        steps = re.findall(r"steps: \[(.*?)\],", self.lib)
        self.assertEqual(len(steps), 6)
        for s in steps:
            self.assertEqual(len(re.findall(r'"[^"]+"', s)), 3, s)

    def test_every_door_is_a_reviewers_page(self):
        rv = src("site", "lib", "reviewer.ts")
        for href in ("/start", "/grid", "/cost-of-power", "/ask", "/research", "/thesis", "/about"):
            self.assertIn(f'path: "{href}"', rv, href)

    def test_no_battery_no_held_grid_no_dash(self):
        for t in (self.lib, self.page):
            words = re.sub(r"/\*.*?\*/", "", re.sub(r"(?m)^\s*//.*$", "", t), flags=re.S)   # what a reader can see, not the comments
            self.assertIsNone(re.search(r"(?i)batter|storage|seller|game|PJM|MISO|NYISO|ISO-NE", words))
            self.assertNotIn(chr(0x2014), t)
            self.assertNotIn(chr(0x2013), t)

    def test_the_counts_come_from_the_live_catalogue_and_the_registry(self):
        # session 12410 (hostile read S1): /start counts as /about and /data do, with lib/about.ts
        self.assertIn("counts(cat.data, DOCS.sources)", self.page)
        self.assertIn('import { counts } from "@/lib/about";', self.page)
        self.assertNotIn("startCounts", self.page + self.lib)
        self.assertIn("export const revalidate = 3600;", self.page)

    def test_the_page_is_in_review_and_not_indexed(self):
        rel = src("site", "lib", "release.ts")
        self.assertIn(release_line("/start") + ",", rel)
        self.assertRegex(self.page, r"index:\s*false")


if __name__ == "__main__":
    unittest.main()
