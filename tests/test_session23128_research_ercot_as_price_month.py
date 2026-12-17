"""Chain 910 (session 23128): an ERCOT reserve product's price over one month against the same month of another year (the thirteenth
thirty's oa03, "What did ERCOT's Regulation Up clear at on average in August 2025, against August 2024?", given no answer).

On session 23011's MADE-UP table (Regulation Up every day of 2024 at 2.0 but 1 January at 368.0, every day of 2025 at 4.0, 2026 to 19 July
at 9.0; ECRS 2025 whole at 1.5 and 2024 from 10 June at 6.5). No warehouse table, no network and no model.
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
from test_session23011_research_ercot_as_price_year import write_table  # noqa: E402


class AMonth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_oa03_wording(self):
        card = self.ask("What did ERCOT's Regulation Up clear at on average in August 2025, against August 2024?")
        self.assertEqual(card.get("id"), "ercot_as_price_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["days_a"], n["days_b"], n["hours_b"]), (31, 31, 744))
        self.assertEqual(card["subtitle"], "Regulation Up in ERCOT's day-ahead market paid an average of USD 4.00 per MW per hour in August 2025 "
                                           "against USD 2.00 in August 2024, USD 2.00 more")
        self.assertIn("Each month's figure is the plain mean of its daily means", card["why"])

    def test_one_month_is_set_against_the_same_month_a_year_before(self):
        n = self.ask("What did regulation up pay on average in ERCOT in July 2026?")
        self.assertEqual(n.get("id"), "research_refusal")
        self.assertIn("not held for every day of July 2026: 19 of its 31 days are held, lacking 20 July to 31 July 2026", n["refusal"])
        card = self.ask("What did ECRS pay on average in ERCOT in March 2025?")
        self.assertIn("not held for every day of March 2024", card.get("refusal") or "")

    def test_two_different_months_are_refused_by_name(self):
        card = self.ask("What did ERCOT's Regulation Up clear at in July 2025 against August 2025?")
        self.assertIn("names two different months", card.get("refusal") or "")

    def test_years_are_as_before(self):
        n = self.ask("What did regulation up pay on average in ERCOT in 2025 against 2024, in dollars per MW per hour?")["numbers"]
        self.assertEqual((n["days_a"], n["days_b"]), (366, 365))


if __name__ == "__main__":
    unittest.main()
