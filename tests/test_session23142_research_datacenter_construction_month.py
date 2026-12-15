"""Chain 910 (session 23142): the month of one year in which US data center construction spending was highest or lowest (the fourteenth
thirty's pd04, "In which month of 2025 did US data center construction spending peak, at its seasonally adjusted annual rate?", given the
year's total against the year before).

Pinned on a MADE-UP copy of census_c30_construction_monthly written here: private data centers, value put in place USD 1.0 billion each month
of 2017; in 2018 the month's number times 0.1 billion but 0.5 in July (so December is highest, 1.2, and January lowest, 0.1); the seasonally
adjusted annual rate of 2018 is 20 billion each month but 30 in July and 12 in March; January to June 2019 at 2.0 billion, both measures. No
warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402


def write(folder):
    with open(os.path.join(folder, "census_c30_construction_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23142): construction spending, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n"
                "entity,variable,ts_utc,value,unit,freq,geo,source,retrieved_at\n")

        def row(var, y, m, v):
            f.write(f"census_c30:private:data_center,{var},{y}-{m:02d}-01T00:00:00Z,{v},USD,P1M,US,made-up,2026-12-15T12:00:00Z\n")
        for m in range(1, 13):
            row("value_put_in_place", 2017, m, 1.0e9)
            row("value_put_in_place_saar", 2017, m, 12.0e9)
            row("value_put_in_place", 2018, m, 0.5e9 if m == 7 else m * 0.1e9)
            row("value_put_in_place_saar", 2018, m, 30.0e9 if m == 7 else 12.0e9 if m == 3 else 20.0e9)
        for m in range(1, 7):
            row("value_put_in_place", 2019, m, 2.0e9)
            row("value_put_in_place_saar", 2019, m, 24.0e9)


class TheMonth(unittest.TestCase):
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

    def test_pd04_wording_at_the_annual_rate(self):
        card = self.ask("In which month of 2018 did US data center construction spending peak, at its seasonally adjusted annual rate?")
        self.assertEqual(card.get("id"), "datacenter_construction_growth", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "In 2018, US private spending on data center construction peaked in July, at a seasonally adjusted annual "
                                           "rate of USD 30.0 billion; its lowest month was March, USD 12.0 billion (12 months held). Over the whole "
                                           "year it was USD 7.6 billion")
        self.assertTrue(card["why"].startswith("The months are ranked at the seasonally adjusted annual rate"), card["why"])

    def test_not_adjusted_when_the_rate_is_not_named_and_lowest_leads_when_asked(self):
        card = self.ask("Which month of 2018 had the most US data center construction spending?")
        self.assertTrue(card["subtitle"].startswith("In 2018, US private spending on data center construction peaked in December, USD 1.2 billion "
                                                    "put in place in the month (not seasonally adjusted); its lowest month was January, USD 0.1 "
                                                    "billion"), card["subtitle"])
        self.assertTrue(card["why"].startswith("The months are ranked by the value put in place in each month, not seasonally adjusted"))
        low = self.ask("In which month of 2018 was US data center construction spending lowest, seasonally adjusted?")["subtitle"]
        self.assertTrue(low.startswith("In 2018, US private spending on data center construction was lowest in March, at a seasonally adjusted "
                                       "annual rate of USD 12.0 billion; highest in July, USD 30.0 billion"), low)

    def test_a_year_not_whole_is_refused_by_name_and_the_year_answer_is_as_before(self):
        self.assertIn("this answer ranks the months of a whole year",
                      self.ask("In which month of 2019 did US data center construction spending peak?").get("refusal") or "")
        card = self.ask("How much was spent on US data center construction in 2018?")
        self.assertNotIn("peak_month", card["numbers"])
        self.assertTrue(card["subtitle"].endswith("(the question names 2018 alone, so it is set against the year before)"))


if __name__ == "__main__":
    unittest.main()
