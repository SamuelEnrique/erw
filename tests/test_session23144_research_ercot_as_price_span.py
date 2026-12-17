"""Chain 910 (session 23144): an ERCOT reserve product's price over a span of whole months, against the same months a year before (the
fourteenth thirty's pa02, "From June to August 2025, what did ERCOT's contingency reserve service (ECRS) clear at on average, per MW per
hour?", refused as two different months).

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


class ASpan(unittest.TestCase):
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

    def test_pa02_wording(self):
        card = self.ask("From June to August 2025, what did ERCOT's Regulation Up clear at on average, per MW per hour?")
        self.assertEqual(card.get("id"), "ercot_as_price_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["days_a"], n["days_b"], n["hours_b"]), (92, 92, 2208))
        self.assertEqual(card["subtitle"], "Regulation Up in ERCOT's day-ahead market paid an average of USD 4.00 per MW per hour over June to "
                                           "August 2025 against USD 2.00 over June to August 2024, USD 2.00 more")
        self.assertIn("Each span's figure is the plain mean of its daily means", card["why"])
        self.assertEqual(card["chart"]["x"], ["June to August 2024", "June to August 2025"])

    def test_the_span_a_year_before_must_be_whole(self):
        card = self.ask("From June to August 2025, what did ERCOT's contingency reserve service (ECRS) clear at on average, per MW per hour?")
        self.assertIn("not held for every day of June to August 2024: 83 of its 92 days are held, lacking 1 June to 9 June 2024",
                      card.get("refusal") or "")

    def test_a_span_across_the_new_year(self):
        card = self.ask("What did Regulation Up clear at on average in ERCOT from December 2025 to February 2026?")
        self.assertTrue(card["reproduced"]["python_all_matched"], card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["days_b"], n["days_a"]), (90, 90))
        self.assertAlmostEqual(n["mean_b"], (31 * 4.0 + 59 * 9.0) / 90, places=5)
        self.assertAlmostEqual(n["mean_a"], (31 * 2.0 + 59 * 4.0) / 90, places=5)
        self.assertIn("over December 2025 to February 2026 against", card["subtitle"])

    def test_two_months_and_one_month_are_as_before(self):
        self.assertIn("names two different months",
                      self.ask("What did ERCOT's Regulation Up clear at in July 2025 against August 2025?").get("refusal") or "")
        self.assertIn("in August 2025 against USD 2.00 in August 2024",
                      self.ask("What did ERCOT's Regulation Up clear at on average in August 2025, against August 2024?")["subtitle"])


if __name__ == "__main__":
    unittest.main()
