"""Session 30061 (the launch audit's readers): the demand heat map has a scale in its own colors, a hub's page asks for a hub in
words, and the companies list draws no column whose every cell is 0 while its table is held."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class ScaleAndColumns(unittest.TestCase):
    def test_the_scale_uses_the_cells_own_strength(self):
        g = src("site", "components", "demand", "Growth.tsx")
        self.assertIn("fillOpacity={0.08 + 0.92 * (Math.abs(c.pct) / max)}", g)      # a cell
        self.assertIn("fillOpacity={0.08 + 0.92 * Math.abs(s)}", g)                  # the scale
        self.assertIn('data-heat-scale="1"', g)

    def test_the_hub_choice_and_the_held_column(self):
        self.assertIn('label: "Choose a hub to compare"', src("site", "app", "prices", "[entity]", "page.tsx"))
        c = src("site", "app", "companies", "page.tsx")
        self.assertEqual(c.count("{policyHeld ? null : <"), 2)       # the head and the cell go together


if __name__ == "__main__":
    unittest.main()
