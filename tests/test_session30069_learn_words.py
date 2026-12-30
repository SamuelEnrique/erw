"""Session 30069 (chain 970): the Learn pages say where a figure is from in words, not in this repository's file paths."""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*parts):
    with open(os.path.join(ROOT, "site", *parts), encoding="utf-8") as f:
        return f.read()


def shown(text):
    """The page's code without its comments."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return "\n".join(re.sub(r"(^|\s)//.*$", "", line) for line in text.split("\n"))


class TheLearnPagesNameNoPath(unittest.TestCase):
    def test_no_path_is_told(self):
        for page in ("problems", "bill"):
            code = shown(src("app", "learn", page, "page.tsx"))
            for path in ("site/data/", "docs/methods/", "warehouse/"):
                self.assertNotIn(path, code, page)

    def test_the_set_that_reads_page_figures_says_so_and_its_csv_names_them(self):
        self.assertIn("It also reads the figures behind this site&apos;s own pages; its CSV says which.", src("app", "learn", "problems", "page.tsx"))
        self.assertIn("Each row's key is its check key", src("lib", "problemkit.ts"))

    def test_the_cost_of_power_links_to_its_method(self):
        self.assertIn('href="/data/methods/cost_of_power"', src("app", "learn", "bill", "page.tsx"))
        self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "methods", "cost_of_power.md")))

    def test_the_rates_still_cite_their_tariffs(self):
        with open(os.path.join(ROOT, "site", "data", "bill_rules.json"), encoding="utf-8") as f:
            rules = json.load(f)
        self.assertGreaterEqual(len(rules["bills"]), 5)
        self.assertIn("each rate as its tariff states it (PG&E Electric Schedule E-TOU-C", src("app", "learn", "bill", "page.tsx"))


if __name__ == "__main__":
    unittest.main()
