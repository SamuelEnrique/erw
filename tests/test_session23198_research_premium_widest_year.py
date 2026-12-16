"""Chain 910 (session 23198): the year the Texas evening premium was widest (or narrowest), the whole years ranked (the seventeenth thirty's
sd04, "In which year was the evening price premium in Texas at its widest, and how wide was it?", refused for naming no year).

On session 23013's MADE-UP ercot_peak_premium_annual, its premiums moved ten years back (the engine refuses a year after today as a
forecast): at the bus average 2014 1.0, 2015 4.0, 2016 12.5, 2017 9.99, 2018 10.0, 2019 10.01, 2020 30.0, and 2021 99.0 in progress (too few
intervals, never ranked); another hub at 777, never read. So of the 7 whole years 2020 is widest and 2014 narrowest; since 2016, 2017 is
narrowest; from 2015 to 2019, 2016 is widest. No warehouse table, no network and no model.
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
import test_session23013_research_premium_years_count as t13  # noqa: E402


class WidestYear(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        with mock.patch.dict(t13.PREM, {y - 10: v for y, v in t13.PREM.items()}, clear=True):
            t13.table(cls.tmp.name, lacking=2021)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_every_whole_year(self):
        card = self.ask("In which year was the evening price premium in Texas at its widest, and how wide was it?")
        self.assertEqual(card.get("id"), "premium_years", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["years_ranked"], n["widest_year"], n["widest_usd_mwh"], n["narrowest_year"], n["narrowest_usd_mwh"]), (7, 2020, 30.0, 2014, 1.0))
        self.assertEqual(card["subtitle"], "Of the 7 whole years from 2014 to 2020, the Texas evening premium was widest in 2020, USD 30.00 per MWh; it "
                                           "was narrowest in 2014, USD 1.00")

    def test_since_and_a_span(self):
        sub = self.ask("Which year had the narrowest evening price premium in ERCOT since 2016?")["subtitle"]
        self.assertTrue(sub.startswith("Of the 5 whole years from 2016 to 2020, the Texas evening premium was narrowest in 2017, USD 9.99 per MWh"), sub)
        n = self.ask("From 2015 to 2019, in what year was the Texas evening premium highest?")["numbers"]
        self.assertEqual((n["widest_year"], n["years_ranked"]), (2016, 5))

    def test_a_year_in_progress_and_a_lone_year_are_refused(self):
        self.assertIn("2021 is not held for every one", self.ask("From 2018 to 2021, in which year was the Texas evening premium widest?").get("refusal") or "")
        self.assertIn("names a year without a span", self.ask("In which year was the evening price premium in Texas widest, 2018?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
