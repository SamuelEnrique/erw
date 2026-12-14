"""Chain 910 (session 23013): what the second twenty of near neighbours taught three answers.

The second twenty (warehouse/analysis/research/twenty_b_c910.json) were written before the engine was run on any of them.
Three were given a neighbouring answer and a fourth (m14) the right figures in the wrong order; each is pinned here.

  m02  "the evening premium at ERCOT's West hub" was given the bus average's premium (premium_years_count). The table
       holds the four trading hubs, the hub average and the bus average, so the hub named is now read; a zone, a node or
       a region of Texas is refused
  m04  "each of the last five winters" was given calendar years (spot_price_years)
  m11  "MW of solar ... at the end of each of the last five years" was given the latest month (capacity_by_technology)

The table of the first is MADE UP in a temporary folder (invented premiums). RESEARCH_GENERAL is set to off for each
test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_premium_years_count as prem  # noqa: E402
import q_spot_price_years as spot  # noqa: E402
from research_common import NoData  # noqa: E402

# made-up premiums by hub and year, USD per MWh
BUS = {2026: 12.5, 2027: 9.0, 2028: 10.0, 2029: 10.01, 2030: 30.0}
WEST = {2026: 1.0, 2027: 2.0, 2028: 3.0, 2029: 40.0, 2030: 5.0}


def table(folder):
    with open(os.path.join(folder, "ercot_peak_premium_annual.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): the ERCOT peak premium by year and hub\n# Retrieved: 20320105T000000Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,retrieved_at\n")
        for hub, vals in (("HB_BUSAVG", BUS), ("HB_WEST", WEST)):
            for y, v in vals.items():
                days = 366 if y % 4 == 0 else 365
                f.write(f"ercot:{hub},peak_minus_midday_median,{y}-01-01T06:00:00Z,{v},2032-01-05T00:00:00Z\n")
                f.write(f"ercot:{hub},n_intervals,{y}-01-01T06:00:00Z,{days * 96},2032-01-05T00:00:00Z\n")


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old


class TheHubNamed(General):
    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_west_hub_is_read_from_the_question(self):
        card = self.ask("In how many of the last five years was the evening premium at ERCOT's West hub above 10 dollars per MWh?")
        self.assertEqual(card["id"], "premium_years_count", card.get("refusal"))
        self.assertEqual(card["numbers"]["years_counted"], 1)                    # 40.0 in 2029 alone; the bus average would give 3
        self.assertIn("at ERCOT's West hub", card["subtitle"])
        self.assertIn("(HB_WEST)", card["why"])
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertNotIn("HB_BUSAVG", card["csv_text"].split("\n", 12)[-1])     # only the hub asked is in the rows

    def test_no_hub_named_is_the_bus_average_and_said(self):
        card = self.ask("In how many of the last five whole years was the Texas evening premium above 10 dollars per MWh?")
        self.assertEqual(card["numbers"]["years_counted"], 3)
        self.assertIn("at ERCOT's bus average", card["subtitle"])
        self.assertIn("No hub was named", card["answers"])

    def test_the_words_that_name_a_hub(self):
        self.assertEqual(prem._hub("the premium at ERCOT's West hub"), ("HB_WEST", True))
        self.assertEqual(prem._hub("the premium at the Houston hub's prices"), ("HB_HOUSTON", True))
        self.assertEqual(prem._hub("the premium at ERCOT's hub average"), ("HB_HUBAVG", True))
        self.assertEqual(prem._hub("the Texas evening premium"), ("HB_BUSAVG", False))

    def test_a_zone_a_node_and_a_region_are_refused_and_two_hubs_too(self):
        for question in ("the evening premium in ERCOT's Houston load zone", "the Texas evening premium at a node near Midland", "the evening premium in West Texas"):
            with self.assertRaises(NoData) as e:
                prem._hub(question)
            self.assertIn("four trading hubs", str(e.exception), question)
        with self.assertRaises(NoData):
            prem._hub("the premium at ERCOT's West hub and its North hub")


class ASeasonIsNotAYear(General):
    def test_winters_quarters_and_months_are_refused_before_any_table(self):
        for question, word in (("What did Henry Hub average in each of the last five winters?", "winters"),
                               ("What did WTI crude average in each quarter of the last three years?", "quarter"),
                               ("What did Brent crude average in each month of the last two years?", "month")):
            with self.assertRaises(NoData) as e:
                spot.compute("a folder that does not exist", question)
            self.assertIn(word, str(e.exception), question)
            self.assertIn("whole calendar years", str(e.exception), question)

    def test_the_thirty_s_question_names_no_such_part(self):
        self.assertIsNone(spot.NOT_A_YEAR.search("what did henry hub average in each of the last five whole years, and what was the largest change from one year to the next?"))


class ARunOfYearEnds(General):
    def test_the_latest_month_card_does_not_take_it(self):
        mod, _ = engine.pick("How many MW of solar were operating in the United States at the end of each of the last five years?")
        self.assertTrue(mod is None or mod.NAME != "capacity_by_technology")

    def test_it_keeps_the_latest_month_s_question(self):
        mod, _ = engine.pick("How many MW of solar generators were operating in Texas in the latest month of EIA-860M?")
        self.assertIsNotNone(mod)
        self.assertEqual(mod.NAME, "capacity_by_technology")


class AShareOfTheMW(General):
    """m14: "what share of the MW reached operation" was led by the share of the projects; the MW shares sat in the second
    paragraph. The rows are MADE UP: one project of 100 MW operating, three of 300 MW withdrawn."""

    def rows(self):
        made = [("operating", 100.0)] + [("withdrawn", 300.0)] * 3
        return [{"status": s, "mw": mw, "hybrid": 0, "unsplit": 0} for s, mw in made]

    def sentence(self, by_mw):
        import q_queue_outcomes as outcomes
        rows = self.rows()
        meta = {"grid": "ERCOT", "words": "ERCOT", "fuel": None, "year": None, "no_year": 0, "by_mw": by_mw, "tables": [], "asks": ""}
        return outcomes.card(rows, meta, outcomes.numbers(rows))["subtitle"]

    def test_the_megawatts_lead_when_the_megawatts_are_asked(self):
        s = self.sentence(True)
        self.assertTrue(s.startswith("Of the 1,000 MW of projects that had left ERCOT's interconnection queue"), s)
        self.assertIn("10.0% had reached operation and 90.0% had withdrawn, by MW", s)
        self.assertIn("by count, 25.0% and 75.0% of 4 projects", s)

    def test_the_count_leads_otherwise(self):
        s = self.sentence(False)
        self.assertTrue(s.startswith("Of the 4 projects that had left ERCOT's interconnection queue"), s)
        self.assertIn("25.0% had reached operation and 75.0% had withdrawn", s)
        self.assertNotIn("by MW", s)

    def test_the_words_that_ask_for_megawatts(self):
        import q_queue_outcomes as outcomes
        self.assertTrue(outcomes.BY_MW.search("of the projects that have left the southwest power pool's interconnection queue, what share of the mw reached operation?"))
        self.assertTrue(outcomes.BY_MW.search("of the battery capacity that has left caiso's interconnection queue, what share reached operation?"))
        self.assertIsNone(outcomes.BY_MW.search("of the projects that have left ercot's interconnection queue, what share reached operation and what share withdrew?"))


if __name__ == "__main__":
    unittest.main()
