"""Chain 1010, item GEN-06: beside the node choice the generator tab says the basis is the node's average over the whole
day, and that a solar plant sells at midday, when nodes in the West sit lower.

Energy Research Warehouse (ERW). "What a generator earns" can price an ERCOT plant at a node: a percentile of its
class's nodes' mean daily basis to the hub average. A mean over the day is not what a solar plant is paid: it sells at
midday. The owner's list (chain 1010, GEN-06): beside the node choice, "This is the node's average over the whole day.
A solar plant sells at midday, when nodes in the West sit lower."

  1. site/scripts/test-c1010-gen06.mjs (node, without a build; skipped where node or the site's packages are absent):
     the page drawn for solar (both sentences), wind and the peaker (the first), and where no node is offered (none);
     and the claim checked on the West hub's and the West load zone's own hours;
  2. the words in the page's code; the method note's figures are the ones the node test prints.

    python -m unittest tests.test_c1010_gen06 -v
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


class ThePage(unittest.TestCase):
    def test_the_words_are_beside_the_node_choice(self):
        page = src("site", "app", "cost-of-power", "seller", "page.tsx")
        i = page.index('<ParamChoice name="nb"')
        block = page[i:page.index("/>", page.index("note={", i))]
        self.assertIn("This is the node&apos;s average over the whole day.", block)
        self.assertIn("A solar plant sells at midday, when nodes in the West sit lower.", block)
        self.assertIn("It moves scenarios A and B only.", block)
        self.assertNotIn(EM, page)

    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are not on this machine")
    def test_the_page_drawn_and_the_claim_checked(self):
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-gen06.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-1500:] + (r.stderr or "")[-3000:])
        m = re.search(r"ok: basis to the hub average, every hour and 10:00 to 16:00 Central: HB_WEST (-?[\d.]+) and (-?[\d.]+); LZ_WEST (-?[\d.]+) and (-?[\d.]+)", r.stdout)
        self.assertIsNotNone(m, r.stdout[-500:])
        hub_all, hub_mid, zone_all, zone_mid = (float(x) for x in m.groups())
        # the method note's figures are these
        note = src("docs", "methods", "generator_earns_algorithm.md")
        line = next(x for x in note.splitlines() if "chain 1010, item GEN-06" in x)
        self.assertIn(f"the West hub stood USD {abs(hub_all):.2f} per MWh below the hub average over every hour and {abs(hub_mid):.2f} below it from 10:00 to 16:00 Central", line)
        self.assertIn(f"the West load zone {abs(zone_all):.2f} above it over every hour and {abs(zone_mid):.2f} below it at midday", line)
        self.assertTrue(hub_all < 0 and hub_mid < 0 and zone_all > 0 and zone_mid < 0)

    def test_the_note_says_it(self):
        note = src("docs", "methods", "generator_earns_algorithm.md")
        line = next(x for x in note.splitlines() if "chain 1010, item GEN-06" in x)
        self.assertIn("This is the node's average over the whole day. A solar plant sells at midday, when nodes in the West sit lower.", line)
        self.assertNotIn(EM, line)


if __name__ == "__main__":
    unittest.main()
