"""Chain 910 (session 23112): a Treasury yield over a span of months (the twelfth thirty's nb01, "What was the average 10-year Treasury yield
over July to September 2025?", refused for naming July).

On session 23088's MADE-UP table (the 10-year yield over the weekdays of 2018: 3.50 from February to November but 4.00 on 2018-05-15 and
2018-06-15; one weekday of 2019): May to June 2018 holds 44 business days, a mean of 3.5 + 1/44. A single month and a span not over in the
table are refused by name. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23088_research_treasury_yield_year import write  # noqa: E402


class TheSpan(unittest.TestCase):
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

    def test_nb01_the_mean_over_months(self):
        card = self.ask("What was the average 10-year Treasury yield over May to June 2018?")
        self.assertEqual(card.get("id"), "treasury_yield_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["days"], round(n["mean_pct"], 6), n["first_day"], n["last_day"], n["high_count"], n["low_count"]),
                         (44, round(3.5 + 1 / 44, 6), "2018-05-01", "2018-06-29", 2, 42))
        self.assertEqual(card["subtitle"], "The 10-year Treasury yield averaged 3.52% over the 44 business days of May to June 2018. It was 3.50% on 1 May "
                                           "2018, the first, and 3.50% on 29 June, the last: no change. Its highest day was 4.00% on 15 May (the earliest "
                                           "of 2 days at that yield) and its lowest 3.50% on 1 May (the earliest of 42 days at that yield)")
        self.assertIn("A span of months is read only when it is over in the table", card["why"])

    def test_a_month_and_a_span_not_over_are_refused(self):
        self.assertIn("names a month", self.ask("What was the average 10-year Treasury yield in July 2018?").get("refusal") or "")
        self.assertIn("is not over in the table", self.ask("What was the average 10-year Treasury yield over November 2018 to January 2019?")
                      .get("refusal") or "")

    def test_a_year_reads_as_before(self):
        self.assertIn("over the year", self.ask("How far did the ten-year Treasury yield move over 2018?")["subtitle"])


if __name__ == "__main__":
    unittest.main()
