"""Session 30053 (chain 970): small faults the launch audit's readers named: counts, signs, units and words that were wrong as drawn."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, "site", *p), encoding="utf-8") as f:
        return f.read()


class TheWords(unittest.TestCase):
    def test_a_count_past_its_floor_is_not_said_to_be_of_the_floor(self):
        self.assertIn("w.days >= w.min_days ? `days (at least ${w.min_days} are needed)`", src("app", "forecast", "lines.tsx"))

    def test_no_minus_zero_and_no_name_twice(self):
        self.assertIn("(Math.abs(v) < 0.05 ? 0 : v).toFixed(1)", src("app", "states", "page.tsx"))
        self.assertIn("p.name && p.name !== p.code", src("app", "storage", "places", "page.tsx"))

    def test_the_words_hold_on_a_phone(self):
        self.assertIn(".showNavInfo(false)", src("app", "network", "Network.tsx"))
        for f in ("page.tsx", "EvGame.tsx"):
            self.assertNotIn("on the left to see", src("app", "play", "ev", f))
            self.assertNotIn("any number on the", src("app", "play", "ev", f))

    def test_units_are_said(self):
        self.assertIn("TBtu: trillion British thermal units", src("app", "industry", "page.tsx"))
        self.assertIn('"Hours above 200, %"', src("app", "prices", "compare", "page.tsx"))

    def test_a_visitor_is_not_told_of_the_live_set(self):
        for p in ("congestion", "conditions"):
            self.assertNotIn("the site&apos;s live set nor Redivis", src("app", p, "page.tsx"))


if __name__ == "__main__":
    unittest.main()
