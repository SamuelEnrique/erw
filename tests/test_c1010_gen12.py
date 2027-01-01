"""Chain 1010, item GEN-12: the generator tab's note under the income table no longer says "nothing is curtailed".

Energy Research Warehouse (ERW). Under the income table "What a generator earns" said of a solar or wind plant:
"nothing is curtailed, and no capacity or ancillary payment is counted." The fleet's output is EIA-930's generation,
which is what was sold after the grid curtailed: curtailed energy is not in it. What the model does is stop nothing
more. The owner's list (chain 1010, GEN-12): replace "nothing is curtailed" with "the output is what the fleet sold
after curtailment, and the model stops nothing more, so it also sells at prices below zero".

  1. the words in the page's code, and the old words gone from the page;
  2. site/scripts/test-c1010-gen12.mjs (node, without a build; skipped where node or the site's packages are absent):
     the page drawn for solar and wind, the note holds the new words and the rest of what it said; the peaker's and
     the battery's notes are as they were;
  3. the method note says the same.

    python -m unittest tests.test_c1010_gen12 -v
"""

import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
NEW = "the output is what the fleet sold after curtailment, and the model stops nothing more, so it also sells at prices below zero"
OLD = "nothing is curtailed"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class ThePage(unittest.TestCase):
    def test_the_words_are_replaced_in_the_page(self):
        page = src("site", "app", "cost-of-power", "seller", "page.tsx")
        self.assertIn(f"not its own node's; {NEW}, and no capacity or ancillary payment is counted.", page)
        self.assertNotIn(OLD, page)
        self.assertNotIn(EM, page)

    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are not on this machine")
    def test_the_page_drawn(self):
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-gen12.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-1500:] + (r.stderr or "")[-3000:])
        self.assertIn("ok: the income note of solar and wind", r.stdout)


class TheNote(unittest.TestCase):
    def test_the_method_note_says_the_same(self):
        note = src("docs", "methods", "generator_earns_algorithm.md")
        line = next(x for x in note.splitlines() if "no clipped energy is recovered" in x)
        self.assertIn("The output is what the fleet sold after curtailment", line)
        self.assertIn("the model stops nothing more", line)
        self.assertIn("in an hour priced below zero the fleet still sells", line)
        self.assertNotIn("Nothing is curtailed, no clipped", line)
        self.assertNotIn(EM, line)


if __name__ == "__main__":
    unittest.main()
