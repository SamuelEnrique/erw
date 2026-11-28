"""What changed since the audits, gate 3 of 28 November (session 11417, docs/reviews/changed-since-audit-2026-11-28.md,
finding 62, low, structure; a row for chain 780's chart mend, landing row 71 of docs/state/landing_request_portable.md):
since gate 3 (e3dad43b7) a category chart of twelve columns or fewer in which any two neighbours' names would stand
on each other writes every k-th name, k from the WIDEST name, everywhere on the axis. On a nominal axis that leaves
bars with no name that never clashed. The policy monitor's "Records by the scorer's sector" (twelve sectors, every
record of site/data/policy/monitor.json), drawn with the site's own code at 760 px, the width a page is first drawn
at (useWidth's initial): before gate 3 all 12 names were written, two pairs standing on each other (Transmission and
Transport, Transport and Grid conditions); after it 6 of 12 (Policy, Renewables, Generation, Other, Storage,
Transport): Nuclear, Gas, Oil, LNG, Transmission and Grid conditions are on hover and in the chart's Table only.
At 1,100 px no pair clashes and all 12 are written, as before.

Passes on main: it shows the finding with the chart's own rule (svgchart.tsx; the drawing is
runs/c770/s11417/draw_charts.mjs). Nothing changed: no word or figure is wrong, only which names a narrow chart writes."""
import json
import math
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONITOR = os.path.join(ROOT, "site", "data", "policy", "monitor.json")
CHART = os.path.join(ROOT, "site", "components", "svgchart.tsx")
BUILT = "2026-11-27"
# the twelve sectors in the chart's order (lib/policymonitor.ts sigBySector, sectorWords) on the file built 2026-11-27
SECTORS = ["Policy", "Nuclear", "Renewables", "Gas", "Generation", "Oil", "Other", "LNG", "Storage", "Transmission",
           "Transport", "Grid conditions"]


def text_width(s, size=12):
    return len(s) * size * 0.56


def bw_at(width, n):
    """CategoryChart's column width with no line series: L 58, R 12, gutter 60."""
    return (width - 12 - 60 - 58) / n


def written(labels, bw):
    n = len(labels)
    widest = max([1] + [text_width(s, 11) for s in labels])
    clash = any((text_width(labels[i - 1], 11) + text_width(labels[i], 11)) / 2 > bw * 1.15 for i in range(1, n))
    k = math.ceil(widest / bw) if n > 12 or clash else 1
    return [s for i, s in enumerate(labels) if i % max(1, k) == 0]


def clashing_pairs(labels, bw):
    return [(labels[i - 1], labels[i]) for i in range(1, len(labels))
            if (text_width(labels[i - 1], 11) + text_width(labels[i], 11)) / 2 > bw * 1.15]


class NominalAxisThinned(unittest.TestCase):
    def test_the_rule_is_on_main(self):
        with open(CHART, encoding="utf-8") as f:
            src = f.read()
        self.assertIn("const everyK = every ?? (n > 12 || clashX ? Math.ceil(widestX / bw) : 1);", src)

    def test_the_sector_chart_at_760_px(self):
        with open(MONITOR, encoding="utf-8") as f:
            built = json.load(f).get("built")
        if built != BUILT:
            self.skipTest(f"the measured file was built {BUILT}; this one {built}")
        bw = bw_at(760, 12)
        self.assertEqual(clashing_pairs(SECTORS, bw), [("Transmission", "Transport"), ("Transport", "Grid conditions")])
        self.assertEqual(written(SECTORS, bw), ["Policy", "Renewables", "Generation", "Other", "Storage", "Transport"])

    def test_at_a_desktop_width_all_are_written(self):
        self.assertEqual(written(SECTORS, bw_at(1100, 12)), SECTORS)


if __name__ == "__main__":
    unittest.main()
