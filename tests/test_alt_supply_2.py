"""/supply's box of two grids side by side (session 7726, 17 November 2026; decided by chain 795 on 29 November 2026).

Energy Research Warehouse (ERW). Ranked entry 103 (docs/reviews/rulings-ranked-2026-11-17.md): two grids side by
side (A and B, such as PJM against MISO), their burn rows over the weeks both hold. /supply takes ?burna= and
?burnb= (not ?b=, which is the second region of "The whole country" below) and draws, under the burn table, each fuel both grids hold over their common weeks (site/lib/supply.ts burnPair). The
table above it sets PJM's week of 13 November (gas 6.23 Bcf a day, coal 177.1 thousand short tons a day) against MISO's of
6 November (4.99; 202.2). Pinned with the page's own library on its committed file (site/data/supply.json, 17 November
2026 08:45 UTC): over the 50 weeks both hold, the newest common week 30 October, gas PJM 6.08 against MISO 4.92 (+1.16),
coal 154.8 against 217.4 (-62.6); means over the common weeks gas 7.41 and 5.09, coal 227.8 and 272.7. The burn rows are
EIA-930's, which the page draws already; no hold is lifted.

    python -m unittest tests.test_alt_supply_2 -v
"""

import json
import os
import re
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


class PjmAgainstMiso(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "scripts/alt-supply-figures.mjs"], cwd=SITE, capture_output=True, text=True, timeout=300)
        if p.returncode != 0:
            raise AssertionError(p.stderr[-2000:])
        cls.f = json.loads(p.stdout)
        cls.p = {x["fuel"]: x for x in cls.f["pair"]}
        # session 30034: the file is rebuilt every week, so what the page's library must answer is worked out here from the
        # file's own rows, not pinned to the figures of 17 November (which the docstring keeps)
        with open(os.path.join(SITE, "data", "supply.json"), encoding="utf-8") as fh:
            rows = {r["id"]: r for r in json.load(fh)["rows"]}
        cls.rows = rows

    def expected(self, fuel):
        a, b = (dict(zip(self.rows[f"burn-{g}-{fuel}"]["spark"]["t"], self.rows[f"burn-{g}-{fuel}"]["spark"]["v"])) for g in ("pjm", "miso"))
        both = sorted(t for t in a if t in b and a[t] is not None and b[t] is not None)
        return len(both), both[-1], a[both[-1]], b[both[-1]], sum(a[t] for t in both) / len(both), sum(b[t] for t in both) / len(both)

    def check(self, fuel):
        g, e = self.p[fuel], self.expected(fuel)
        self.assertEqual((g["weeks"], g["week"]), e[:2])
        self.assertGreater(g["weeks"], 40)
        for k, v in zip(("a", "b", "meanA", "meanB"), e[2:]):
            self.assertAlmostEqual(g[k], v, places=6)

    def test_the_column_sets_different_weeks(self):
        m = self.f["column"]
        self.assertEqual((m["pjm_gas"]["t"], m["miso_gas"]["t"]), tuple(self.rows[f"burn-{g}-natural-gas"]["last"]["t"] for g in ("pjm", "miso")))

    def test_the_box_does_not_take_the_country_sections_letter(self):
        """"The whole country" reads ?b= as its second region: the box's grids have names of their own, and its form keeps g and s."""
        with open(os.path.join(SITE, "app", "supply", "page.tsx"), encoding="utf-8") as fh:
            s = fh.read()
        self.assertIn("ga = one(q.burna), gb = one(q.burnb);", s)
        self.assertIn("<select name={`burn${k}`}", s)
        self.assertIn('{c.s ? <input type="hidden" name="s" value={c.s} /> : null}', s)

    def test_gas(self):
        self.check("natural-gas")

    def test_coal(self):
        self.check("coal")


class OnAPhone(unittest.TestCase):
    """Session 8401 (chain 503), browser row 366: at 390 px the page was 490 px wide. The box's table (six cells a row,
    each figure on one line) stood in no frame; it scrolls inside its own now, as the burn table above it does. The page
    drawn whole holds the same (site/scripts/test-alt-supply-ab-frame.mjs)."""

    def test_every_table_of_the_page_scrolls_inside_its_own_frame(self):
        with open(os.path.join(SITE, "app", "supply", "page.tsx"), encoding="utf-8") as fh:
            s = fh.read()
        self.assertRegex(s, r'<div className="overflow-x-auto">\s*<table className="border-collapse text-sm tabular-nums">')
        self.assertEqual(s.count("<table"), 2)
        self.assertEqual(len(re.findall(r'<div className="overflow-x-auto">\s*<table\b', s)), 2)

    def test_the_frame_in_the_fog_box_fades_on_the_box_colour(self):
        """A frame's fade covers its ends in white and keeps the first head cell on white (site/app/tokens.css); the box
        is fog (bg-paper), so inside it both take the box's colour."""
        with open(os.path.join(SITE, "app", "supply", "page.tsx"), encoding="utf-8") as fh:
            s = fh.read()
        with open(os.path.join(SITE, "app", "tokens.css"), encoding="utf-8") as fh:
            css = fh.read()
        self.assertRegex(s, r'<div id="ab" className="[^"]*\bbg-paper\b[^"]*" data-burn-ab=')
        frame = re.search(r"\.brand-a \[data-burn-ab\] \.overflow-x-auto \{([^}]*)\}", css)
        self.assertIsNotNone(frame, "no rule for the frame inside the box")
        self.assertEqual(frame.group(1).count("var(--color-paper), var(--color-paper)"), 2)
        self.assertNotIn("#FFFFFF", frame.group(1))
        self.assertRegex(css, r"\.brand-a \[data-burn-ab\] \.overflow-x-auto table th:first-child \{\s*background: var\(--color-paper\);")

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy (the page is drawn with react)")
    def test_the_page_drawn_with_two_grids(self):
        p = subprocess.run(["node", "--import", "./scripts/battery-awards-page-register.mjs", "scripts/test-alt-supply-ab-frame.mjs"], cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(p.returncode, 0, p.stdout[-1500:] + p.stderr[-1500:])
        self.assertIn("5 of 5 passed", p.stdout)


if __name__ == "__main__":
    unittest.main()
