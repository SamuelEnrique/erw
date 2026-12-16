"""Chain 910 (session 23196): a span of months of US data center construction spending against the same months of an earlier year (the
seventeenth thirty's sc03, "How did US data center construction spending over January to August 2026 compare with the same months of 2025, in
percent?", refused for naming January).

On session 23142's MADE-UP census_c30_construction_monthly: value put in place USD 1.0 billion each month of 2017; in 2018 the month's number
times 0.1 billion but 0.5 in July; January to June 2019 at 2.0 billion. So January to June 2019 is 12.0 billion against 2.1 billion in the same
months of 2018 (471.4% more) and 6.0 billion in 2017 (100.0% more). No warehouse table, no network and no model.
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
from test_session23142_research_datacenter_construction_month import write  # noqa: E402


class Span(unittest.TestCase):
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

    def test_the_same_months_of_a_year_named(self):
        card = self.ask("How did US data center construction spending over January to June 2019 compare with the same months of 2018, in percent?")
        self.assertEqual(card.get("id"), "datacenter_construction_growth", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["later_usd"], n["earlier_usd"], n["span_months"], n["earlier_from"], n["earlier_to"]), (12.0e9, 2.1e9, 6, "2018-01", "2018-06"))
        self.assertEqual(card["subtitle"], "US private spending on data center construction was USD 12.0 billion put in place over January to June 2019, "
                                           "471.4% more than the USD 2.1 billion of January to June 2018 (USD 9.9 billion more)")

    def test_years_back_in_words(self):
        n = self.ask("What was US data center construction spending from January to June 2019, against the same months two years before?")["numbers"]
        self.assertEqual((n["earlier_usd"], round(n["growth_pct"], 6)), (6.0e9, 100.0))

    def test_a_month_not_held_and_no_year_are_refused(self):
        self.assertIn("does not hold 2019-07", self.ask("What was US data center construction spending from May to July 2019, against the same "
                                                        "months of 2018?").get("refusal") or "")
        self.assertIn("names no year", self.ask("What was US data center construction spending from January to June 2019, compared with "
                                                "earlier?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
