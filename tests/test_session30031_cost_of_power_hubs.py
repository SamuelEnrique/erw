"""Session 30031 (chain 970, rows C990-25 and C990-44): the cost of power's grid view names each hub as what it is.

cost_of_power_monthly holds places beside each grid's main hub for the bill's page. The view compared them all under the
grid's name, so Houston's and North Texas's prices were drawn as "ERCOT HB_HUBAVG".
"""

import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheGridView(unittest.TestCase):
    def test_one_hub_a_grid(self):
        s = src("site", "app", "cost-of-power", "GridsView.tsx")
        hubs = dict(re.findall(r'(\w+): "(\w+:[^"]+)"', re.search(r"const MAIN_HUB[^{]*\{(.*?)\};", s, re.S).group(1)))
        isos = re.findall(r"^  (\w+): \{ name:", re.search(r"const ISO: .*?\n\};", s, re.S).group(0), re.M)
        self.assertEqual(sorted(hubs), sorted(isos))
        self.assertTrue(all(h.split(":")[0] == g for g, h in hubs.items()), hubs)
        self.assertIn(".filter((e) => MAIN_HUB[isoOf(e)] === e)", s)

    def test_the_hubs_are_the_builders(self):
        """The codes are those the table's builder writes, so none is a name no row carries."""
        b = src("warehouse", "derived", "cost_of_power.py")
        for code in ("HB_HUBAVG", "TH_SP15_GEN-APND", ".H.INTERNAL_HUB", "INDIANA.HUB", "N.Y.C.", "SPPNORTH_HUB"):
            self.assertIn(code, b)


class TheProblemSet(unittest.TestCase):
    def test_every_place_has_a_name(self):
        block = re.search(r"const HUBS: Record<string, string> = \{(.*?)\};", src("site", "lib", "problems.ts"), re.S).group(1)
        for e in ("ercot:LZ_HOUSTON", "ercot:LZ_NORTH", "ercot:HB_HUBAVG", "caiso:TH_NP15_GEN-APND"):
            self.assertIn(f'"{e}": "', block)


class TheHiddenTable(unittest.TestCase):
    def test_the_phones_sticky_rule_leaves_the_screen_readers_table_out(self):
        css = src("site", "app", "tokens.css")
        self.assertIn(':has(> svg[role="img"]) > :not(svg, .sr-only) {', css)
        self.assertIn(':has(> [data-bars-hover] > svg[role="img"]) > :not([data-bars-hover], .sr-only) {', css)


if __name__ == "__main__":
    unittest.main()
