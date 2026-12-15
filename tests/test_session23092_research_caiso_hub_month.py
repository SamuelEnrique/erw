"""Session 23092 (chain 910): the CAISO hub price answer names the month asked (the eleventh thirty's mb08).

"Which month of 2025 had the lowest average day-ahead price at CAISO's SP15 hub?" was given the year's hours below zero, its highest and
lowest hour and its mean, and no month. Asked which month (or the cheapest, the dearest, each month), the first sentence now names the
month with the lowest and the month with the highest mean of its hours, the superlative asked first, or the month with the most hours below
zero when those are asked; a month is ranked only when 99 percent of its hours are held, and the earliest month wins a tie, which is
counted. A month asked by its single highest hour is the year's card, which names that hour's day. "day-ahead", with its hyphen, now
reaches the answer's third word group (engine.words keeps a hyphen).

Pinned on test 23039's MADE-UP table (every price invented). 2017: 10 in every hour, the first 60 hours of July lacking. 2018: 20 outside
the summer; June, July and August 50, but -5 at 12:00 every day and 0 at 13:00 on 1 June. 2019: 30 outside the summer, 80 in it.
By hand, 2018: June (30 x -5 + 1 x 0 + 689 x 50) / 720 = 47.6389; July and August (31 x -5 + 713 x 50) / 744 = 47.7083; the other nine
months 20. No warehouse table, no network and no model: RESEARCH_GENERAL is set to off for each test and put back after it.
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
import q_hub_price_year as hub  # noqa: E402
from test_session23039_research_hub_summer import write  # noqa: E402

JUNE = round((30 * -5.0 + 0.0 + 689 * 50.0) / 720, 4)
JULY = round((31 * -5.0 + 713 * 50.0) / 744, 4)


def quiet(*_):
    return None


class TheMonth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def ask(self, question):
        with tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=quiet)

    def test_the_lowest_month_leads_with_its_ties_counted(self):
        card = self.ask("Which month of 2018 had the lowest average day-ahead price at CAISO's SP15 hub?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["month_min"], n["month_min_usd"], n["month_min_count"]), ("2018-01", 20.0, 9))
        self.assertEqual((n["month_max"], n["month_max_usd"], n["month_max_count"]), ("2018-07", JULY, 2))
        self.assertEqual(n["months_ranked"], 12)
        self.assertTrue(card["subtitle"].startswith(
            "In 2018, the month with the lowest mean day-ahead price at CAISO's SP15 hub was January 2018, USD 20.00 per MWh "
            "(the earliest of 9 months at that mean); the highest, July 2018, USD 47.71 per MWh (the earliest of 2 months at that mean)"),
            card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_the_dearest_month_leads_when_it_is_asked(self):
        card = self.ask("What was the dearest month of 2019 at SP15, by day-ahead price?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        self.assertTrue(card["subtitle"].startswith(
            "In 2019, the month with the highest mean day-ahead price at CAISO's SP15 hub was June 2019, USD 80.00 per MWh "
            "(the earliest of 3 months at that mean); the lowest, January 2019, USD 30.00 per MWh"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_the_month_with_the_most_hours_below_zero(self):
        card = self.ask("Which month of 2018 had the most hours of negative day-ahead prices at SP15?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        self.assertTrue(card["subtitle"].startswith(
            "In 2018, the month with the most hours of a day-ahead price below zero at CAISO's SP15 hub was July 2018, 31 hours "
            "(the earliest of 2 months with that many), of 92 in the 12 months ranked"), card["subtitle"])
        self.assertEqual(card["numbers"]["month_most_negative_hours"], 31)

    def test_a_month_under_99_percent_is_not_ranked_and_is_named(self):
        card = self.ask("Which month of 2017 had the lowest average day-ahead price at SP15?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        self.assertEqual(card["numbers"]["months_ranked"], 11)
        self.assertIn("not ranked, under 99 percent of their hours held: July 2017", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_no_month_asked_is_the_year_as_before(self):
        for q in ("What was the average day-ahead price at SP15 in 2018?",
                  "In which month of 2018 did SP15's highest single hour of day-ahead price fall?"):
            card = self.ask(q)
            self.assertEqual(card["id"], hub.NAME, q)
            self.assertTrue(card["subtitle"].startswith("In 2018, the day-ahead price at CAISO's SP15 hub was below zero"), card["subtitle"])
        self.assertEqual(hub.month_asked("What was the average day-ahead price at SP15 in 2018?"), {})

    def test_the_months_of_a_summer(self):
        card = self.ask("Which month of the summer of 2018 was cheapest at SP15 for day-ahead power?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["month_min"], n["month_min_usd"], n["months_ranked"]), ("2018-06", JUNE, 3))


if __name__ == "__main__":
    unittest.main()
