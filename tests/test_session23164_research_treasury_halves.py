"""Chain 910 (session 23164): a Treasury yield over a half or a quarter of a year, and two parts set against each other (the fifteenth thirty's
qb01, "What did the 30-year Treasury yield average in the first half of 2025, against the second half?", refused as a part of a year).

On session 23088's MADE-UP table (written by that test's own function): the 10-year yield over the weekdays of 2018, 3.00 in January, 3.50 from
February to November but 4.00 on 15 May and 15 June, 2.75 in December; one weekday of 2019, so 2018 is over. The expected means are counted
here from that test's own rule for each day. No warehouse table, no network and no model.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "warehouse", "analysis", "research"))
sys.path.insert(0, HERE)
import engine  # noqa: E402
from test_session23088_research_treasury_yield_year import ten, write  # noqa: E402


def mean(first, last):
    v, d = [], first
    while d <= last:
        if d.weekday() < 5:
            v.append(ten(d))
        d += dt.timedelta(days=1)
    return len(v), sum(v) / len(v)


class Halves(unittest.TestCase):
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

    def test_qb01_wording(self):
        card = self.ask("What did the 10-year Treasury yield average in the first half of 2018, against the second half?")
        self.assertEqual(card.get("id"), "treasury_yield_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        da, ma = mean(dt.date(2018, 1, 1), dt.date(2018, 6, 30))
        db, mb = mean(dt.date(2018, 7, 1), dt.date(2018, 12, 31))
        self.assertEqual((n["days_a"], n["days_b"]), (da, db))
        self.assertAlmostEqual(n["mean_pct_a"], ma, places=9)
        self.assertAlmostEqual(n["mean_pct_b"], mb, places=9)
        self.assertAlmostEqual(n["mean_change_pp"], round(mb - ma, 6), places=9)
        self.assertIn(f"over the {da} business days of the first half of 2018, and", card["subtitle"])
        self.assertIn("lower in the second half of 2018 than in the first half of 2018", card["subtitle"])

    def test_the_earlier_part_first_whatever_the_order_asked(self):
        n = self.ask("How did the 10-year Treasury yield in Q4 2018 compare with Q1 2018?")["numbers"]
        self.assertAlmostEqual(n["mean_pct_a"], mean(dt.date(2018, 1, 1), dt.date(2018, 3, 31))[1], places=9)
        self.assertAlmostEqual(n["mean_pct_b"], mean(dt.date(2018, 10, 1), dt.date(2018, 12, 31))[1], places=9)

    def test_one_quarter_is_its_months(self):
        card = self.ask("What did the 10-year Treasury yield average in the third quarter of 2018?")
        self.assertEqual(card["numbers"]["mean_pct"], 3.5)
        self.assertEqual(card["numbers"]["days"], mean(dt.date(2018, 7, 1), dt.date(2018, 9, 30))[0])
        self.assertIn("business days of the third quarter of 2018", card["subtitle"])

    def test_a_part_with_no_year_is_refused(self):
        card = self.ask("What did the 10-year Treasury yield average in the first half?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("without one year it belongs to", card["refusal"])


if __name__ == "__main__":
    unittest.main()
