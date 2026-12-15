"""Chain 910 (session 23145): the gap between two Treasury yields, the longer maturity less the shorter, on the business days both are held
(the fourteenth thirty's pb01, "Over 2025, what was the average gap between the 10-year and the 2-year Treasury yield, in basis points?",
refused for naming two maturities).

On session 23088's MADE-UP table (the 10-year over the weekdays of 2018: 3.00 in January, 3.50 from February to November but 4.00 on
15 May and 15 June, 2.75 in December; the 2-year at 2.00 throughout; one weekday of 2019 so 2018 is over). The gap is 1.00 in January's 23
weekdays, 1.50 on 215 days, 2.00 on two and 0.75 in December's 21: a mean of 365.25 / 261. No warehouse table, no network and no model.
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


class TheGap(unittest.TestCase):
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

    def test_pb01_wording(self):
        card = self.ask("Over 2018, what was the average gap between the 10-year and the 2-year Treasury yield, in basis points?")
        self.assertEqual(card.get("id"), "treasury_yield_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["days"], n["inverted_days"], n["high_day"], n["low_day"]), (261, 0, "2018-05-15", "2018-12-03"))
        self.assertAlmostEqual(n["mean_pct"], 365.25 / 261, places=6)
        self.assertTrue(card["subtitle"].startswith(
            "Over 2018, the 10-year Treasury yield was on average 140 basis points (1.40 percentage points) above the 2-year Treasury yield, the "
            "plain mean of the daily gap on the 261 business days both are held. The 10-year stood highest against the 2-year on 15 May 2018, 200 "
            "basis points above, and lowest on 3 December 2018, 75 basis points above; the 10-year was below the 2-year (the curve inverted) on no "
            "day. It was 100 basis points above on the first business day and 75 basis points above on the last"), card["subtitle"])

    def test_the_order_named_does_not_change_the_sign_and_a_span_is_read(self):
        n = self.ask("What was the spread of the two-year Treasury yield less the ten-year from March to May 2018?")["numbers"]
        self.assertGreater(n["mean_pct"], 0)
        self.assertEqual(n["first_day"], "2018-03-01")

    def test_two_maturities_with_no_gap_and_one_maturity_are_as_before(self):
        self.assertIn("names more than one maturity", self.ask("What were the 2-year and 10-year Treasury yields in 2018?").get("refusal") or "")
        n = self.ask("How far did the ten-year Treasury yield move over 2018?")["numbers"]
        self.assertNotIn("inverted_days", n)
        self.assertAlmostEqual(n["first_pct"], 3.0)


if __name__ == "__main__":
    unittest.main()
