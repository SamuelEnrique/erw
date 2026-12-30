"""Session 30041 (chain 970, rows C990-47 and 48): /conditions opens on a grid with its strips held, the queue explorer on an entry year with enough positions."""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Conditions(unittest.TestCase):
    def test_it_opens_on_the_grid_with_the_most_strips_held(self):
        s = src("site", "app", "conditions", "page.tsx")
        opens = re.search(r'\(one\(q, "a"\) as string\) : "(\w+)"', s).group(1)
        folder = os.path.join(ROOT, "site", "data", "conditions")
        shown = {}
        for name in os.listdir(folder):
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                d = json.load(f)
            if isinstance(d, dict) and "strips" in d:
                shown[d["op"]] = sum(1 for v in d["strips"].values() if v["status"] == "shown")
        self.assertGreater(len(shown), 3)
        self.assertEqual(shown[opens], max(shown.values()), shown)

    def test_a_strip_no_grid_holds_is_not_drawn(self):
        s = src("site", "app", "conditions", "page.tsx")
        self.assertIn('{ANY_HOLDS("reserves") ? <Blank', s)
        self.assertIn("...STRIPS_HELD.map((k) => STRIP_NAMES[k])", s)


class TheQueueExplorer(unittest.TestCase):
    def test_the_last_year_has_enough_positions_and_the_years_passed_over_are_named(self):
        s = src("site", "app", "explore", "interconnection", "page.tsx")
        n = re.search(r"const ENOUGH = (\d+);", s).group(1)
        self.assertIn('"positions_entered") ?? 0) >= ENOUGH', s)
        self.assertIn("data-years-passed-over", s)
        self.assertIn(f"{n} positions or more", src("site", "app", "explore", "interconnection", "Decisions.tsx"))
        self.assertIn(f"holds {n} positions or more", src("docs", "methods", "energy_projects.md"))


if __name__ == "__main__":
    unittest.main()
