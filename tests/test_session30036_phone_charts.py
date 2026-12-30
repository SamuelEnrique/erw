"""Session 30036 (chain 970, rows C990-3 and C990-14): charts of time on a phone, and labels that do not touch.

    python -m pytest tests/test_session30036_phone_charts.py
"""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheAxisOfTime(unittest.TestCase):
    def run_ts(self, body):
        node = shutil.which("node")
        if not node:
            self.skipTest("no node here")
        r = subprocess.run([node, "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", body], cwd=SITE, capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        return json.loads(r.stdout)

    def test_which_groups_are_time(self):
        cases = {"years": ["2024", "2025", "2026"], "last12": ["2025", "2026", "Last 12 months"], "quarters": ["2025 Q4", "2026 Q1"], "months": ["Dec 2025", "Jan 2026"],
                 "grids": ["ERCOT", "SPP", "Lower 48"], "one": ["2026"], "backwards": ["2026", "2025"], "mixed": ["2025", "ERCOT"], "none": []}
        got = self.run_ts("const m = await import('./lib/timeaxis.ts'); const t = m.isTime ?? m.default.isTime; const c = " + json.dumps(cases) + "; console.log(JSON.stringify(Object.fromEntries(Object.entries(c).map(([k, v]) => [k, t(v)]))));")
        self.assertEqual({k for k, v in got.items() if v}, {"years", "last12", "quarters", "months"})

    def test_every_marked_drawing_marks_its_scale(self):
        for path, n in ((("site", "app", "queues", "page.tsx"), 3), (("site", "app", "cost-of-power", "battery", "awards", "page.tsx"), 1), (("site", "app", "storage", "buildout", "parts.tsx"), 2)):
            s = src(*path)
            self.assertEqual((s.count('data-time-axis="1" style={toRight(W, L, R)}'), s.count('data-scale="1"'), s.count('data-corner="1"')), (n, n, n), path)
        self.assertIn('isTime(groups.map((g) => g.label))', src("site", "components", "tool", "GroupedBars.tsx"))

    def test_the_owners_and_the_grids_are_not_marked(self):
        self.assertNotIn("data-time-axis", src("site", "app", "storage", "owners", "view.tsx"))

    def test_only_a_phone_moves_anything(self):
        css = src("site", "app", "tokens.css").replace("\r\n", "\n")
        blocks = re.findall(r"@media \(max-width: 639px\) \{\n.*?\n\}\n", css, re.S)
        inside = sum(b.count("data-time-axis") for b in blocks)
        self.assertGreater(inside, 0)
        self.assertEqual(css.count("data-time-axis"), inside)

    def test_a_frame_opens_once(self):
        s = src("site", "components", "ScrollRegions.tsx")
        self.assertIn('el.dataset.openedNewest !== "1"', s)
        self.assertIn("if (el.scrollLeft === 0) el.scrollLeft = over;", s)
        self.assertIn("openAtNewest(); markScrollers();", s)


class TheLabels(unittest.TestCase):
    def test_ninety_days_keep_a_gap_at_both_widths(self):
        width = len("2026-09-21") * 12 * 0.56
        for plot in (760 - 58 - 12 - 60, 358 - 58 - 12 - 60):
            bw = plot / 90
            every = -(-(width + 6) // bw)
            self.assertGreaterEqual(every * bw - width, 6)

    def test_a_phone_draws_the_last_months_and_says_so(self):
        s = src("site", "components", "svgchart.tsx")
        self.assertIn("const cut = phoneLast && !table && W < 480 && allX.length > phoneLast ? allX.length - phoneLast : 0;", s)
        self.assertIn("The last {n} of {allX.length} are drawn at this width; the Table has every one.", s)
        both = src("site", "app", "curtailment", "page.tsx") + src("site", "app", "curtailment", "Sections.tsx")
        self.assertEqual(sorted(re.findall(r'<XY id="([a-z-]+)" phoneLast=\{36\}', both)), ["battery-months", "months", "months-fuel", "months-reason", "worth-months"])
        # what the drawing counts from the first category is not given to a chart that is cut
        for tag in re.findall(r"<XY id=[^>]*phoneLast=[^>]*", both):
            for prop in ("nameOf", "shade", "marks", "band="):
                self.assertNotIn(prop, tag)


if __name__ == "__main__":
    unittest.main()
