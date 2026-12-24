"""Audit of the home page, finding 2 (session 10236, docs/reviews/home-model-audit-2026-11-26.md): the Analysis group's
line ended "and the Thesis Builder, every answer from the tables". A Thesis Builder run (warehouse/thesis/run.py,
execute_market since session 169) researches the market with web search and draws its trends from the EIA's and FRED's
series; the tool is internal (the page is not found without the internal view's cookie).

1. The runner's market research uses web search, and searches for no company. Passes on main.
2. The fix on this branch, words only: "every answer from the tables" is said of the tools that read the tables, and the
   Thesis Builder is named as internal, its reports citing the web pages and public series they rest on. Fails on main.
Nothing here sets the environment, reads a table or makes a request."""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheAnalysisLine(unittest.TestCase):
    def test_the_thesis_builder_reads_the_web(self):
        run = src("warehouse", "thesis", "run.py")
        self.assertIn("COMPANY_SEARCH = False", run)
        self.assertIn("Research this niche for an investor who is new to it, with web search.", run)
        # chain 805: the internal view, or a reviewer let in by chain 800's link (site/lib/thesis/access.ts); nobody else
        page = src("site", "app", "thesis", "page.tsx")
        self.assertIn("const viewer = await viewerOf(await cookies(), asked ?? null);", page)
        self.assertIn("if (!viewer) notFound();", page)

    def test_the_line_says_so(self):
        # session 30077: the line is in parts, a page each; the Thesis Builder stands apart from what the tables answer
        page = src("site", "app", "page.tsx")
        line = re.search(r"  Analysis: \{ (.+?)\] \},", page, re.S).group(1)
        self.assertIn('lead: "Every answer from the tables"', line)
        self.assertNotIn("Thesis Builder", line)
        self.assertIn('const THESIS_LINE = " And the Thesis Builder, internal, whose market reports cite the web pages and public series they rest on.";', page)


if __name__ == "__main__":
    unittest.main()
