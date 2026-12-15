"""Chain 910 (session 23021): what the fifth twenty of near neighbours taught four answers.

The fifth twenty (warehouse/analysis/research/twenty_e_c910.json) were written and committed before the engine was run
on any of them, and aimed at what sessions 23019 and 23020 had added in the hour before. Eight were answered, two of
them the question asked. Pinned here:

  e05  "the highest real-time price ... in each month of 2025" was given the year's highest (ercot_hub_price)
  e06  "the second-highest real-time price" was given the highest
  e07  "how many times did the price reach the price cap" was given the year's means
  e10  "less than 3,000 dollars per MW from energy alone" was counted on energy and ancillary together (battery_month_revenue)
  e13  "what share of the MW that entered the queue in 2020 has reached operation" was given the MW of those that had left
  e14  "the solar projects that entered the queue in 2019 and withdrew" were given those that reached operation in 2019
  e12  "what share of the battery projects that entered the queue in 2021 are still active" went to no answer

The rows of the queue outcomes test are MADE UP. RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_ercot_hub_price as hub  # noqa: E402
import q_queue_outcomes as outcomes  # noqa: E402
from research_common import NoData  # noqa: E402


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


class OnePeriodIsNotEachPartOfIt(General):
    """The refusals are raised before any row is used; the folder holds one made-up interval so that the table can be read."""

    def refusal(self, question):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20260105T000000Z (UTC) by a test\nentity,variable,ts_utc,value,retrieved_at\n")
                for hubname in ("HB_HOUSTON", "HB_HUBAVG"):
                    for var in ("spp_dam", "spp_rtm"):
                        f.write(f"ercot:{hubname},{var},2025-06-01T05:00:00Z,20,2026-01-05T00:00:00Z\n")
            with self.assertRaises(NoData) as e:
                hub.compute(d, question=question)
            return str(e.exception)

    def test_each_month_a_rank_and_a_count_with_no_level_are_refused_by_name(self):
        self.assertIn('asks for "each month"', self.refusal("What was the highest real-time price at ERCOT's Houston hub in each month of 2025?"))
        self.assertIn("no other rank", self.refusal("What was the second-highest real-time price at ERCOT's hub average in 2025?"))
        self.assertIn("names no level in USD per MWh", self.refusal("How many times did the real-time price at ERCOT's hub average spike in 2025?"))

    def test_a_price_cap_is_not_taken(self):
        self.assertNotEqual(self.name("How many times did the real-time price at ERCOT's hub average reach the price cap in 2025?"), "ercot_hub_price")

    def test_a_count_with_a_level_and_the_highest_are_still_taken(self):
        for q in ("In how many hours of 2025 was ERCOT's real-time price at the hub average above 1,000 dollars per MWh?",
                  "What was the highest real-time price at ERCOT's hub average in 2025, and on what day?",
                  "In how many hours of 2025 was the real-time price at ERCOT's West hub below zero?"):
            self.assertEqual(self.name(q), "ercot_hub_price", q)


class TwoMoreAnswersLeaveAWording(General):
    def test_energy_alone_is_not_counted_on_the_whole_revenue(self):
        self.assertNotEqual(self.name("In how many of the last twelve months did a 2-hour battery in ERCOT earn less than 3,000 dollars per MW from energy alone?"),
                            "battery_month_revenue")
        self.assertEqual(self.name("In how many of the last twelve months did a 2-hour battery in ERCOT earn less than 3,000 dollars per MW?"),
                         "battery_month_revenue")

    def test_the_time_to_operation_is_not_given_to_projects_that_withdrew_or_to_a_year_of_entry(self):
        for q in ("How long did the solar projects that entered CAISO's interconnection queue in 2019 and withdrew stay in the queue?",
                  "How long did projects that entered ERCOT's interconnection queue in 2018 take to reach operation?"):
            self.assertNotEqual(self.name(q), "interconnection_time", q)
        self.assertEqual(self.name("How long did projects take from interconnection request to commercial operation in ERCOT?"), "interconnection_time")


class TheSharesOfThoseThatEnteredByMW(General):
    def rows(self):      # MADE UP: one year of entry; 100 MW operating, 300 and 400 MW withdrawn, 200 MW active
        return [{"status": s, "mw": mw, "hybrid": 0, "unsplit": 0} for s, mw in (("operating", 100.0), ("withdrawn", 300.0), ("withdrawn", 400.0), ("active", 200.0))]

    def test_by_megawatts_of_all_that_entered(self):
        rows = self.rows()
        n = outcomes.numbers(rows)
        self.assertEqual((n["entered_mw"], n["operating_mw_of_entered_pct"], n["withdrawn_mw_of_entered_pct"], n["still_mw_of_entered_pct"]), (1000, 10, 70, 20))
        meta = {"grid": "CAISO", "words": "CAISO", "fuel": None, "year": 2020, "no_year": 0, "by_mw": True, "of_entered": True, "tables": [], "asks": ""}
        self.assertEqual(outcomes.card(rows, meta, n)["subtitle"],
                         "Of the 1,000 MW of projects that entered CAISO's interconnection queue in 2020, 10.0% had reached operation by the end of 2025, 70.0% had "
                         "withdrawn and 20.0% were still active or suspended, by MW; by count, 25.0%, 50.0% and 25.0% of 4 projects (Berkeley Lab's Queued Up file)")
        for key in ("entered_mw=", "operating_mw_of_entered_pct=", "withdrawn_mw_of_entered_pct=", "still_mw_of_entered_pct="):
            self.assertIn(key, outcomes.PY)

    def test_asked_of_those_that_left_by_megawatts_it_is_as_before(self):
        rows = self.rows()
        meta = {"grid": "CAISO", "words": "CAISO", "fuel": None, "year": None, "no_year": 0, "by_mw": True, "of_entered": False, "tables": [], "asks": ""}
        s = outcomes.card(rows, meta, outcomes.numbers(rows))["subtitle"]
        self.assertTrue(s.startswith("Of the 800 MW of projects that had left CAISO's interconnection queue by the end of 2025, 12.5% had reached operation"), s)

    def test_still_active_is_a_question_of_this_answer(self):
        self.assertEqual(self.name("What share of the battery projects that entered ERCOT's interconnection queue in 2021 are still active?"), "queue_outcomes")


if __name__ == "__main__":
    unittest.main()
