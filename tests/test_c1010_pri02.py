"""Chain 1010, item PRI-02 (the words part): California's spark spreads say they are before the carbon allowance.

Energy Research Warehouse (ERW). The price board's spark spread is the hub's day-ahead mean less 7.0 MMBtu/MWh times
Henry Hub, for every grid. A gas plant in California also buys an allowance for the CO2 it emits, and the three CAISO
rows took nothing off for it. The owner's list (chain 1010, PRI-02): rename the three California rows "spark spread
before the carbon allowance, indicative" and say the allowance is about 12 USD per MWh; the same words in the page's
decision and in the method note. Its test: a spark of 42.5398 and 2.70 with an allowance of 32.88 gives 11.4275.

  1. the arithmetic, in the builder's own functions: an allowance of 32.88 USD per tonne is 12.2123 USD per MWh at
     0.05306 tonnes of CO2 per MMBtu and 7.0 MMBtu/MWh; a hub at 42.5398 with gas at 2.70 leaves 11.4275 after it;
  2. the rows the builder makes from made-up prices (used only to test the labels, written nowhere): the three
     California rows carry the new label and the allowance's sentence with its figure, no other grid's row does, and
     with no auction table the sentence carries no figure;
  3. the decision on the page and the method note carry the same words;
  4. where the auction table is on the machine (warehouse/output, or the folder ERW_TABLES_DIR names): the "about 12"
     of the decision is the newest current auction's price times 0.05306 times 7.0, to the whole dollar, and the price
     and month written beside it are the table's.

The second row the list asks for (the spread after the allowance, day by day) is the builder part: it needs the board
built again and is not made here. spark_after_allowance is the function it will use.

    python -m unittest tests.test_c1010_pri02 -v
"""

import datetime as dt
import os
import re
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
AUCTIONS = os.path.join(TABLES, "carb_auction_allowance_prices.csv")
EM = chr(0x2014)
LABEL = "spark spread before the carbon allowance, indicative"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheArithmetic(unittest.TestCase):
    def test_the_lists_own_case(self):
        import board_page as bp
        self.assertEqual(bp.CO2_PER_MMBTU, 0.05306)
        self.assertEqual(bp.HEAT_RATE, 7.0)
        self.assertEqual(round(bp.allowance_per_mwh(32.88), 4), 12.2123)
        self.assertEqual(round(bp.spark_after_allowance(42.5398, 2.70, 32.88), 4), 11.4275)
        self.assertEqual(round(bp.spark_after_allowance(42.5398, 2.70, 0.0), 4), round(42.5398 - 7.0 * 2.70, 4))

    def test_the_newest_auction_at_or_before_a_day(self):
        import board_page as bp
        a = {dt.date(2026, 8, 1): 32.48, dt.date(2026, 11, 1): 32.88}
        self.assertEqual(bp.allowance_on(dt.date(2026, 12, 25), a), (dt.date(2026, 11, 1), 32.88))
        self.assertEqual(bp.allowance_on(dt.date(2026, 11, 1), a), (dt.date(2026, 11, 1), 32.88))
        self.assertEqual(bp.allowance_on(dt.date(2026, 10, 31), a), (dt.date(2026, 8, 1), 32.48))
        self.assertIsNone(bp.allowance_on(dt.date(2026, 7, 31), a))
        self.assertIsNone(bp.allowance_on(dt.date(2026, 12, 25), {}))


class TheWordsOfARow(unittest.TestCase):
    def test_california_and_no_other_grid(self):
        import board_page as bp
        self.assertEqual(bp.spark_at("caiso"), LABEL)
        for iso in ("ercot", "nyiso", "isone", "spp"):
            self.assertEqual(bp.spark_at(iso), "spark spread, indicative", iso)
        a = {dt.date(2026, 8, 1): 32.48, dt.date(2026, 11, 1): 32.88}
        f = bp.spark_formula("caiso", a)
        self.assertTrue(f.startswith(bp.FORMULAS["spark"]), f)
        self.assertIn("Before the carbon allowance: a gas plant in California also buys an allowance for the CO2 it emits, "
                      "about 12 USD per MWh at this heat rate", f)
        self.assertIn("32.88 USD per tonne", f)
        self.assertIn("current auction of November 2026, x 0.05306 tonnes of CO2 per MMBtu x 7 MMBtu/MWh)", f)
        self.assertIn("This row does not take it off.", f)
        for iso in ("ercot", "nyiso", "isone", "spp"):
            self.assertEqual(bp.spark_formula(iso, a), bp.FORMULAS["spark"], iso)

    def test_with_no_auction_held_the_sentence_has_no_figure(self):
        import board_page as bp
        f = bp.spark_formula("caiso", {})
        self.assertIn("a gas plant in California also buys an allowance for the CO2 it emits. This row does not take it off.", f)
        self.assertNotRegex(f[len(bp.FORMULAS["spark"]):].replace("CO2", ""), r"\d")

    def test_the_builder_uses_them_on_both_kinds_of_row(self):
        b = src("warehouse", "derived", "board_page.py")
        self.assertEqual(b.count('at="spark spread, indicative"'), 0)
        self.assertEqual(b.count("at=spark_at(iso)"), 2)
        # chain 1010, PRI-15: the two calls also pass what ERCOT's rows would have read on Texas's gas (`texas`)
        self.assertEqual(b.count("formula=spark_formula(iso, auctions, texas)"), 2)


class TheDecisionAndTheNote(unittest.TestCase):
    SAID = ("California's three rows are labelled \\\"before the carbon allowance\\\": a gas plant there also buys an allowance for the "
            "CO2 it emits, about 12 USD per MWh at this heat rate")

    def test_the_decision(self):
        d = src("site", "lib", "decisions.ts")
        self.assertIn(self.SAID, d)
        self.assertIn("which the rows do not take off", d)

    def test_the_note(self):
        n = src("docs", "methods", "price_board.md")
        self.assertIn(self.SAID.replace('\\"', '"'), n)
        self.assertIn("spark spread before the carbon allowance, indicative", n)

    def test_no_em_dash(self):
        for p in (("warehouse", "derived", "board_page.py"), ("site", "lib", "decisions.ts"), ("docs", "methods", "price_board.md"),
                  ("tests", "test_c1010_pri02.py")):
            self.assertNotIn(EM, src(*p), "/".join(p))


@unittest.skipUnless(os.path.exists(AUCTIONS), "carb_auction_allowance_prices is not on this machine")
class OnTheAuctionTable(unittest.TestCase):
    def test_about_12_is_the_tables(self):
        import board_page as bp
        rows = []
        with open(AUCTIONS, encoding="utf-8") as f:
            for line in f:
                p = line.split(",")
                if len(p) > 3 and p[0] == "carb:current_auction" and p[1] == "settlement_price":
                    rows.append((p[2][:10], float(p[3])))
        day, price = max(rows)
        d = src("site", "lib", "decisions.ts")
        m = re.search(r"about (\d+) USD per MWh at this heat rate \(([\d.]+) USD per tonne at the California Air Resources Board's current auction of (\w+ \d{4})", d)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1), f"{bp.allowance_per_mwh(price):.0f}")
        self.assertEqual(float(m.group(2)), price)
        self.assertEqual(m.group(3), dt.date.fromisoformat(day).strftime("%B %Y"))


if __name__ == "__main__":
    unittest.main()
