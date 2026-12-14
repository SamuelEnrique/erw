"""Chain 910 (session 23012): the Research answer spot_price_years, written for the thirty's l04.

What WTI, Brent or Henry Hub averaged in each of the last whole years, and the largest change from one year to the next
(warehouse/analysis/research/q_spot_price_years.py). Pinned here: the pick for three wordings and for the questions it
must not answer (no table needed), and, on a small made-up table written into a temporary folder, the numbers, the
whole-year rule and the Python file that reprints them. No table of the warehouse, no network and no model is used:
RESEARCH_GENERAL is set to off for each test and put back after it.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_spot_price_years as mod  # noqa: E402
import q_spot_price  # noqa: E402

L04 = "What did Henry Hub average in each of the last five whole years, and what was the largest change from one year to the next?"
WORDINGS = [L04,
            "Henry Hub natural gas spot price by year for the past five years: what was each year's average, and the biggest move between two years running?",
            "Year by year, what was the average Henry Hub spot price in each of the last 5 whole years, and which change from one year to the next was largest?"]
HEADER = ["Energy Research Warehouse (ERW): Daily fuel spot prices: Henry Hub natural gas, WTI Cushing crude, Brent crude (a made-up copy for a test)",
          "Shape: series (docs/datastandard.md v0). Units: USD/MMBtu (Henry Hub), USD/bbl (WTI, Brent). freq P1D: ts_utc is the trading date at 00:00:00Z.",
          "Retrieved: 20261213T151620Z (UTC) by a test",
          "Source: eia:natural-gas/pri/fut (made up)"]
COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
# made-up prices: Henry Hub at one figure on the 5th and another on the 20th of every month, so each year's mean is known by eye
HENRY_HUB = {2019: (1.5, 2.5), 2020: (3.0, 5.0), 2021: (1.0, 1.0), 2022: (1.0, 2.0), 2023: (3.0, 4.0)}      # means 2.0, 4.0, 1.0, 1.5, 3.5


def write_table(folder):
    with open(os.path.join(folder, "eia_fuel_spot_prices.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in HEADER:
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")

        def row(entity, day, value, unit):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity": entity, "variable": "spot_price", "ts_utc": day + "T00:00:00Z", "value": str(value), "unit": unit, "freq": "P1D",
                      "source": "made-up", "retrieved_at": "2026-09-29T00:58:55Z"})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")
        for year, (a, b) in HENRY_HUB.items():
            for month in range(1, 13):
                row("eia:henry_hub", f"{year}-{month:02d}-05", a, "USD/MMBtu")
                row("eia:henry_hub", f"{year}-{month:02d}-20", b, "USD/MMBtu")
        row("eia:henry_hub", "2024-01-05", 9.0, "USD/MMBtu")      # 2023 is over; 2024 is in progress and in no answer
        for year in (2020, 2021, 2022, 2023):      # WTI: 2021 has no trading day in July, so it is not whole
            for month in range(1, 13):
                if (year, month) != (2021, 7):
                    row("eia:wti_cushing", f"{year}-{month:02d}-05", 50.0 + year - 2020, "USD/bbl")
        row("eia:wti_cushing", "2024-01-05", 60.0, "USD/bbl")


class SpotPriceYears(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def test_three_wordings_go_to_the_module(self):
        for q in WORDINGS + ["What did WTI average each year since 2019?"]:
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, "spot_price_years", q)

    def test_the_one_day_card_keeps_its_questions(self):
        for q in (q_spot_price.EXAMPLE, "What did Henry Hub average in 2025?", "What did WTI average over 2025 against 2024?",
                  "What was the spot price of Brent crude on 3 March 2025?", "What was the Henry Hub spot price in October 2026?",
                  "What was the spot price of propane at Mont Belvieu on the latest trading day held?"):
            m, _ = engine.pick(q)
            self.assertEqual(m.NAME, "spot_price_day", q)

    def test_a_forecast_real_terms_and_a_median_are_not_taken(self):
        m, why = engine.pick("What will Henry Hub average in each of the next five years?")
        self.assertIsNone(m)
        m, why = engine.pick(L04.replace("whole years,", "whole years in real terms,"))
        self.assertIsNone(m)
        self.assertEqual(why[0], "measure")
        m, why = engine.pick("What was the median Henry Hub spot price in each of the last five whole years?")
        self.assertTrue(m is None or m.NAME != "spot_price_years")

    def test_the_question_is_read_or_refused_by_name(self):
        self.assertEqual(mod.read_question(L04), ("eia:henry_hub", ("last", 5)))
        self.assertEqual(mod.read_question("What did Brent average in each of the past 10 calendar years?"), ("eia:brent", ("last", 10)))
        self.assertEqual(mod.read_question("What did West Texas Intermediate average each year since 2019?"), ("eia:wti_cushing", ("since", 2019)))
        self.assertEqual(mod.read_question("What did Henry Hub average by year from 2015 to 2020?"), ("eia:henry_hub", ("span", 2015, 2020)))
        self.assertEqual(mod.read_question("What did crude average at spot, year by year?"), ("eia:wti_cushing", ("default", 5)))
        for q, word in (("What did propane at Mont Belvieu average in each of the last five whole years?", "propane"),
                        ("What did Henry Hub average in each of the last twelve whole years?", "two to ten"),
                        ("What did Henry Hub average in each of the last 15 years?", "two to ten"),
                        ("What did Henry Hub and WTI average in each of the last five whole years?", "more than one spot price"),
                        ("What did Henry Hub average each year in 2021?", "without a span"),
                        ("What did Henry Hub average each year since 2019, in the last three years?", "more than one way")):
            with self.assertRaises(mod.NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)

    def test_the_numbers_on_a_made_up_table_and_the_python_file(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            card = engine.answer(L04, in_dir=d, out_dir=os.path.join(d, "out"), checks=True, log=lambda *_: None)
            self.assertEqual(card["id"], "spot_price_years", card.get("refusal"))
            n = card["numbers"]
            self.assertEqual((n["years"], n["first_year"], n["last_year"]), (5, 2019, 2023))      # 2024 is in progress: not in it
            for year, mean in ((2019, 2.0), (2020, 4.0), (2021, 1.0), (2022, 1.5), (2023, 3.5)):
                self.assertAlmostEqual(n[f"mean_{year}"], mean, places=9)
                self.assertEqual(n[f"days_{year}"], 24)
            self.assertEqual((n["largest_change_from"], n["largest_change_to"]), (2020, 2021))      # the largest in dollars: 4.0 to 1.0
            self.assertAlmostEqual(n["largest_change_usd"], -3.0)
            self.assertAlmostEqual(n["largest_change_pct"], -75.0)
            self.assertEqual((n["largest_pct_from"], n["largest_pct_to"]), (2022, 2023))      # the largest in percent is another pair: 1.5 to 3.5
            self.assertAlmostEqual(n["largest_pct_change_pct"], 133.333333, places=5)
            self.assertAlmostEqual(n["largest_pct_change_usd"], 2.0)
            self.assertEqual((n["highest_year"], n["lowest_year"]), (2020, 2021))
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
            printed = {x["key"] for x in card["reproduced"]["python"]}
            self.assertFalse({k for k, v in n.items() if isinstance(v, (int, float))} - printed)
            self.assertIn("a fall of USD 3.00 (75.0%) from 2020 to 2021", card["subtitle"])
            self.assertIn("In percent the largest change was another", card["why"])
            self.assertIn("2024 is not over in the table", card["why"])
            self.assertEqual(len(card["callouts"]), 2)
            self.assertEqual(card["chart"]["x"], ["2019", "2020", "2021", "2022", "2023"])
            self.assertEqual(card["table_lines"][0]["read"], "2026-09-29")
            self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_a_year_is_whole_or_it_is_not_in_the_answer(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            rows, meta = mod.compute(d, "What did Henry Hub average each year since 2022?")
            n = mod.numbers(rows)
            self.assertEqual((n["first_year"], n["last_year"], n["years"]), (2022, 2023, 2))
            self.assertAlmostEqual(n["largest_change_usd"], 2.0)
            rows, meta = mod.compute(d, "What did WTI average in each of the last two whole years?")
            self.assertEqual(sorted({r["year"] for r in rows}), [2022, 2023])
            for q, word in (("What did WTI average in each of the last three whole years?", "11 of its twelve months"),      # 2021 lacks July
                            ("What did WTI average each year since 2020?", "11 of its twelve months"),
                            ("What did Henry Hub average in each of the last six whole years?", "2018 is not held"),
                            ("What did Henry Hub average each year since 2023?", "no two whole years"),
                            ("What did Henry Hub average by year from 2022 to 2024?", "2024 is not over"),
                            ("What did Brent average in each of the last five whole years?", "no rows")):
                with self.assertRaises(mod.NoData) as e:
                    mod.compute(d, q)
                self.assertIn(word, str(e.exception), q)

    def test_the_do_file_keeps_the_owner_s_rules(self):
        text = mod.stata(9)
        self.assertNotIn("///", text)
        self.assertIn("destring year usd, replace force", text)
        self.assertIn("varnames(10) rowrange(11)", text)


if __name__ == "__main__":
    unittest.main()
