"""Session 30050 (chain 970, row C990-54): the headline of the gas card is what its own bars say."""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "findings"))
import gas_sets_price as g  # noqa: E402


def rows(**by):
    return [{"grid": "ercot", "year": int(y[1:]), g.key(7.0): v} for y, v in by.items()]


class TheHeadline(unittest.TestCase):
    def test_the_swing_between_two_like_ends_is_told(self):
        got = g.swing_words(rows(y2019=38.8, y2020=33.4, y2021=52.0, y2022=51.3, y2023=33.2, y2024=32.7, y2025=40.9, y2026=5.0), 7.0, 2025)
        # chain 1010 (PRI-07) moved this pin: the same three figures, now said as what they count. "The share" alone,
        # under the title "GAS SETS THE PRICE LESS OFTEN?", read as the hours in which gas set the price
        self.assertEqual(got, "ERCOT's price sat below a gas plant's fuel cost in 52 percent of hours in 2021, 33 in 2024 and 41 in 2025")

    def test_a_flat_run_says_so_and_another_shape_gives_its_range(self):
        self.assertEqual(g.swing_words(rows(y2019=38, y2020=40, y2021=39), 7.0, 2021), "In ERCOT the share barely moved")
        self.assertEqual(g.swing_words(rows(y2019=50, y2020=30, y2021=49), 7.0, 2021), "In ERCOT the share ran from 30 percent in 2020 to 50 percent in 2019")

    def test_the_card_on_the_site_carries_it(self):
        with open(os.path.join(ROOT, "site", "data", "findings", "gas_sets_price.json"), encoding="utf-8") as f:
            c = json.load(f)
        ercot = next(s for s in c["chart"]["series"] if s["name"] == "ERCOT")
        r = [{"grid": "ercot", "year": int(y), g.key(7.0): v} for y, v in zip(c["chart"]["x"], ercot["values"])]
        n = c["numbers"]
        if abs(n["ercot_last"] - n["ercot_first"]) <= 5:
            self.assertEqual(c["subtitle"], g.swing_words(r, 7.0, n["last_full_year"]))


if __name__ == "__main__":
    unittest.main()
