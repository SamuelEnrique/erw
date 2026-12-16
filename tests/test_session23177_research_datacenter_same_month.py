"""Chain 910 (session 23177): one month of US data center construction spending against the same month some years before (the sixteenth
thirty's rc03, "What was US data center construction spending in the latest month held, against the same month two years before?", given the
twelve months against the twelve before).

On session 23142's MADE-UP census_c30_construction_monthly (its write is imported): value put in place USD 1.0 billion each month of 2017; in
2018 the month's number times 0.1 billion but 0.5 in July; January to June 2019 at 2.0 billion. So the latest month held is June 2019, 2.0
billion, against 1.0 in June 2017 (100% more) and 0.6 in June 2018; July 2018's 0.5 is half of July 2017's 1.0. No warehouse table, no
network, no model.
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


class SameMonth(unittest.TestCase):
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

    def test_rc03_wording(self):
        card = self.ask("What was US data center construction spending in the latest month held, against the same month two years before?")
        self.assertEqual(card.get("id"), "datacenter_construction_growth", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["later_month"], n["later_usd"], n["earlier_month"], n["earlier_usd"], n["growth_pct"], n["years_apart"]),
                         ("2019-06", 2.0e9, "2017-06", 1.0e9, 100.0, 2))
        self.assertEqual(card["subtitle"], "US private spending on data center construction was USD 2.00 billion put in place in June 2019 (the latest "
                                           "month held), USD 1.00 billion (100.0%) more than the USD 1.00 billion of June 2017, two years before")

    def test_a_month_named_and_a_year_earlier(self):
        n = self.ask("How much US data center construction spending was put in place in July 2018, against the same month of 2017?")["numbers"]
        self.assertEqual((n["later_usd"], n["earlier_usd"], n["growth_pct"]), (0.5e9, 1.0e9, -50.0))
        n = self.ask("How did US data center construction spending in the latest month compare with the same month a year earlier?")["numbers"]
        self.assertEqual((n["later_month"], n["earlier_month"]), ("2019-06", "2018-06"))

    def test_refusals_by_name(self):
        for question, said in (
                ("What was US data center construction spending at its seasonally adjusted annual rate in the latest month, against the same month "
                 "a year before?", "seasonally adjusted annual rate"),
                ("Was US data center construction spending in the latest month above the same month?", "names no year to set it against"),
                ("How much was spent on US data center construction in March 2018?", "the question names March"),
                ("How much US data center construction spending was put in place in August 2019, against the same month of 2018?",
                 "the table does not hold 2019-08")):
            card = self.ask(question)
            self.assertEqual(card.get("id"), "research_refusal", question)
            self.assertIn(said, card["refusal"], question)


if __name__ == "__main__":
    unittest.main()
