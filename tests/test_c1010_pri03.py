"""Chain 1010, item PRI-03: on /curtailment/where-when no drawn line joins a day-ahead year to a real-time year.

Energy Research Warehouse (ERW). The view counts a place's hours priced below zero on real-time prices where it holds
95 percent of the year's hours and on day-ahead prices otherwise, "said per place and year". The trend by year joined
them in one line: the SPP South hub ran from 4.42 percent in 2023 (day-ahead) to 13.18 percent in 2024 (real time) as if
it were one series. The owner's list (chain 1010, PRI-03): break the line where by_year[y].basis changes, label each
stretch day-ahead or real time, add a Market column to the ranking. Its test: no drawn line holds two markets.

  1. site/scripts/test-c1010-pri03.mjs (node, without a build; skipped where node or the site's packages are absent):
     the list's test on every place of the page file, a made-up place for the break, the page drawn for the SPP South
     hub (two lines, the note of the break, the ranking's Market column) and for a place of one market;
  2. the file: the SPP South hub does change market between 2023 and 2024, so the break is a real one;
  3. the words in the page's code and in the method note.

    python -m unittest tests.test_c1010_pri03 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFile(unittest.TestCase):
    def test_a_place_changes_market_between_two_drawn_years(self):
        d = json.loads(src("site", "data", "curtailment", "where_when.json"))
        p = next(x for x in d["prices"] if x["id"] == "spp:SPPSOUTH_HUB")
        self.assertEqual((p["by_year"]["2023"]["basis"], p["by_year"]["2024"]["basis"]), ("da", "rt"))
        self.assertIsNotNone(p["by_year"]["2023"]["share_negative_pct"])
        self.assertIsNotNone(p["by_year"]["2024"]["share_negative_pct"])


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")), "node or the site's packages are absent")
class ThePageDrawn(unittest.TestCase):
    def test_no_drawn_line_holds_two_markets(self):
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-pri03.mjs"],
                           capture_output=True, text=True, encoding="utf-8", timeout=300, cwd=SITE)
        self.assertEqual(r.returncode, 0, (r.stdout[-600:] + r.stderr[-1800:]))
        self.assertIn("ok: ", r.stdout)


class TheWords(unittest.TestCase):
    def test_the_page(self):
        p = src("site", "app", "curtailment", "where-when", "page.tsx")
        self.assertIn("priceTrendLines(", p)
        self.assertIn('head={["Place", "Grid", "Year", "Market", "Hours below zero", "Share"]}', p)
        self.assertIn("data-trend-markets", p)
        lib = src("site", "lib", "wherewhen.ts")
        self.assertIn("export function priceStretches(", lib)
        self.assertIn("export const marketWords", lib)

    def test_the_note(self):
        n = src("docs", "methods", "where_when.md")
        self.assertIn("chain 1010, item PRI-03", n)
        self.assertIn("one line for each stretch of years counted on one market", n)

    def test_no_em_dash(self):
        for p in (("site", "app", "curtailment", "where-when", "page.tsx"), ("site", "lib", "wherewhen.ts"), ("docs", "methods", "where_when.md"),
                  ("site", "scripts", "test-c1010-pri03.mjs"), ("tests", "test_c1010_pri03.py")):
            self.assertNotIn(EM, src(*p), "/".join(p))


if __name__ == "__main__":
    unittest.main()
