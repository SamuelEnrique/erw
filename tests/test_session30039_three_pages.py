"""Session 30039 (chain 970, rows C990-27, 29 and 31): a held grid's address, the sources on /terms, the game's buttons."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheHeldGrid(unittest.TestCase):
    def setUp(self):
        s = src("site", "app", "grid", "page.tsx")
        self.page = s
        self.block = s[s.index("function HeldGrid"):s.index("export default async function GridTool")]

    def test_the_address_answers_with_words_and_no_figure(self):
        self.assertNotIn("notFound", self.page)
        for tag in ("<Num", "<Cite", "TableLicenses", "data-check", "await "):
            self.assertNotIn(tag, self.block)
        words = re.sub(r"\{[^{}]*\}|<[^<>]*>", " ", self.block[self.block.index("return ("):]).replace("Lower 48", "")
        self.assertIn("is not shown here", words)
        self.assertNotRegex(words, r"\d")

    def test_it_links_only_to_grids_that_can_be_read(self):
        self.assertEqual(sorted(re.findall(r'href="/grid\?grid=(\w+)"', self.block)), ["caiso", "ercot", "spp", "us48"])


class TheTerms(unittest.TestCase):
    def test_the_sources_are_folded_and_all_there(self):
        s = src("site", "app", "terms", "page.tsx")
        a, b = s.index("<details data-terms-sources={data.length}>"), s.index("</details>")
        self.assertIn("{data.map((s) => (", s[a:b])
        self.assertNotIn("components/look", s, "the terms read no tool's parts (test 408)")


class TheGame(unittest.TestCase):
    def test_the_buttons_stay_on_a_phones_screen_while_the_clock_runs(self):
        s = src("site", "app", "play", "battery", "Game.tsx")
        i = s.index('data-play-buttons="1"')
        row = s[s.rindex("<div", 0, i):i]
        self.assertIn("max-sm:sticky max-sm:bottom-0", row)
        self.assertIn("{playing ? (", s[s.rindex("{playing", 0, i):i])


if __name__ == "__main__":
    unittest.main()
