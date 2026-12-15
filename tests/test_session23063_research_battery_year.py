"""Chain 910 (session 23063): a modeled battery's revenue per MW in one calendar year (the seventh thirty's ib01, "What did a 4-hour battery
in ERCOT earn per MW in 2025 from energy and ancillary services together?", and ib02, "How much did a 2-hour battery's revenue per MW in
ERCOT fall from 2023 to 2025?", both refused before).

Pinned: the pick (the year answer takes a year; the answer by month keeps the last whole months and keeps off a year; energy alone stays
refused); the year read; the split of one year against another; and a card and a refusal on a MADE-UP table (an invented ERCOT 2-hour
battery with perfect foresight over 2024: month m earns 1,000 x m per MW, 600 x m from energy and 400 x m from ancillary services).
"""
import calendar
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_year_revenue as year  # noqa: E402
from research_common import NoData  # noqa: E402

COLUMNS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node", "source", "source_url", "retrieved_at", "vintage",
           "x_strategy", "x_duration_hours", "x_metric"]


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


def write_table(folder, short_month=None):
    with open(os.path.join(folder, "battery_stack_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in ("Energy Research Warehouse (ERW): battery_stack_monthly (a made-up copy for a test)", "Shape: series (docs/datastandard.md v0). freq P1M.",
                     "Retrieved: 20261215T040000Z (UTC) by a test", "Source: erw:battery_stack (made up)"):
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")
        for m in range(1, 13):
            days = calendar.monthrange(2024, m)[1]
            held = days - 2 if m == short_month else days
            for metric, value in (("revenue_total_usd_per_mw", 1000.0 * m), ("revenue_energy_usd_per_mw", 600.0 * m),
                                  ("revenue_ancillary_usd_per_mw", 400.0 * m), ("days_held", held), ("days_in_month", days)):
                r = dict.fromkeys(COLUMNS, "")
                r.update({"entity": "ercot:HB_HUBAVG", "variable": f"foresight_2h_{metric}", "ts_utc": f"2024-{m:02d}-01T00:00:00Z", "value": str(value),
                          "unit": "USD/MW", "freq": "P1M", "source": "made-up", "retrieved_at": "2026-10-02T21:00:50Z", "x_strategy": "foresight",
                          "x_duration_hours": "2", "x_metric": metric})
                f.write(",".join(r[c] for c in COLUMNS) + "\n")


class ThePick(unittest.TestCase):
    def test_a_year_goes_to_the_year_answer(self):
        for q in ("What did a 4-hour battery in ERCOT earn per MW in 2025 from energy and ancillary services together?",
                  "How much did a 2-hour battery's revenue per MW in ERCOT fall from 2023 to 2025?",
                  "What did a 2-hour battery in ERCOT earn per MW in 2024, against 2025?",
                  "What did a 2-hour battery in ERCOT earn per MW in each month of 2025?"):
            self.assertEqual(pick(q)[0], "battery_year_revenue", q)

    def test_the_others_are_as_before(self):
        self.assertEqual(pick("What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months?")[0], "battery_month_revenue")
        self.assertEqual(pick("In which hours of the year does a 2-hour battery in Texas earn half of its revenue?")[0], "battery_half_revenue_texas")
        name, why = pick("What did a 2-hour battery in ERCOT earn from energy alone in 2025?")
        self.assertIsNone(name)
        self.assertIn("energy arbitrage alone is not modeled", " ".join(why[1]))


class TheQuestion(unittest.TestCase):
    def test_the_year_read(self):
        self.assertEqual(year.read_question("What did a 4-hour battery in ERCOT earn per MW in 2025?")[:4], ("ercot", 4, "foresight", 2025))
        self.assertEqual(year.read_question("What did a battery in CAISO earn in calendar year 2024 on the day-ahead schedule?")[:4],
                         ("caiso", 2, "dayahead", 2024))
        for q in ("What did a 2-hour battery in ERCOT earn per MW?", "What did a 2-hour battery in ERCOT earn in 2024 and 2025?"):
            with self.assertRaises(NoData):
                year.read_question(q)

    def test_one_year_against_another_is_asked_once_a_year(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            got = engine.sides_named("How much did a 2-hour battery's revenue per MW in ERCOT fall from 2023 to 2025?", year)
        self.assertEqual([q for _, q in got], ["How much did a 2-hour battery's revenue per MW in ERCOT fall in 2023?",
                                               "How much did a 2-hour battery's revenue per MW in ERCOT fall in 2025?"])


class OnAMadeUpTable(unittest.TestCase):
    def test_a_whole_year(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_table(tmp)
            rows, meta = year.compute(tmp, "What did a 2-hour battery in ERCOT earn per MW in 2024?")
        n = year.numbers(rows)
        self.assertEqual((n["total_usd_per_mw"], n["energy_usd_per_mw"], n["ancillary_usd_per_mw"], n["ancillary_share_pct"]), (78000.0, 46800.0, 31200.0, 40.0))
        self.assertEqual((n["high_month"], n["low_month"]), ("2024-12", "2024-01"))
        sub = year.card(rows, meta, n)["subtitle"]
        self.assertIn("earned USD 78,000 per MW of rated power in 2024, with perfect foresight: USD 46,800 from energy and USD 31,200 from "
                      "ancillary services (40.0 percent of the total)", sub)
        self.assertEqual(year.SIDE_NUMBER("", meta, n)[1], "Modeled revenue per MW of rated power of a 2-hour battery with perfect foresight, in 2024")

    def test_a_month_short_is_refused_by_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_table(tmp, short_month=4)
            with self.assertRaises(NoData) as e:
                year.compute(tmp, "What did a 2-hour battery in ERCOT earn per MW in 2024?")
        self.assertIn("April 2024 is held for 28 of its 30 days", str(e.exception))


if __name__ == "__main__":
    unittest.main()
