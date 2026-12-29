"""Chain 1010, item PRI-07 (session 49101): the gas card's subtitle says what its share is a share of.

Energy Research Warehouse (ERW). The card "GAS SETS THE PRICE LESS OFTEN?" (warehouse/analysis/findings/
gas_sets_price.py) had the subtitle "In ERCOT the share rose to 52 percent in 2021, fell to 33 in 2024 and stood at 41
in 2025". "The share" of what is not said, and under that title a reader takes it for the share of hours in which gas
set the price. It is the opposite count: the hours in which the hub's price sat below a gas plant's fuel cost.

The subtitle now reads "ERCOT's price sat below a gas plant's fuel cost in 52 percent of hours in 2021, 33 in 2024 and
41 in 2025". The title is left: it is the owner's open question 6.

The figures are counted from the card's own committed rows (site/public/findings/erw_2026_gas_share_hours.csv) by the
builder's swing_words(); no table of the warehouse is read. The stored card and its pictures follow at the builder's
next run ("needs rebuild").

    python -m unittest tests.test_c1010_pri07 -v
"""

import csv
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FINDINGS = os.path.join(ROOT, "warehouse", "analysis", "findings")
ROWS = os.path.join(ROOT, "site", "public", "findings", "erw_2026_gas_share_hours.csv")
SENTENCE = "ERCOT's price sat below a gas plant's fuel cost in 52 percent of hours in 2021, 33 in 2024 and 41 in 2025"


def module():
    if FINDINGS not in sys.path:
        sys.path.insert(0, FINDINGS)
    import gas_sets_price
    return gas_sets_price


def rows():
    with open(ROWS, encoding="utf-8", newline="") as f:
        lines = [ln for i, ln in enumerate(f) if i >= 4]          # four header lines, skipped by count
    out = []
    for r in csv.DictReader(lines):
        out.append({"grid": r["grid"], "year": int(r["year"]),
                    **{k: (None if r[k] == "" else float(r[k])) for k in ("n_hours", "share_below_hr6p5", "share_below_hr7", "share_below_hr8")}})
    return out


class TheSubtitle(unittest.TestCase):
    def setUp(self):
        self.g = module()
        self.rows = rows()

    def test_the_rows_give_the_three_figures(self):
        by = {r["year"]: r["share_below_hr7"] for r in self.rows if r["grid"] == "ercot"}
        self.assertEqual([round(by[y]) for y in (2021, 2024, 2025)], [52, 33, 41])
        whole = {y: v for y, v in by.items() if y <= 2025}
        self.assertEqual(max(whole, key=whole.get), 2021)
        self.assertEqual(min((y for y in whole if 2021 < y < 2025), key=whole.get), 2024)

    def test_the_sentence(self):
        self.assertEqual(self.g.swing_words(self.rows, 7.0, 2025), SENTENCE)

    def test_the_figures_are_counted_from_the_rows(self):
        moved = [dict(r, share_below_hr7=60.4) if (r["grid"], r["year"]) == ("ercot", 2021) else r for r in self.rows]
        self.assertEqual(self.g.swing_words(moved, 7.0, 2025),
                         "ERCOT's price sat below a gas plant's fuel cost in 60 percent of hours in 2021, 33 in 2024 and 41 in 2025")

    def test_the_title_is_left(self):
        self.assertEqual(self.g.TITLE, "GAS SETS THE PRICE LESS OFTEN?")

    def test_the_stored_card_carries_it(self):
        import json
        with open(os.path.join(ROOT, "site", "data", "findings", "gas_sets_price.json"), encoding="utf-8") as f:
            c = json.load(f)
        self.assertEqual(c["subtitle"], SENTENCE)
        self.assertEqual(c["title"], "GAS SETS THE PRICE LESS OFTEN?")

    def test_the_published_copy_follows_and_no_em_dash(self):
        with open(self.g.SOURCE_PATH, encoding="utf-8") as f:
            source = f.read()
        with open(os.path.join(ROOT, "site", "public", "findings", "gas_sets_price.py"), encoding="utf-8") as f:
            self.assertEqual(f.read(), source)
        self.assertNotIn(chr(0x2014), source)
        self.assertNotIn("In ERCOT the share rose to", source.split('"""', 2)[2].split("def swing_words")[1].split("def card")[0].split('"""', 2)[2])


if __name__ == "__main__":
    unittest.main()
