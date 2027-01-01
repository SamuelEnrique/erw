"""Chain 1010, item AIE-14 (session 49101): the page says what the authors who ran the search say of the 2019 estimate.

Energy Research Warehouse (ERW). /ai-energy lists two figures for one thing, the neural architecture search that
produced the Evolved Transformer: Strubell and others' estimate of 2019 and Google's authors' own figure. The page
said "both rows stand ... and neither is preferred" and no more. A reader could not tell that the authors who ran the
search say, in two papers the page lists, that the estimate took a small trial task for the full one.

Both publications print both figures (saved copies of 19 November 2026):
  Patterson and others 2021 (arXiv 2104.10350): "Strubell et al.'s energy estimate for NAS ended up 18.7X too high for
  the average organization (see Appendix C) and 88X off in emissions for energy-efficient organizations like Google".
  Patterson and others 2022 (arXiv 2204.05149): "The actual overshoot was 18.7x for computation and 5x for Google
  versus the average datacenter, so the real emissions for the one-time search were 88x less".
The figures are the publications', typed, with the papers named; the ERW computes nothing here.

  1. the decision "no-pair" and the hover "what it measures" carry the sentence, after the words they had;
  2. the method note carries it with the two papers' addresses;
  3. the two papers are rows of the page's file, so "listed here" is true;
  4. where the saved copies are on the machine, each prints both figures.

    python -m unittest tests.test_c1010_aie14 -v
"""

import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SENTENCE = ("Google's authors, who ran the search, say in two papers listed here that the 2019 estimate took a small trial task for "
            "the full one: 18.7 times too high in energy for an average organization, and 88 times in emissions for Google.")
PAPERS = ("https://arxiv.org/abs/2104.10350", "https://arxiv.org/abs/2204.05149")
RAW = os.path.join("warehouse", "raw", "ai_energy_published", "20261119T1230Z")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def typed(text):
    """A page's source as a reader's words: the apostrophe entity is the apostrophe."""
    return text.replace("&apos;", "'").replace("\\'", "'")


class ThePage(unittest.TestCase):
    def test_the_decision(self):
        dec = typed(src("site", "app", "ai-energy", "Decisions.tsx"))
        block = dec[dec.index('key: "no-pair"'):dec.index('key: "which-publications"')]
        self.assertIn(SENTENCE, block)
        kept = "both rows stand, each with its subject, and neither is preferred: the neural architecture search that produced the Evolved Transformer"
        self.assertIn(kept, block)
        self.assertLess(block.index(kept), block.index(SENTENCE))

    def test_the_hover(self):
        page = typed(src("site", "app", "ai-energy", "page.tsx"))
        hint = re.search(r'<Hint words="what it measures" why="([^"]+)"', page).group(1)
        self.assertIn(SENTENCE, hint)
        kept = "Where two publications give a figure for the same thing (the search that produced the Evolved Transformer), both rows stand, each with its subject."
        self.assertIn(kept, hint)
        self.assertLess(hint.index(kept), hint.index(SENTENCE))

    def test_the_method_note(self):
        note = src("docs", "methods", "ai_energy_published.md")
        row = next(ln for ln in note.split("\n") if ln.startswith("| `no-pair` |"))
        self.assertIn("18.7 times too high in energy for an average organization, and 88 times in emissions for Google", row)
        for p in PAPERS:
            self.assertIn(p, row)
        self.assertIn("where two publications give a figure for the same thing, both rows stand", row)
        self.assertEqual(row.count("|"), 4)                       # still one row of three cells

    def test_the_two_papers_are_listed(self):
        rows = json.loads(src("site", "data", "ai_energy.json"))["rows"]
        urls = {r["source_url"] for r in rows}
        for p in PAPERS:
            self.assertIn(p, urls)
        self.assertTrue(any("Evolved Transformer" in r["x_subject"] and r["source_url"] == PAPERS[1] for r in rows))

    def test_no_em_dash(self):
        for p in (("site", "app", "ai-energy", "Decisions.tsx"), ("site", "app", "ai-energy", "page.tsx"),
                  ("docs", "methods", "ai_energy_published.md")):
            self.assertNotIn(chr(0x2014), src(*p), p)


class ThePapers(unittest.TestCase):
    def saved(self, name):
        for root in (ROOT, os.environ.get("ERW_MAIN", r"C:\Users\Shared\Documents\erw")):
            p = os.path.join(root, RAW, name)
            if os.path.isfile(p):
                with open(p, encoding="utf-8", errors="replace") as f:
                    return re.sub(r"\s+", " ", f.read())
        self.skipTest(f"the saved copy {name} is not on this machine")

    def test_each_prints_both_figures(self):
        a = self.saved("patterson_2021.txt")
        self.assertRegex(a, r"energy estimate for NAS ended up 18\.7X too high for the average organization")
        self.assertRegex(a, r"88X off in emissions for energy-efficient organizations like Google")
        b = self.saved("patterson_2022.txt")
        self.assertIn("The actual overshoot was 18.7x for computation", b)
        self.assertIn("were 88x less", b)


if __name__ == "__main__":
    unittest.main()
