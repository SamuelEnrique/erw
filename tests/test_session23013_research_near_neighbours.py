"""Chain 910 (session 23013): what the twenty near neighbours of the thirty taught the new answers.

The twenty (warehouse/analysis/research/twenty_c910.json) were written after the ten answers of this chain were built
and before the engine was run on any of them. Four were given a neighbouring answer; each is pinned here as a refusal
that names what was asked. No table is read: each refusal comes before the first read. RESEARCH_GENERAL is set to off
for each test and put back after.

  n02  "last summer" was given the last twelve months (flat_load_dollars_tons)
  n03  "at the marginal rate" went to no answer; it is now refused by name (flat_load_dollars_tons)
  n08  "how long do projects wait today" was given the finished projects' time (interconnection_time_grids)
  n10  "at ERCOT's West hub" was given the hub average's modeled revenue (battery_month_revenue)
  n20  "in each month of 2025" was given the year's mean (spot_price_day)
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_month_revenue as bmr  # noqa: E402
import q_battery_spread_hubs as bsh  # noqa: E402
import q_flat_load_dollars_tons as flat  # noqa: E402
import q_interconnection_time_grids as ictg  # noqa: E402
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


class ASpanTheFlatLoadAnswerDoesNotRead(General):
    def test_a_season_a_quarter_a_week_and_this_year_are_refused_before_any_table(self):
        for question, word in (("What would a flat 100 MW load have paid for day-ahead energy in ERCOT last summer?", "summer"),
                               ("What did a flat 100 MW load pay for day-ahead energy in CAISO in the third quarter?", "quarter"),
                               ("What did a flat 100 MW load pay for day-ahead energy in SPP last week?", "week"),
                               ("What has a flat 100 MW load paid for day-ahead energy in ERCOT so far this year?", "so far"),
                               # session 23040: "each month" stood here as a span refused by name; the months are now read (flat.BY_MONTH), so its
                               # place is taken by "per month", a mean of the months, which the answer still does not give
                               ("What did a flat 100 MW load pay per month in ERCOT for day-ahead energy?", "per month")):
            self.assertEqual(engine.pick(question)[0].NAME, "flat_load_dollars_tons", question)
            with self.assertRaises(NoData) as e:
                flat.compute("a folder that does not exist", question)      # the refusal comes before the first read
            self.assertIn("a span this answer does not read", str(e.exception), question)
            self.assertIn(word, str(e.exception), question)
        # session 23040: the question that was refused for "each month" is still this answer's, and is read as asking for the months
        each = "What did a flat 100 MW load pay each month in ERCOT for day-ahead energy?"
        self.assertEqual(engine.pick(each)[0].NAME, "flat_load_dollars_tons")
        self.assertIsNone(flat.SPAN_NOT_READ.search(flat._words(each)))
        self.assertIsNotNone(flat.BY_MONTH.search(flat._words(each)))

    def test_the_marginal_rate_is_refused_by_name(self):
        question = "How many tons of CO2 did a flat 200 MW load carry in CAISO in 2024 at the marginal rate?"
        self.assertEqual(engine.pick(question)[0].NAME, "flat_load_dollars_tons")
        with self.assertRaises(NoData) as e:
            flat.compute("a folder that does not exist", question)
        self.assertIn("marginal", str(e.exception))
        self.assertIn("average rate", str(e.exception))

    def test_the_thirty_s_own_two_questions_name_no_such_span(self):
        for question in ("What would a flat 100 MW load have paid for energy at day-ahead prices over the last twelve months in ERCOT, against SPP and against CAISO?",
                         "How many tons of CO2 would a flat 300 MW load have caused in 2025 at ERCOT's average hourly rate, against SPP's and CAISO's?"):
            self.assertIsNone(flat.SPAN_NOT_READ.search(flat._words(question)), question)


class TheWaitOfARequestMadeToday(General):
    def test_today_is_refused_and_the_finished_projects_are_offered(self):
        with self.assertRaises(NoData) as e:
            ictg.read_question("How long do projects wait in the interconnection queue in ERCOT against CAISO today?")
        self.assertIn("is not held", str(e.exception))
        self.assertIn("reached operation", str(e.exception))

    def test_the_question_about_finished_projects_is_still_read(self):
        grids, fuel, year = ictg.read_question("How long did solar projects take from interconnection request to operation in ERCOT against CAISO?")
        self.assertEqual((grids, fuel, year), (["ERCOT", "CAISO"], "Solar", None))


class AHubTheBatteryModelIsNotRunAt(General):
    def test_another_hub_a_zone_or_a_node_is_refused(self):
        for question in ("What did a 2-hour battery at ERCOT's West hub earn per MW in each of the last twelve months?",
                         "What did a 2-hour battery in ERCOT's Houston load zone earn per MW in each of the last twelve months?",
                         "What did a 4-hour battery at CAISO's NP15 earn per MW in each of the last twelve months?",
                         "What did a 2-hour battery at a node in West Texas earn per MW in each of the last twelve months?"):
            with self.assertRaises(NoData) as e:
                bmr.read_question(question)
            self.assertIn("hub average (HB_HUBAVG)", str(e.exception), question)

    def test_the_grid_alone_is_still_read(self):
        got = bmr.read_question("What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months, and how far was the lowest month below the highest?")
        self.assertEqual(got[0], "ercot")


class EachMonthIsNotAYear(General):
    def test_the_day_card_does_not_take_a_run_of_months(self):
        mod, _ = engine.pick("What did Henry Hub average in each month of 2025?")
        self.assertTrue(mod is None or mod.NAME != "spot_price_day")

    def test_the_day_card_keeps_its_own_questions(self):
        for question in ("What was the spot price of Henry Hub natural gas on the latest trading day held, against a year before?",
                         "What did WTI average in March 2026?", "What did Henry Hub average in 2025?"):
            mod, _ = engine.pick(question)
            self.assertIsNotNone(mod, question)
            self.assertEqual(mod.NAME, "spot_price_day", question)


class OneHourIsSaidInTheSingular(General):
    def test_the_words(self):
        self.assertEqual(bsh._ends(1), "the dearest and the cheapest real-time hour")
        self.assertEqual(bsh._ends(4), "the 4 dearest and the 4 cheapest real-time hours")


if __name__ == "__main__":
    unittest.main()
