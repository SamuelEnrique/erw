"""Chain 910 (session 23179): the largest one-day move of a spot price within a period named (the sixteenth thirty's re04, "What was the largest
one-day move in the Henry Hub spot price during the first quarter of 2025, and on which day did it come?", given the quarter's mean, high and
low).

On a MADE-UP eia_fuel_spot_prices written here: Henry Hub at USD 3.00 every weekday of the first quarter of 2019; at USD 2.00 every weekday of
the first quarter of 2020 but USD 5.00 on Friday 14 February; and USD 2.00 on 1 April 2020, so the quarter is over. So the largest move either
way is the rise of 3.00 (150%) on 2020-02-14, from 2020-02-13 (a tie with the fall goes to the earlier day), and the largest fall is 3.00 (60%)
on Monday 2020-02-17, set against Friday 2020-02-14. No warehouse table, no network, no model.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")


def write(folder):
    with open(os.path.join(folder, "eia_fuel_spot_prices.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23179): daily fuel spot prices, every value invented\n"
                "# Retrieved: 20261216T000000Z (UTC) by a test\n" + ",".join(COLUMNS) + "\n")

        def row(day, value):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity": "eia:henry_hub", "variable": "spot_price", "ts_utc": day + "T00:00:00Z", "value": str(value), "unit": "USD/MMBtu",
                      "freq": "P1D", "source": "made-up", "retrieved_at": "2026-12-16T00:00:00Z"})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")
        for year, v in ((2019, 3.0), (2020, 2.0)):
            day = dt.date(year, 1, 1)
            while day <= dt.date(year, 3, 31):
                if day.weekday() < 5:
                    row(day.isoformat(), 5.0 if day == dt.date(2020, 2, 14) else v)
                day += dt.timedelta(days=1)
        row("2020-04-01", 2.0)


class OneDayMove(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_re04_wording(self):
        card = self.ask("What was the largest one-day move in the Henry Hub spot price during the first quarter of 2020, and on which day did it come?")
        self.assertEqual(card.get("id"), "spot_price_day", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["largest_move_usd"], n["largest_move_day"], n["largest_move_from_day"], n["largest_move_pct"]),
                         (3.0, "2020-02-14", "2020-02-13", 150.0))
        self.assertEqual((n["largest_fall_usd"], n["largest_fall_day"], n["largest_fall_from_day"], n["largest_fall_pct"]),
                         (-3.0, "2020-02-17", "2020-02-14", -60.0))
        self.assertTrue(card["subtitle"].startswith(
            "Henry Hub natural gas's largest one-day move over the 65 trading days of the first quarter of 2020 was a rise of USD 3.00 per MMBtu "
            "(150.0%) on 2020-02-14, from the trading day before, 2020-02-13; its largest fall USD 3.00 (60.0%) on 2020-02-17; it averaged"),
            card["subtitle"])

    def test_a_fall_asked_leads(self):
        card = self.ask("What was the largest one-day drop in the Henry Hub spot price in the first quarter of 2020?")
        self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas's largest one-day fall over the 65 trading days of the first quarter of "
                                                    "2020 was a fall of USD 3.00 per MMBtu (60.0%) on 2020-02-17"), card["subtitle"])

    def test_no_period_is_refused_by_name(self):
        card = self.ask("What was the largest one-day move in the Henry Hub spot price?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("names no month, year or part of a year", card["refusal"])


if __name__ == "__main__":
    unittest.main()
