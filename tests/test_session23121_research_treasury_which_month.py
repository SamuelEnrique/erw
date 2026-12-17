"""Chain 910 (session 23121): which month of a year had a Treasury yield's lowest or highest average (the thirteenth thirty's ob01, "Which
month of 2025 had the lowest average 2-year Treasury yield, and what was it?", given the year's first and last day).

On session 23088's MADE-UP table (the 10-year yield over the weekdays of 2018: 3.00 in January, 2.75 in December, 3.50 from February to
November but 4.00 on 2018-05-15 and 2018-06-15; the 2-year 2.00 every day): December is the lowest month, 2.75 over 21 business days; June
the highest, 3.5 + 0.5/21. No warehouse table, no network and no model.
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


class WhichMonth(unittest.TestCase):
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

    def test_ob01_the_lowest_month_leads(self):
        card = self.ask("Which month of 2018 had the lowest average 10-year Treasury yield, and what was it?")
        self.assertEqual(card.get("id"), "treasury_yield_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["months_ranked"], n["month_low"], n["month_low_days"], n["month_high"]), (12, "2018-12", 21, "2018-06"))
        self.assertAlmostEqual(n["month_high_pct"], 3.5 + 0.5 / 21)
        self.assertTrue(card["subtitle"].startswith("Of the 12 months of 2018, the 10-year Treasury yield's monthly average was lowest in December "
                                                    "2018, 2.75% (the mean of its 21 business days), and highest in June, 3.52%. The 10-year"),
                        card["subtitle"])

    def test_the_highest_month_leads_when_asked(self):
        card = self.ask("In which month of 2018 was the 10-year Treasury yield highest on average?")
        self.assertTrue(card["subtitle"].startswith("Of the 12 months of 2018, the 10-year Treasury yield's monthly average was highest in June 2018"),
                        card["subtitle"])

    def test_a_tie_goes_to_the_earlier_month(self):
        n = self.ask("Which month of 2018 had the highest 2-year Treasury yield on average?")["numbers"]
        self.assertEqual((n["month_low"], n["month_high"]), ("2018-01", "2018-01"))

    def test_the_year_alone_is_as_before(self):
        card = self.ask("How far did the ten-year Treasury yield move over 2018?")
        self.assertNotIn("months_ranked", card["numbers"])
        self.assertTrue(card["subtitle"].startswith("The 10-year Treasury yield was 3.00% on 1 January 2018"), card["subtitle"])


if __name__ == "__main__":
    unittest.main()
