"""Chain 910 (session 23011): the Research answer battery_month_revenue (the thirty's l01).

What a modeled battery earned per MW in each of the last twelve whole months, from the ERW's battery revenue model
(battery_stack_monthly). Pinned here: the pick for three wordings and for the questions it must not take (no table
needed), what the question's words are read as, and, on a small made-up table written into a temporary folder, the
numbers, the whole-month rule and the Python file reprinting every number. No test reads a warehouse table, the network
or the live database. RESEARCH_GENERAL is set to off around each test and put back after it."""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_month_revenue as mod  # noqa: E402
from research_common import NoData  # noqa: E402

WORDINGS = ["What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months, and how far was the lowest month below the highest?",
            "Month by month over the past twelve months, what revenue per MW did a two-hour battery make in Texas, and what was the gap between the top and the bottom month?",
            "ERCOT 2-hour battery revenue by month for the last 12 months: which month was highest, which lowest, and the difference per MW?"]
HEADER = ["MADE-UP ROWS FOR A TEST (tests/test_session23011_research_battery_month_revenue.py): no figure here is a real one",
          "Energy Research Warehouse (ERW): the battery revenue stack, energy and ancillary services co-optimized, per MW, by market, hub, duration (2, 4, 8 hours), strategy and local month (derived, session 67)",
          "Shape: series (docs/datastandard.md v0), partition column market; freq P1M, ts_utc the first day of the market's local month at 00:00:00Z.",
          "Retrieved: 20261213T154720Z (UTC) by warehouse/derived/battery_stack.py",
          "Source: erw:battery_stack ERW derived table, the battery revenue stack (docs/methods/battery_stack.md)",
          "License: public."]
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage,x_strategy,x_duration_hours,x_metric"
DAYS = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
# fourteen made-up months for ERCOT, perfect foresight, 2 hours: January 2025 to February 2026; February 2026 lacks a day
ERCOT = {"2025-01": 900.0, "2025-02": 1000.0, "2025-03": 1100.5, "2025-04": 250.25, "2025-05": 1300.0, "2025-06": 1400.0, "2025-07": 9999.5,
         "2025-08": 1600.0, "2025-09": 1700.0, "2025-10": 1800.0, "2025-11": 1900.0, "2025-12": 2000.0, "2026-01": 2100.0, "2026-02": 50.0}


def month_rows(entity, market, strat, dur, month, total, held=None, read="2026-12-01T00:00:00Z"):
    y, m = int(month[:4]), int(month[5:7])
    held = DAYS[m] if held is None else held
    out = []
    for metric, value, unit in (("revenue_total_usd_per_mw", total, "USD/MW"), ("revenue_energy_usd_per_mw", round(total * 0.6, 4), "USD/MW"),
                                ("revenue_ancillary_usd_per_mw", round(total * 0.4, 4), "USD/MW"), ("days_held", float(held), "count"),
                                ("days_in_month", float(DAYS[m]), "count")):
        out.append(f"{entity},{strat}_{dur}h_{metric},{y:04d}-{m:02d}-01T00:00:00Z,{value},{unit},P1M,US,{market},{entity.split(':')[1]},test:made_up,,"
                   f"{read},,{strat},{dur},{metric}")
    return out


def write_table(folder, short_inside=False):
    lines = []
    for month, total in ERCOT.items():
        held = 27 if month == "2026-02" else (29 if short_inside and month == "2025-06" else None)
        lines += month_rows("ercot:HB_HUBAVG", "ercot", "foresight", 2, month, total, held, read="2026-12-0%dT00:00:00Z" % (2 if month == "2025-07" else 1))
        lines += month_rows("ercot:HB_HUBAVG", "ercot", "dayahead", 2, month, total + 7.0)      # another strategy: not read unless asked
        lines += month_rows("ercot:HB_HUBAVG", "ercot", "foresight", 4, month, total * 2)       # another duration: not read unless asked
        lines += month_rows("caiso:TH_SP15_GEN-APND", "caiso", "foresight", 2, month, total + 1.0)
        lines += month_rows("nyiso:MADE_UP", "nyiso", "foresight", 2, month, 777777.0)          # an entity the answer must never read
    with open(os.path.join(folder, "battery_stack_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        for h in HEADER:
            f.write("# " + h + "\n")
        f.write(COLS + "\n" + "\n".join(lines) + "\n")


class General(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)


class ThePick(General):
    def test_three_wordings_go_to_the_module(self):
        for q in WORDINGS + [mod.EXAMPLE]:
            got, _ = engine.pick(q)
            self.assertIsNotNone(got, q)
            self.assertEqual(got.NAME, "battery_month_revenue", q)

    def test_questions_it_must_not_take(self):
        for q, kind in (("What did a 2-hour battery in New York earn per MW in each of the last twelve months?", "held"),
                        ("What did a 2-hour battery in New England earn per MW in each of the last twelve months?", "held"),
                        ("What did a 2-hour battery in MISO earn per MW in each of the last twelve months?", "held"),
                        # session 23063: "in each month of 2021" is the year answer's now (q_battery_year_revenue, its twelve months); taken
                        # out of this list, and the year answer's pick is pinned in that session's test
                        ("What did a 2-hour battery in SPP earn per MW in each of the last twelve months?", "none"),
                        ("What profit did a 2-hour battery in ERCOT make in each of the last twelve months?", "none"),
                        ("What did ERCOT's battery fleet earn in each of the last twelve months?", "none"),
                        ("What did a 4-hour battery in ERCOT earn last year?", "measure")):
            got, why = engine.pick(q)
            self.assertIsNone(got, q)
            self.assertEqual(why[0], kind, q)

    def test_earlier_answers_keep_their_questions(self):
        for q, name in (("In which hours of the year does a 2 hour battery in Texas earn half of its revenue?", "battery_half_revenue_texas"),
                        ("How many hours give a two-hour ERCOT battery half its yearly revenue?", "battery_half_revenue_texas"),
                        ("What was the highest hourly battery discharge in ERCOT in August 2026, in MW?", "ercot_battery_month")):
            got, _ = engine.pick(q)
            self.assertIsNotNone(got, q)
            self.assertEqual(got.NAME, name, q)
        for q in ("What did a 2-hour battery earn per MW in ERCOT in 2025?", "What did a 2-hour battery in ERCOT earn from ancillary services in each of the last twelve months?"):
            got, _ = engine.pick(q)
            self.assertTrue(got is None or got.NAME != "battery_month_revenue", q)


class TheQuestion(General):
    def test_grid_duration_strategy_and_months_are_read(self):
        self.assertEqual(mod.read_question(WORDINGS[0])[:4], ("ercot", 2, "foresight", 12))
        self.assertEqual(mod.read_question(WORDINGS[1])[:4], ("ercot", 2, "foresight", 12))
        self.assertEqual(mod.read_question("What did a 4-hour battery in CAISO earn on the day-ahead schedule in each of the last six months?")[:4],
                         ("caiso", 4, "dayahead", 6))
        self.assertEqual(mod.read_question("What did an eight-hour battery in California earn with perfect foresight in each of the last 24 months?")[:4],
                         ("caiso", 8, "foresight", 24))
        grid, dur, strat, months, unsaid = mod.read_question("What did a battery in Texas earn in each of the last twelve months?")
        self.assertEqual((grid, dur, strat, months), ("ercot", 2, "foresight", 12))
        self.assertEqual(len(unsaid), 2)      # the duration and the strategy were not named, and the card says so

    def test_what_it_does_not_give_is_refused_by_name(self):
        for q, word in (("What did a 6-hour battery in ERCOT earn per MW in each of the last twelve months?", "6-hour battery is not modeled"),
                        ("What did a 2-hour battery in ERCOT earn per kW in each of the last twelve months?", "USD per MW"),
                        ("What did a 2-hour battery in ERCOT and in CAISO earn per MW in each of the last twelve months?", "more than one grid"),
                        ("What did a 2-hour and a 4-hour battery in ERCOT earn per MW in each of the last twelve months?", "more than one duration"),
                        ("What did a 2-hour battery in ERCOT earn per MW last month?", "one month alone"),
                        ("What did a 2-hour battery in ERCOT earn per MW in each of the last twenty months?", "not a count of months"),
                        ("What did a 2-hour battery in ERCOT earn per MW in each month so far this year?", "whole months in a row"),
                        ("What did a 2-hour battery in ERCOT earn with perfect foresight and on the day-ahead schedule in each of the last twelve months?",
                         "more than one strategy")):
            with self.assertRaises(NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)


class OnAMadeUpTable(General):
    def test_the_twelve_whole_months_their_numbers_and_the_python_file(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer(WORDINGS[0], in_dir=d, out_dir=out, checks=True, log=lambda *_: None)
            self.assertEqual(card["id"], "battery_month_revenue", card.get("refusal"))
            n = card["numbers"]
            # February 2026 lacks a day, so the latest whole month is January 2026 and the twelve are February 2025 to January 2026
            self.assertEqual((n["months"], n["first_month"], n["last_month"]), (12, "2025-02", "2026-01"))
            self.assertEqual((n["high_month"], n["high_usd_per_mw"]), ("2025-07", 9999.5))
            self.assertEqual((n["low_month"], n["low_usd_per_mw"]), ("2025-04", 250.25))
            self.assertEqual(n["gap_usd_per_mw"], 9749.25)
            self.assertAlmostEqual(n["low_below_high_pct"], 9749.25 / 9999.5 * 100, places=5)
            want = [v for k, v in ERCOT.items() if "2025-02" <= k <= "2026-01"]
            self.assertAlmostEqual(n["sum_usd_per_mw"], sum(want), places=3)
            self.assertEqual(n["usd_per_mw_2025-03"], 1100.5)
            self.assertNotIn("usd_per_mw_2025-01", n)
            self.assertNotIn("usd_per_mw_2026-02", n)
            rep = card["reproduced"]
            self.assertTrue(rep["python_all_matched"], rep)
            printed = {p["key"] for p in rep["python"]}
            self.assertEqual(printed, {k for k, v in n.items() if v is not None})      # the Python file reprints every number
            # the card's words: modeled, the strategy by name, the month left out, the read day of the rows, no lean
            self.assertIn("modeled", card["subtitle"].lower())
            self.assertIn("perfect foresight", card["subtitle"])
            self.assertEqual(card["subtitle"].count("USD"), 3)
            self.assertIn("Modeled, not measured", card["why"])
            self.assertIn("February 2026 is held for 27 of its 28 days", card["why"])
            self.assertIn("read 2026-12-02", card["source_line"])
            self.assertIn("ERCOT", card["source_line"])
            self.assertNotIn("CAISO", card["source_line"])
            for word in ("should", "best", "savings", "avoided", "better"):
                self.assertNotIn(word, (card["subtitle"] + card["why"]).lower())
            self.assertNotIn("777777", card["csv_text"])
            self.assertNotIn("nyiso", card["csv_text"].lower())
            self.assertEqual(card["rows_count"], 12)

    def test_three_wordings_give_the_same_numbers(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            got = []
            for q in WORDINGS:
                rows, _ = mod.compute(d, question=q)
                got.append(mod.numbers(rows))
            self.assertEqual(got[0], got[1])
            self.assertEqual(got[0], got[2])

    def test_duration_strategy_and_grid_change_the_rows_read(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            rows, meta = mod.compute(d, question="What did a 4-hour battery in ERCOT earn per MW in each of the last twelve months?")
            self.assertEqual(mod.numbers(rows)["high_usd_per_mw"], 19999.0)
            rows, meta = mod.compute(d, question="What did a 2-hour battery in ERCOT earn per MW on the day-ahead schedule in each of the last twelve months?")
            self.assertEqual(mod.numbers(rows)["high_usd_per_mw"], 10006.5)
            self.assertIn("day-ahead schedule", mod.card(rows, meta, mod.numbers(rows))["subtitle"])
            rows, meta = mod.compute(d, question="What did a 2-hour battery in CAISO earn per MW in each of the last three months?")
            n = mod.numbers(rows)
            self.assertEqual((n["months"], n["first_month"], n["last_month"], n["high_usd_per_mw"]), (3, "2025-12", "2026-02", 2101.0))

    def test_a_month_that_is_not_whole_inside_the_twelve_is_refused_not_filled(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d, short_inside=True)
            with self.assertRaises(NoData) as e:
                mod.compute(d, question=WORDINGS[0])
            self.assertIn("June 2025 is held for 29 of its 30 days", str(e.exception))
            card = engine.answer(WORDINGS[0], in_dir=d, out_dir=None, log=lambda *_: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn("June 2025", card["refusal"])

    def test_more_months_than_are_held_whole_are_refused(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            with self.assertRaises(NoData) as e:
                mod.compute(d, question="What did a 2-hour battery in ERCOT earn per MW in each of the last 24 months?")
            self.assertIn("is held for 0 of its", str(e.exception))


class TheFile(unittest.TestCase):
    def test_no_forbidden_dash_and_a_do_file_to_the_rules(self):
        with open(mod.SOURCE_PATH, encoding="utf-8") as f:
            src = f.read()
        self.assertNotIn(chr(0x2014), src)
        do = mod.stata(5)
        self.assertNotIn("///", do)
        self.assertIn("replace force", do)
        self.assertIn("varnames(6) rowrange(7)", do)


if __name__ == "__main__":
    unittest.main()
