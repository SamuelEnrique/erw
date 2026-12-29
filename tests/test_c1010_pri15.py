"""Chain 1010, Part 2, the price board (/board): two sentences, one test class each (PRI-15, TAX-16).

Energy Research Warehouse (ERW).

  PRI-15  Every spark spread is priced on Henry Hub, in Louisiana. On EIA's cost of the gas Texas power plants bought,
          ERCOT's rows would have read about the same in 2023 and 2024 and higher since. The sentence stands in the
          board's decision "spark" (site/lib/decisions.ts), in the method note's own copy of that decision and beside
          its line on Henry Hub (docs/methods/price_board.md), and the builder writes it into the hover of ERCOT's
          spark rows from the two tables (warehouse/derived/board_page.py; the committed board file was built before
          this, so the hover needs a rebuild). The figures are the builder's own arithmetic, tested here on a made-up
          case, and compared with the ERW's tables wherever those are held.
  TAX-16  The cracks are gross: a refiner also pays for renewable fuel credits on gasoline and diesel and none on jet
          fuel. In the oil spreads group (its head when closed, a line when open) and in the decision "cracks". The
          cost a barrel is a slot that holds no figure until a person gives it with its link.

    python -m unittest tests.test_c1010_pri15 -v
"""

import csv
import datetime as dt
import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
EM = chr(0x2014)
TEXAS = ("On EIA's cost of gas to Texas power plants the ERCOT rows would have read about the same in 2023 and 2024, USD 3 higher in 2025 "
         "and USD 4.7 higher in the twelve months to October 2026.")
GROSS = "These cracks are gross. A refiner also pays for renewable fuel credits on gasoline and diesel, and none on jet fuel."


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def decision(key):
    """The text of a decision of the board's list, as the file holds it (its escapes undone)."""
    s = src("site", "lib", "decisions.ts").split("export const BOARD_DECISIONS")[1].split("export const PRICES_DECISIONS")[0]
    m = re.search(r'\{ key: "' + re.escape(key) + r'",.*?\n    text: "((?:[^"\\]|\\.)*)"', s, re.S)
    return m.group(1).replace('\\"', '"')


def made_up():
    """Henry Hub by trading day and a state's cost by month: 2023 level, 2024 the state 0.1 dearer, 2025 0.5 cheaper,
    January to June 2026 1.0 cheaper."""
    henry, state = {}, {}
    for y, m in [(y, m) for y in (2023, 2024, 2025) for m in range(1, 13)] + [(2026, m) for m in range(1, 7)]:
        for d in (3, 10, 17):
            henry[dt.date(y, m, d)] = 3.0
        state[dt.date(y, m, 1)] = 3.0 - {2023: 0.0, 2024: -0.1, 2025: 0.5, 2026: 1.0}[y]
    return henry, state


class Pri15TexasGas(unittest.TestCase):
    def test_the_arithmetic_on_a_made_up_case(self):
        import board_page as bp
        g = bp.texas_gas_gap(*made_up())
        self.assertEqual([(p["label"], round(p["gap"], 4)) for p in g], [("2023", 0.0), ("2024", -0.7), ("2025", 3.5), ("the twelve months to June 2026", 5.25)])
        self.assertEqual(bp.texas_gas_words(g), "On EIA's cost of gas to Texas power plants the ERCOT rows would have read about the same in 2023, USD 0.7 lower in 2024, "
                                                 "USD 3.5 higher in 2025 and USD 5.2 higher in the twelve months to June 2026.")

    def test_a_year_with_a_month_missing_is_not_said(self):
        import board_page as bp
        henry, state = made_up()
        del state[dt.date(2024, 5, 1)]
        self.assertNotIn("2024", [p["label"] for p in bp.texas_gas_gap(henry, state)])
        self.assertIsNone(bp.texas_gas_words(bp.texas_gas_gap({}, {})))

    def test_the_hover_of_ercots_rows_and_no_other_grids(self):
        import board_page as bp
        words = bp.texas_gas_words(bp.texas_gas_gap(*made_up()))
        f = bp.spark_formula("ercot", {}, words)
        self.assertTrue(f.startswith(bp.FORMULAS["spark"]) and f.endswith(words), f)
        for iso in ("nyiso", "isone", "spp"):
            self.assertEqual(bp.spark_formula(iso, {}, words), bp.FORMULAS["spark"], iso)
        self.assertNotIn("Texas", bp.spark_formula("caiso", {}, words))
        self.assertEqual(bp.spark_formula("ercot", {}, None), bp.FORMULAS["spark"])
        b = src("warehouse", "derived", "board_page.py")
        self.assertEqual(b.count("formula=spark_formula(iso, auctions, texas)"), 2)
        self.assertNotIn("USD 3 higher", b)
        self.assertNotIn(EM, b)

    def test_the_decision_and_the_note_say_it(self):
        self.assertTrue(decision("spark").endswith(" " + TEXAS), decision("spark")[-300:])
        note = src("docs", "methods", "price_board.md")
        self.assertEqual(note.count(TEXAS), 2, "once beside the line on Henry Hub, once in the note's copy of the decision")
        line = [x for x in note.split("\n") if x.startswith("- **The gas of every spark spread is Henry Hub**")]
        self.assertEqual(len(line), 1)
        self.assertIn(TEXAS, line[0])
        self.assertIn("eia_power_plant_fuel_costs", line[0])

    def test_the_decision_is_drawn_on_the_board(self):
        html = drawn()["decisions"]
        self.assertIn(TEXAS, text(html))

    def test_the_sentence_is_the_tables(self):
        hh, cost = os.path.join(TABLES, "eia_fuel_spot_prices.csv"), os.path.join(TABLES, "eia_power_plant_fuel_costs.csv")
        if not (os.path.exists(hh) and os.path.exists(cost)):
            self.skipTest("the two tables are not on this machine")
        import board_page as bp
        henry, state = {}, {}
        with open(hh, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(line for line in f if not line.startswith("#")):
                if r["entity"] == "eia:henry_hub" and r["ts_utc"][:7] <= "2026-10":
                    henry[dt.date.fromisoformat(r["ts_utc"][:10])] = float(r["value"])
        with open(cost, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(line for line in f if not line.startswith("#")):
                if r["entity"] == "eia:plant_fuel_cost:TX:NG" and r["variable"] == "cost_per_mmbtu" and r["ts_utc"][:7] <= "2026-10":
                    state[dt.date.fromisoformat(r["ts_utc"][:10])] = float(r["value"])
        g = {p["label"]: p["gap"] for p in bp.texas_gas_gap(henry, state)}
        # the sentence's four figures, to the tenth it prints (EIA revises a month's cost now and then: 0.15 of room)
        self.assertLess(abs(g["2023"]), 0.5)
        self.assertLess(abs(g["2024"]), 0.5)
        self.assertAlmostEqual(g["2025"], 3.0, delta=0.15)
        self.assertAlmostEqual(g["the twelve months to October 2026"], 4.7, delta=0.15)


def text(html):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html)))


_DRAWN = {}


def drawn():
    if _DRAWN:
        return _DRAWN
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "out.json")
        try:
            # the board's view on the committed file, cut to its first group and the oil spreads, and the board's decisions
            r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-board-draw.mjs", out, "oilspreads"],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError((r.stdout + r.stderr)[-1500:])
        with open(out, encoding="utf-8") as f:
            got = json.load(f)
    for k, v in got.items():
        if isinstance(v, dict):
            raise AssertionError(f"{k}: {v['error']}")
    _DRAWN.update(got)
    return _DRAWN


class Tax16GrossCracks(unittest.TestCase):
    def test_the_decision_and_the_notes_copy(self):
        self.assertTrue(decision("cracks").endswith(" " + GROSS), decision("cracks"))
        self.assertIn(GROSS, src("docs", "methods", "price_board.md"))
        self.assertIn(GROSS, text(drawn()["decisions"]))

    def test_the_group_says_it_closed_and_open(self):
        html = drawn()["board"]
        m = re.search(r'<section id="oilspreads".*?</section>', html, re.S)
        self.assertIsNotNone(m, "the oil spreads group is not drawn")
        sec = m.group(0)
        summary = re.search(r"<summary.*?</summary>", sec, re.S).group(0)
        self.assertIn("gross, before renewable fuel credits", text(summary), "the head a reader sees with the group closed")
        body = sec.split("</summary>", 1)[1]
        self.assertIn(GROSS, text(body))
        self.assertLess(text(body).find(GROSS), text(body).find("3-2-1 crack spread"), "the line stands above the group's rows")
        # no other group says it
        self.assertEqual(text(html).count("These cracks are gross."), 1)

    def test_the_cost_a_barrel_is_a_slot_with_no_figure(self):
        lib = src("site", "lib", "board.ts")
        self.assertRegex(lib, r"export const CRACKS_CREDIT_COST: CreditCost \| null = null;")
        self.assertNotIn("15.5", lib)
        self.assertNotIn("15.5", src("site", "components", "board", "BoardView.tsx"))
        self.assertNotIn("15.5", decision("cracks"))
        self.assertNotIn("a barrel.", text(re.search(r'<section id="oilspreads".*?</section>', drawn()["board"], re.S).group(0)).split(GROSS)[1][:40])


if __name__ == "__main__":
    unittest.main()
