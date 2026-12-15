"""Chain 910 (session 23011): the Research answer ercot_as_price_year (the thirty's l05).

What an ERCOT reserve product cleared at on average in the day-ahead market in one year against another, from the daily
roll-up of ERCOT's hourly prices (ercot_as_prices_daily). Pinned here: the pick for three wordings and for the questions
it must not take (no table needed), what the question's words are read as, and, on a small made-up table written into a
temporary folder, the numbers, the whole-year rule and the Python file reprinting every number. No test reads a warehouse
table, the network or the live database. RESEARCH_GENERAL is set to off around each test and put back after it."""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_ercot_as_price_year as mod  # noqa: E402
from research_common import NoData  # noqa: E402

WORDINGS = ["What did regulation up pay on average in ERCOT in 2025 against 2024, in dollars per MW per hour?",
            "ERCOT regulation up clearing price: the 2025 average against the 2024 average, in USD per MW per hour?",
            "What was the average day-ahead price of Regulation Up in Texas in 2024 and in 2025?"]
HEADER = ["MADE-UP ROWS FOR A TEST (tests/test_session23011_research_ercot_as_price_year.py): no figure here is a real one",
          "Energy Research Warehouse (ERW): ERCOT reserve (ancillary service) prices by day, day-ahead market clearing prices for capacity (derived)",
          "Shape: series (docs/datastandard.md v0). Derived by the ERW from the table named below; method docs/methods/ercot_as_prices_rollup.md. "
          "Units: USD/MW-hour (US dollars per MW of capacity held for one hour); the counts of hours are unit count.",
          "Retrieved: 20261030T150450Z (UTC) by warehouse/derived/ercot_as_prices_rollup.py",
          "Source: erw:ercot_as_prices_rollup ERW derived daily and monthly summary of ERCOT reserve prices (docs/methods/ercot_as_prices_rollup.md)",
          "Derived from: ercot_as_prices",
          "License: public. Derived from public ERCOT reports (ercot:NP4-181-ER, ercot:NP4-188-CD)."]
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage"


def day_rows(product, day, mean, hours=24, in_day=24, read="2026-11-01T00:00:00Z"):
    return [f"ercot:{product},{var},{day}T00:00:00Z,{val},{unit},P1D,US-TX,ercot_dam,{product},test:made_up,,{read}," for var, val, unit in (
        ("mcpc_dam_mean", mean, "USD/MW-hour"), ("mcpc_dam_min", 0.0, "USD/MW-hour"), ("mcpc_dam_max", mean * 3, "USD/MW-hour"),
        ("mcpc_dam_hours", float(hours), "count"), ("mcpc_dam_hours_in_day", float(in_day), "count"))]


def write_table(folder, short_day=False):
    """Made-up Regulation Up: every day of 2024 at 2.0 but 1 January at 368.0; every day of 2025 at 4.0 but two clock-change
    days of 23 and 25 hours; 2026 to 19 July only. Made-up ECRS: 2025 whole at 1.5, 2024 from 10 June. RRS: a few days."""
    lines, d = [], dt.date(2024, 1, 1)
    while d <= dt.date(2026, 7, 19):
        day = d.isoformat()
        if d.year == 2024:
            lines += day_rows("REGUP", day, 368.0 if day == "2024-01-01" else 2.0, read="2026-11-0%dT00:00:00Z" % (3 if day == "2024-07-04" else 1))
        elif d.year == 2025:
            hours = 23 if day == "2025-03-09" else 25 if day == "2025-11-02" else 24
            lines += day_rows("REGUP", day, 4.0, hours=20 if short_day and day == "2025-08-08" else hours, in_day=hours)
        else:
            lines += day_rows("REGUP", day, 9.0)
        if d.year == 2025 or (d.year == 2024 and d >= dt.date(2024, 6, 10)):
            lines += day_rows("ECRS", day, 1.5 if d.year == 2025 else 6.5)
        if d.year == 2025 and d.month == 1:
            lines += day_rows("RRS", day, 123456.0)
        d += dt.timedelta(days=1)
    with open(os.path.join(folder, "ercot_as_prices_daily.csv"), "w", encoding="utf-8", newline="\n") as f:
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
        for q in WORDINGS + [mod.EXAMPLE, "What did ECRS pay on average in ERCOT in 2025 against 2024?", "What did non-spin clear at on average in ERCOT in 2021?"]:
            got, _ = engine.pick(q)
            self.assertIsNotNone(got, q)
            self.assertEqual(got.NAME, "ercot_as_price_year", q)

    def test_questions_it_must_not_take(self):
        for q, kind in (("What did regulation up pay on average in New York in 2025 against 2024?", "held"),
                        ("What did regulation up pay on average in New England in 2025 against 2024?", "held"),
                        ("What did regulation up pay on average in MISO in 2025 against 2024?", "held"),
                        ("What did regulation up pay on average in CAISO in 2025 against 2024?", "none"),
                        ("How many MW of regulation up did ERCOT procure in 2025 against 2024?", "none"),
                        ("What was the highest hourly price of regulation up in ERCOT in 2025?", "none"),
                        ("What did a battery earn from regulation up in ERCOT in 2025?", "none")):
            got, why = engine.pick(q)
            self.assertIsNone(got, q)
            self.assertEqual(why[0], kind, q)

    def test_a_month_is_taken_since_session_23128(self):
        # session 23128 (the thirteenth thirty's oa03): a month named is read against the same month of another year; until then the
        # engine refused it at the pick as a period this answer did not read ("period")
        got, _ = engine.pick("What did regulation up pay on average in ERCOT in July 2025?")
        self.assertIsNotNone(got)
        self.assertEqual(got.NAME, "ercot_as_price_year")

    def test_earlier_answers_keep_their_questions(self):
        for q, name in (("What planning reserve margin did ERCOT's latest reserve margin report give?", "ercot_reserve_margin"),
                        ("What was the average day-ahead price at ERCOT's North hub in 2025?", "ercot_hub_price")):
            got, _ = engine.pick(q)
            self.assertIsNotNone(got, q)
            self.assertEqual(got.NAME, name, q)


class TheQuestion(General):
    def test_the_product_and_the_years_are_read(self):
        self.assertEqual(mod.read_question(WORDINGS[0]), ("REGUP", [2024, 2025]))
        self.assertEqual(mod.read_question("What did reg-down cost on average in ERCOT in 2019?"), ("REGDN", [2019]))
        self.assertEqual(mod.read_question("What does Responsive Reserve (RRS) pay on average in ERCOT?"), ("RRS", []))
        self.assertEqual(mod.read_question("What did non-spin clear at in Texas in 2021 against 2020?"), ("NSPIN", [2020, 2021]))
        self.assertEqual(mod.read_question("ERCOT contingency reserve service price, 2025 against 2024?"), ("ECRS", [2024, 2025]))

    def test_what_it_does_not_give_is_refused_by_name(self):
        for q, word in (("What did regulation up and regulation down pay on average in ERCOT in 2025?", "more than one reserve product"),
                        ("What did ancillary services pay on average in ERCOT in 2025 against 2024?", "names no reserve product"),
                        ("What did regulation up pay on average in ERCOT's real-time market in 2025 against 2024?", "real-time reserve prices are not held"),
                        ("What did regulation up pay on average in ERCOT in 2023, 2024 and 2025?", "more than two years"),
                        ("What has regulation up paid on average in ERCOT so far this year?", "this year is not whole")):
            with self.assertRaises(NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)


class OnAMadeUpTable(General):
    def test_two_whole_years_their_numbers_and_the_python_file(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer(WORDINGS[0], in_dir=d, out_dir=out, checks=True, log=lambda *_: None)
            self.assertEqual(card["id"], "ercot_as_price_year", card.get("refusal"))
            n = card["numbers"]
            self.assertEqual((n["year_a"], n["days_a"], n["hours_a"]), (2024, 366, 366 * 24))
            self.assertEqual((n["year_b"], n["days_b"], n["hours_b"]), (2025, 365, 365 * 24))      # 23 and 25 hours on the clock-change days
            self.assertAlmostEqual(n["mean_a"], (368.0 + 2.0 * 365) / 366, places=6)      # the mean of the daily means: 3.0
            self.assertAlmostEqual(n["mean_b"], 4.0, places=6)
            self.assertAlmostEqual(n["change_usd"], 1.0, places=6)
            self.assertAlmostEqual(n["change_pct"], 100.0 / 3, places=5)
            rep = card["reproduced"]
            self.assertTrue(rep["python_all_matched"], rep)
            self.assertEqual({p["key"] for p in rep["python"]}, set(n))      # the Python file reprints every number
            self.assertIn("USD 4.00 per MW per hour in 2025 against USD 3.00 in 2024, USD 1.00 more", card["subtitle"])
            self.assertEqual(card["subtitle"].count("USD"), 3)
            self.assertIn("plain mean of its daily means", card["why"])
            self.assertIn("not USD per MWh", card["why"])
            self.assertIn("read 2026-11-03", card["source_line"])
            self.assertEqual(card["rows_count"], 731)
            self.assertNotIn("123456", card["csv_text"])      # another product's rows are not read
            for word in ("should", "best", "savings", "avoided", "better", "cheaper"):
                self.assertNotIn(word, (card["subtitle"] + card["why"]).lower())

    def test_three_wordings_give_the_same_numbers(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            got = [mod.numbers(mod.compute(d, question=q)[0]) for q in WORDINGS]
            self.assertEqual(got[0], got[1])
            self.assertEqual(got[0], got[2])

    def test_one_year_named_is_read_against_the_year_before_and_none_is_the_latest_whole_year(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            rows, meta = mod.compute(d, question="What did regulation up pay on average in ERCOT in 2025?")
            self.assertEqual(sorted({r["year"] for r in rows}), [2024, 2025])
            self.assertIn("against the year before", meta["asks"])
            rows, meta = mod.compute(d, question="What does regulation up pay on average in ERCOT?")
            self.assertEqual(sorted({r["year"] for r in rows}), [2024, 2025])      # 2026 is held to 19 July only, so 2025 is the latest whole year
            self.assertIn("no year was named", meta["asks"])

    def test_a_year_not_held_for_every_day_is_refused_naming_the_days_lacking(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            for q, words in (("What did regulation up pay on average in ERCOT in 2026 against 2025?", ("every day of 2026", "200 of its 365 days", "20 July to 31 December 2026")),
                             ("What did ECRS pay on average in ERCOT in 2025 against 2024?", ("every day of 2024", "205 of its 366 days", "1 January to 9 June 2024")),
                             ("What did regulation up pay on average in ERCOT in 2023?", ("every day of 2023", "0 of its 365 days")),
                             ("What did non-spin pay on average in ERCOT in 2025?", ("no rows of Non-Spin",))):
                with self.assertRaises(NoData) as e:
                    mod.compute(d, question=q)
                for w in words:
                    self.assertIn(w, str(e.exception), q)
            card = engine.answer("What did regulation up pay on average in ERCOT in 2026 against 2025?", in_dir=d, out_dir=None, log=lambda *_: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn("20 July to 31 December 2026", card["refusal"])

    def test_a_day_with_fewer_hours_than_it_has_is_named_and_not_filled(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d, short_day=True)
            rows, meta = mod.compute(d, question=WORDINGS[0])
            n = mod.numbers(rows)
            self.assertEqual(n["hours_b"], 365 * 24 - 4)
            self.assertEqual(meta["short"], ["2025-08-08"])
            self.assertIn("2025-08-08", mod.card(rows, meta, n)["why"])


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
