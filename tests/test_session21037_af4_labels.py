"""Chain 900 (session 21037), row AF4 of docs/state/after_freeze.md, landed on Samuel's word of 18 December 2026.

Energy Research Warehouse (ERW). A finding card's category x axis printed its labels run together when it held many
categories (on /internal/research at 1280 px: the 2-hour battery's 124 discharge hours, gas storage's 104 report weeks,
the nuclear outages' 294 days). Both category axes, site/lib/findingchart.ts's and site/lib/discoverychart.ts's, now
print one label in every few past LABEL_THIN categories, about LABEL_TARGET in all, and let ECharts hide any that would
still overlap. The 57 labels of the carbon allowance chart stay as ECharts thinned them ("auto"). No figure or tooltip
changes. No request, no model call, no build.
"""

import math
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def interval(n, thin, target):
    """The rule as lib/discoverychart.ts writes it: "auto" up to thin categories, else ceil(n / target) - 1."""
    return math.ceil(n / target) - 1 if n > thin else "auto"


class TheRule(unittest.TestCase):
    def setUp(self):
        self.d = src("site", "lib", "discoverychart.ts")
        m = re.search(r"export const LABEL_THIN = (\d+), LABEL_TARGET = (\d+);", self.d)
        self.assertIsNotNone(m)
        self.thin, self.target = int(m.group(1)), int(m.group(2))

    def test_the_helper_is_written_once(self):
        self.assertIn('export const labelInterval = (n: number): number | "auto" => (n > LABEL_THIN ? Math.ceil(n / LABEL_TARGET) - 1 : "auto");', self.d)
        self.assertNotIn("LABEL_THIN =", src("site", "lib", "findingchart.ts"))

    def test_both_category_axes_use_it_and_hide_overlaps(self):
        f = src("site", "lib", "findingchart.ts")
        self.assertIn('import { discoveryOption, labelInterval } from "./discoverychart";', f)
        self.assertIn("axisLabel: { color: MUTED, fontSize: 11, interval: labelInterval(x.length), hideOverlap: true }", f)
        self.assertIn("axisLabel: { color: MUTED, fontSize: 11, interval: labelInterval(c.x.length), hideOverlap: true }", self.d)

    def test_the_three_charts_print_about_a_dozen_labels_and_the_carbon_chart_is_unchanged(self):
        for n in (124, 104, 294):
            k = interval(n, self.thin, self.target)
            shown = math.ceil(n / (k + 1))
            self.assertTrue(10 <= shown <= self.target, (n, k, shown))
        self.assertEqual(interval(57, self.thin, self.target), "auto")


class TheFiles(unittest.TestCase):
    def test_no_dash_of_the_forbidden_kind(self):
        for parts in (("site", "lib", "findingchart.ts"), ("site", "lib", "discoverychart.ts"), ("tests", "test_session21037_af4_labels.py")):
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)


if __name__ == "__main__":
    unittest.main()
