"""Chain 910 (session 23023): what the third thirty of decision questions taught three answers.

The third thirty (warehouse/analysis/research/thirty_c_c910.json) are new decision questions, written before any table
was opened for them; no answer had been written or mended for them. Of the 19 the branch answered at first asking, 17
were the question asked. Pinned here:

  x07  "Which three states have the most solar generating capacity operating?" was given the country's total
  y01  "What did a 4-hour battery in ERCOT earn per MW in total over the last twelve months?" was given the lowest and
       highest month, the sum in the second paragraph
  y03  "What did ECRS pay on average in ERCOT's day-ahead market in 2024?" was refused because the year before, which the
       answer sets beside it, is not held whole: one year named is now given alone, and the card says why

The reserve price table is the MADE-UP one of tests/test_session23011_research_ercot_as_price_year.py (ECRS: 2025 whole at
1.5, 2024 from 10 June), read here by path. RESEARCH_GENERAL is set to off for each test and put back after.
"""
import importlib.util
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_month_revenue as months  # noqa: E402
import q_ercot_as_price_year as reserve  # noqa: E402
from research_common import NoData  # noqa: E402


def helper(name):
    spec = importlib.util.spec_from_file_location("c910_helper_" + name, os.path.join(ROOT, "tests", name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def name(self, question):
        m, _ = engine.pick(question)
        return m.NAME if m is not None else None


class ARankingOfStates(General):
    def test_the_generator_card_does_not_take_it(self):
        for q in ("Which three states have the most solar generating capacity operating?", "Which states have the most wind capacity?",
                  "Rank the states by nuclear capacity operating."):
            self.assertNotEqual(self.name(q), "capacity_by_technology", q)

    def test_one_place_is_still_its_question(self):
        self.assertEqual(self.name("How many MW of solar generators were operating in Texas in the latest month EIA-860M lists?"), "capacity_by_technology")
        self.assertEqual(self.name("How many MW of nuclear generators were operating in the United States in the latest month?"), "capacity_by_technology")


class TheSumAskedFor(General):
    def rows(self):      # MADE UP: three months
        return [{"month": m, "grid": "ERCOT", "hub": "HB_HUBAVG", "strategy": "foresight", "duration_hours": 4, "revenue_total_usd_per_mw": v,
                 "revenue_energy_usd_per_mw": v, "revenue_ancillary_usd_per_mw": 0.0, "days_held": 30, "days_in_month": 30, "table": months.TABLES[0],
                 "read": "2026-01-05T00:00:00Z"} for m, v in (("2025-04", 2500.0), ("2025-05", 3000.0), ("2025-06", 9000.0))]

    def sentence(self, total):
        rows = self.rows()
        meta = {"duration": 4, "strategy": "foresight", "hub_words": "ERCOT's hub average (HB_HUBAVG)", "grid": "ERCOT", "after": [], "unsaid": [], "total": total}
        return months.card(rows, meta, months.numbers(rows))["subtitle"]

    def test_in_total_leads_with_the_sum(self):
        self.assertEqual(self.sentence(True), "A modeled 4-hour battery at ERCOT's hub average (HB_HUBAVG) earned USD 14,500 per MW in total over the 3 months from "
                                              "April 2025 to June 2025, with perfect foresight; the lowest month was USD 2,500 per MW (April 2025) and the highest "
                                              "USD 9,000 (June 2025)")

    def test_each_month_is_the_range_as_before(self):
        self.assertTrue(self.sentence(False).startswith("A modeled 4-hour battery at ERCOT's hub average (HB_HUBAVG) earned between USD 2,500 per MW (April 2025)"))


class OneYearAlone(General):
    @classmethod
    def setUpClass(cls):
        cls.h = helper("test_session23011_research_ercot_as_price_year")
        cls.dir = tempfile.TemporaryDirectory()
        cls.h.write_table(cls.dir.name)

    @classmethod
    def tearDownClass(cls):
        cls.dir.cleanup()

    def ask(self, question):
        with tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.dir.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_one_year_named_whose_year_before_is_not_whole_is_given_alone(self):
        card = self.ask("What did ECRS pay on average in ERCOT's day-ahead market in 2025, in dollars per MW per hour?")
        self.assertEqual(card["id"], "ercot_as_price_year", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["year_b"], n["mean_b"], n["days_b"]), (2025, 1.5, 365))
        self.assertNotIn("year_a", n)
        self.assertNotIn("change_usd", n)
        self.assertTrue(card["subtitle"].startswith("ERCOT Contingency Reserve Service (ECRS) in ERCOT's day-ahead market paid an average of USD 1.50 per MW per "
                                                    "hour in 2025; 2024 is held for 205 of its 366 days (lacking 1 January to 9 June 2024), so no year is set "
                                                    "beside it"), card["subtitle"])
        self.assertIn("the year before is not held whole, so it is given alone", card["answers"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertEqual({x["key"] for x in card["reproduced"]["python"]}, set(n))

    def test_two_years_named_with_one_not_whole_are_still_refused(self):
        with self.assertRaises(NoData) as e:
            reserve.compute(self.dir.name, question="What did ECRS pay on average in ERCOT's day-ahead market in 2025 against 2024?")
        self.assertIn("is not held for every day of 2024", str(e.exception))

    def test_a_year_not_held_whole_itself_is_still_refused(self):
        with self.assertRaises(NoData) as e:
            reserve.compute(self.dir.name, question="What did ECRS pay on average in ERCOT's day-ahead market in 2024?")
        self.assertIn("is not held for every day of 2024", str(e.exception))

    def test_two_whole_years_are_as_before(self):
        card = self.ask("What did regulation up pay on average in ERCOT in 2025 against 2024, in dollars per MW per hour?")
        self.assertEqual((card["numbers"]["year_a"], card["numbers"]["year_b"]), (2024, 2025))
        self.assertIn("against USD", card["subtitle"])


if __name__ == "__main__":
    unittest.main()
