"""Chain 910 (session 23153): how closely an ERCOT hub's daily day-ahead average tracked Henry Hub's daily spot price (the fourteenth thirty's
pe03, "Over 2025, how closely did daily Henry Hub settles track the daily average day-ahead price at ERCOT's North hub?", taken by the spot
price answer and refused for naming ERCOT).

On session 23114's MADE-UP tables: ERCOT's North hub at 30 in every hour of July 2019 but 60 on 10 July; Henry Hub at 3.00 on each weekday
but 2.00 on Friday 5 July. The pairs are the 23 weekdays (a weekend carries Friday's gas and is not a pair); the expected correlations are
worked here with the standard library from those pairs. No warehouse table, no network and no model.
"""
import datetime as dt
import os
import statistics
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23114_research_implied_heat_rate import write  # noqa: E402

WEEKDAYS = [dt.date(2019, 7, d) for d in range(1, 32) if dt.date(2019, 7, d).weekday() < 5]
P = [60.0 if d.day == 10 else 30.0 for d in WEEKDAYS]
G = [2.0 if d.day == 5 else 3.0 for d in WEEKDAYS]


class Tracks(unittest.TestCase):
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

    def test_pe03_wording(self):
        card = self.ask("Over July 2019, how closely did daily Henry Hub settles track the daily average day-ahead price at ERCOT's North hub?")
        self.assertEqual(card.get("id"), "implied_heat_rate", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual(n["pair_days"], 23)
        self.assertAlmostEqual(n["corr_levels"], statistics.correlation(P, G), places=6)
        dp = [b - a for a, b in zip(P, P[1:])]
        dg = [b - a for a, b in zip(G, G[1:])]
        self.assertAlmostEqual(n["corr_changes"], statistics.correlation(dp, dg), places=6)
        self.assertTrue(card["subtitle"].startswith("Over July 2019, the daily day-ahead average at ERCOT's North hub and Henry Hub's daily spot price "
                                                    "moved together hardly at all: their correlation was 0.05 over the 23 Henry Hub trading days"),
                        card["subtitle"])
        self.assertIn("not the NYMEX futures settlement, which the ERW does not hold", card["why"])

    def test_the_heat_rate_alone_is_as_before_and_no_gas_is_refused(self):
        n = self.ask("What implied heat rate did ERCOT's North hub day-ahead price and Henry Hub gas give over July 2019?")["numbers"]
        self.assertNotIn("corr_levels", n)
        self.assertIn("names no gas price",
                      self.ask("Over July 2019, how closely did the implied heat rate of ERCOT's North hub track itself?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
