"""Session 23088 (chain 910): how a 2-, 10- or 30-year Treasury yield moved over a whole year (the tenth thirty's lb07).

"How far did the ten-year Treasury yield move over 2025?" was given no answer: no written answer read the Federal Reserve Board's H.15
Treasury yields the warehouse holds (frb_treasury_yields). q_treasury_yield_year reads one maturity over one whole year: its first and last
business day, the last less the first in percentage points and basis points, its mean, and its highest and lowest day (a tie to the earliest,
with the count of days at it). A maturity not held, two maturities, a month, a year in progress or two years are refused by name.

On a table MADE UP here (the 10-year yield over the weekdays of 2018: 3.00 in January, 3.50 from February to November but 4.00 on
2018-05-15 and 4.00 on 2018-06-15, and 2.75 in December; one weekday of 2019 at 9.00, so 2018 is over; the 2-year at 2.00 throughout); no
table of the warehouse, no network and no model.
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

LB07 = "How far did the ten-year Treasury yield move over 2025?"
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")


def ten(day):
    if day.month == 1:
        return 3.0
    if day.month == 12:
        return 2.75
    return 4.0 if day in (dt.date(2018, 5, 15), dt.date(2018, 6, 15)) else 3.5


def write(folder):
    with open(os.path.join(folder, "frb_treasury_yields.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): Treasury yields, every value invented\n# Retrieved: 20190110T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        day = dt.date(2018, 1, 1)
        while day <= dt.date(2019, 1, 2):
            if day.weekday() < 5:
                for ent, node, value in (("frb:tcm_10y", "RIFLGFCY10_N.B", 9.0 if day.year == 2019 else ten(day)),
                                         ("frb:tcm_2y", "RIFLGFCY02_N.B", 2.0)):
                    r = dict.fromkeys(COLS, "")
                    r.update({"entity": ent, "variable": "yield", "ts_utc": day.isoformat() + "T00:00:00Z", "value": str(value), "unit": "pct",
                              "freq": "P1D", "geo": "US", "node": node, "source": "made-up", "retrieved_at": "2019-01-10T00:00:00Z"})
                    f.write(",".join(r[c] for c in COLS) + "\n")
            day += dt.timedelta(days=1)


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class ThePick(unittest.TestCase):
    def test_a_treasury_yield_over_a_year(self):
        for q in (LB07, "What did the 2-year Treasury yield do in 2024?", "How much did the 30-year Treasury yield rise or fall in 2023?"):
            self.assertEqual(pick(q)[0], "treasury_yield_year", q)

    def test_a_loan_or_a_forecast_is_not_this_answer(self):
        for q in ("What interest rate do banks charge on construction loans for solar farms?",
                  "Where will the 10-year Treasury yield be at the end of 2026?", "What was the average 30-year mortgage rate in 2025?"):
            self.assertNotEqual(pick(q)[0], "treasury_yield_year", q)


class TheCard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_move_over_the_year(self):
        card = self.ask(LB07.replace("2025", "2018"))
        self.assertEqual(card["id"], "treasury_yield_year")
        self.assertIn("The 10-year Treasury yield was 3.00% on 1 January 2018, the first business day of 2018, and 2.75% on 31 December, the last: "
                      "a fall of 0.25 percentage points (25 basis points) over the year. Its highest day was 4.00% on 15 May (the earliest of 2 days "
                      "at that yield) and its lowest 2.75% on 3 December (the earliest of 21 days at that yield)", card["subtitle"])
        n = card["numbers"]
        self.assertEqual((n["days"], n["change_pp"], n["change_bp"]), (261, -0.25, -25.0))
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_no_year_named_is_the_latest_whole_year(self):
        card = self.ask("How far did the ten-year Treasury yield move?")
        self.assertEqual(card["numbers"]["first_day"], "2018-01-01")
        self.assertIn("no year was named: the latest whole year held, 2018", card["why"])

    def test_no_change(self):
        card = self.ask("What did the 2-year Treasury yield do in 2018?")
        self.assertIn("2.00% on 31 December, the last: no change over the year", card["subtitle"])

    def test_what_is_refused_by_name(self):
        for q, words in (("How did the 5-year Treasury yield move in 2018?", "a maturity not held (5 year)"),
                         ("What were the 2-year and 10-year Treasury yields in 2018?", "more than one maturity"),      # session 23145: a spread is answered
                         ("How far did the ten-year Treasury yield move over 2019?", "2019 is not over in the table"),
                         ("How far did the ten-year Treasury yield move over 2017?", "2017 is not held"),
                         ("How did the ten-year Treasury yield move between 2018 and 2019?", "more than one year")):
            card = self.ask(q)
            self.assertEqual(card["id"], "research_refusal", q)
            self.assertIn(words, card["refusal"], q)


if __name__ == "__main__":
    unittest.main()
