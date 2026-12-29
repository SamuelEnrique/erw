"""Chain 1010, item GEN-04: with the gas peaker at ERCOT's West hub and West load zone, the generator tab says a gas
plant in West Texas buys at Waha, not at Henry Hub, and what its rule gives with cheaper gas.

Energy Research Warehouse (ERW). "What a generator earns" prices a peaker's fuel at Henry Hub wherever it stands. The
owner's list (chain 1010, GEN-04): at HB_WEST and LZ_WEST with the peaker, "A gas plant in West Texas buys at Waha, not
at Henry Hub. Waha averaged USD 1.15 per MMBtu in 2025 against 3.54. At that gap this rule gives USD <x> per kW for
2025, not <y>." 178 and 64 at the hub, 250 and 114 at the zone, computed with gas USD 2.389 lower. Its test: both pages
hold "Waha".

ERW holds no Waha price and the list names no publisher's page for the 1.15, so that average is not printed: the page
states the gap as an "if" and prints the figures it computes (178 and 64, 250 and 114, Henry Hub's 3.54).

  1. site/scripts/test-c1010-gen04.mjs (node, without a build; skipped where node or the site's packages are absent):
     both pages drawn, each holds "Waha"; the figures worked out again hour by hour from the page's files;
  2. the words in the page's code, no figure typed; no Waha average typed anywhere without a publisher;
  3. the method note's figures.

    python -m unittest tests.test_c1010_gen04 -v
"""

import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class ThePages(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are not on this machine")
    def test_both_pages_hold_waha(self):
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-gen04.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-1500:] + (r.stderr or "")[-3000:])
        self.assertIn("ok: West hub 178 and 64, West zone 250 and 114", r.stdout)

    def test_the_words_are_in_the_page_and_no_figure_is_typed(self):
        page = src("site", "app", "cost-of-power", "seller", "page.tsx")
        self.assertIn("A gas plant in West Texas buys at Waha, not at Henry Hub.", page)
        self.assertIn("gasLower(", page)
        block = page[page.index("{waha ? ("):page.index("session 235: the capture price, one chart and one table")]
        for typed in ("178", "250", "114", "3.54", "2.39", "1.15", " 64"):
            self.assertNotIn(typed, block, typed)
        # the note under the income table stands
        self.assertIn('data-income-note="1"', page)
        self.assertIn("no start cost, no minimum run, no capacity or ancillary payment is counted", page)

    def test_no_waha_average_without_its_publisher(self):
        lib = src("site", "lib", "seller", "waha.ts")
        self.assertIn("average: null, source: null, url: null,", lib)
        self.assertIn("gap: 2.389,", lib)
        self.assertNotIn(EM, lib)
        for p in (("site", "scripts", "test-c1010-gen04.mjs"), ("site", "app", "cost-of-power", "seller", "page.tsx"), ("site", "app", "cost-of-power", "seller", "model.ts")):
            self.assertNotIn(EM, src(*p), p)


class TheNote(unittest.TestCase):
    def test_the_note_says_it_with_the_computed_figures(self):
        note = src("docs", "methods", "generator_earns_algorithm.md")
        line = next(x for x in note.splitlines() if 'id="waha"' in x)
        self.assertIn("A gas plant in West Texas buys at Waha, not at Henry Hub", line)
        self.assertIn("USD 178 per kW for 2025 at the West hub, not 64, and 250 at the West load zone, not 114", line)
        self.assertIn("Henry Hub averaged USD 3.54 per MMBtu", line)
        self.assertIn("USD 2.389 per MMBtu", line)
        self.assertIsNone(re.search(r"Waha averaged USD \d", line), "no Waha average is stated as a fact without a publisher")
        self.assertNotIn(EM, line)


if __name__ == "__main__":
    unittest.main()
