"""Chain 910 (session 23019): what the second thirty of decision questions taught seven answers.

The second thirty (warehouse/analysis/research/thirty_b_c910.json) are new decision questions in a developer's, a lender's,
a large-load buyer's and a venture investor's words, written before any table was opened for them. Pinned here:

  w02  LNG "in 2025, against 2024" was refused as two years by an answer that gives a year against the year before
  d08  "which county in Texas has the most battery storage" was given the state's total
  n05  CAISO's hubs can be set side by side; w06 the battery fleet's balancing areas too
  d06  curtailment "in each month of 2025" was given the year's total: the range of the twelve now leads
  n01  "in how many of the last twelve months did a battery earn less than 3,000 dollars per MW" was given the lowest and
       highest month: the months against a level are now counted
  d05  "what share of the projects that entered the queue in 2019 have reached operation" was given the share of those
       that had left: asked of those that entered, the shares are of all that entered

Every table and row here is MADE UP. RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_fleet_years as fleet  # noqa: E402
import q_battery_month_revenue as months  # noqa: E402
import q_curtailment_year as curt  # noqa: E402
import q_hub_price_year as hub  # noqa: E402
import q_lng_exports as lng  # noqa: E402
import q_queue_outcomes as outcomes  # noqa: E402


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


class TwoYearsInARow(General):
    # MADE UP: 100 a month in 2022 and 2024, 150 a month in 2025; 2023 is not held
    def table(self, folder):
        with open(os.path.join(folder, lng.TABLES[0] + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20260105T000000Z (UTC) by a test\nentity,variable,ts_utc,value,node,unit,retrieved_at\n")
            for y, v in ((2022, 100), (2024, 100), (2025, 150)):
                for m in range(1, 13):
                    f.write(f"{lng.TOTAL},export_volume,{y}-{m:02d}-01T00:00:00Z,{v},U.S. Liquefied Natural Gas Exports,MMcf,2026-01-05T00:00:00Z\n")

    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            self.table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_later_year_against_the_year_before_is_answered(self):
        card = self.ask("How much liquefied natural gas did the United States export in 2025, against 2024?")
        self.assertEqual(card["id"], "lng_exports_month", card.get("refusal"))
        self.assertIn("In 2025", card["subtitle"])
        self.assertIn("on 2024", card["subtitle"])
        self.assertIn("50.0%", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_two_years_apart_are_still_refused_by_name(self):
        card = self.ask("How much liquefied natural gas did the United States export in 2025, against 2022?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("more than one year", card["refusal"])


class APlaceTheAnswersDoNotRead(General):
    def test_a_county_is_not_given_the_state(self):
        self.assertNotIn(self.name("Which county in Texas has the most battery storage operating?"), ("battery_capacity", "capacity_by_technology"))
        self.assertNotIn(self.name("How many MW of solar generators were operating in Kern County in California?"), ("battery_capacity", "capacity_by_technology"))

    def test_the_state_is_still_read(self):
        self.assertEqual(self.name("How many MW of battery storage were operating in Texas in the latest month?"), "battery_capacity")


class TwoMoreAnswersSideBySide(General):
    def test_caiso_s_hubs(self):
        q = "What was the average day-ahead price at CAISO's NP15 hub in 2025, against SP15?"
        self.assertEqual(self.name(q), "hub_price_year")
        self.assertEqual([lab for lab, _ in engine.sides_named(q, hub)], ["NP15", "SP15"])
        self.assertEqual(hub.SIDE_NUMBER(q, {"year": "2025"}, {})[0], "mean_usd")
        self.assertEqual(hub.SIDE_NUMBER("In how many hours of 2025 was the day-ahead price at CAISO's SP15 hub below zero?", {"year": "2025"}, {})[0], "negative_hours")

    def test_the_battery_fleet_s_areas(self):
        q = "How many MW of battery storage were operating in ERCOT at the end of each of the last three years, against CAISO?"
        self.assertEqual(self.name(q), "battery_fleet_years")
        self.assertEqual(len(engine.sides_named(q, fleet)), 2)
        self.assertEqual(fleet.SIDE_NUMBER(q, {}, {"last_year": 2025, "last_mw": 1.0}), ("last_mw", "Battery storage operating at the end of 2025", "MW", 0))


class EachMonthOfAYear(General):
    def rows(self):      # MADE UP: three months of a year, solar only
        return [{"role": "year", "grid": "CAISO", "month": m, "fuel": "solar", "mwh": v, "table": curt.TABLES[0], "read": "2026-01-05T00:00:00Z"}
                for m, v in (("2025-01", 20.0), ("2025-02", 10.0), ("2025-03", 30.0))]

    def sentence(self, each):
        rows = self.rows()
        meta = {"name": "CAISO", "year": "2025", "before": "2024", "kind": "the year named", "what": "solar", "each": each}
        return curt.card(rows, meta, curt.numbers(rows))

    def test_the_range_of_the_months_leads_and_the_months_follow(self):
        words = self.sentence(True)
        self.assertEqual(words["subtitle"], "In each month of 2025, CAISO curtailed solar: from 10 MWh in 2025-02 to 30 MWh in 2025-03, 60 MWh over the year")
        self.assertIn("By month, MWh: 2025-01 20; 2025-02 10; 2025-03 30.", words["why"])

    def test_the_year_s_sentence_is_as_before_when_each_month_is_not_asked(self):
        words = self.sentence(False)
        self.assertTrue(words["subtitle"].startswith("In 2025, CAISO curtailed 60 MWh of solar"), words["subtitle"])
        self.assertNotIn("By month", words["why"])

    def test_the_smallest_month_is_a_number_of_the_card(self):
        n = curt.numbers(self.rows())
        self.assertEqual((n["low_month"], n["low_month_mwh"], n["top_month"], n["top_month_mwh"]), ("2025-02", 10, "2025-03", 30))
        self.assertIn("low_month_mwh", curt.PY)


class TheMonthsAgainstALevel(General):
    def test_the_words_that_set_a_level(self):
        self.assertEqual(months._level("did a 2-hour battery in ERCOT earn less than 3,000 dollars per MW?"), ("below", 3000.0))
        self.assertEqual(months._level("earn at least 5,000 dollars per MW on the day-ahead schedule"), ("at or above", 5000.0))
        self.assertEqual(months._level("earn more than $7,500 per MW"), ("above", 7500.0))
        for q in ("What did a 2-hour battery in ERCOT earn per MW over the last 12 months?", "a battery of more than 2 hours", ""):
            self.assertIsNone(months._level(q), q)

    def rows(self, level=None):      # MADE UP: three months
        rows = [{"month": m, "grid": "ERCOT", "hub": "HB_HUBAVG", "strategy": "foresight", "duration_hours": 2, "revenue_total_usd_per_mw": v,
                 "revenue_energy_usd_per_mw": v, "revenue_ancillary_usd_per_mw": 0.0, "days_held": 30, "days_in_month": 30, "table": months.TABLES[0],
                 "read": "2026-01-05T00:00:00Z"} for m, v in (("2025-04", 2500.0), ("2025-05", 3000.0), ("2025-06", 9000.0))]
        if level:
            for r in rows:
                r["way"], r["level_usd_per_mw"] = level
        return rows

    def test_below_is_strict_and_the_months_counted_are_named(self):
        rows = self.rows(("below", 3000.0))
        n = months.numbers(rows)
        self.assertEqual((n["months_counted"], n["level_usd_per_mw"]), (1, 3000))           # 3,000 itself is not below 3,000
        meta = {"duration": 2, "strategy": "foresight", "hub_words": "ERCOT's hub average (HB_HUBAVG)", "grid": "ERCOT", "after": [], "unsaid": []}
        sub = months.card(rows, meta, n)["subtitle"]
        self.assertTrue(sub.startswith("A modeled 2-hour battery at ERCOT's hub average (HB_HUBAVG) earned below USD 3,000 per MW in 1 of the 3 months from April 2025 "
                                       "to June 2025, with perfect foresight: April 2025 (USD 2,500); the lowest month was USD 2,500 per MW"), sub)
        self.assertEqual(months.numbers(self.rows(("at or below", 3000.0)))["months_counted"], 2)

    def test_no_level_is_the_card_it_was(self):
        n = months.numbers(self.rows())
        self.assertNotIn("months_counted", n)
        meta = {"duration": 2, "strategy": "foresight", "hub_words": "ERCOT's hub average (HB_HUBAVG)", "grid": "ERCOT", "after": [], "unsaid": []}
        self.assertTrue(months.card(self.rows(), meta, n)["subtitle"].startswith("A modeled 2-hour battery at ERCOT's hub average (HB_HUBAVG) earned between USD 2,500"))

    def test_the_python_text_counts_from_the_csv(self):
        self.assertIn('print("months_counted=%d" % hit.sum())', months.PY)


class OfThoseThatEntered(General):
    def rows(self):      # MADE UP: four requests of one year of entry
        return [{"status": s, "mw": 100.0, "hybrid": 0, "unsplit": 0} for s in ("operating", "withdrawn", "withdrawn", "active")]

    def sentence(self, of_entered):
        rows = self.rows()
        meta = {"grid": "CAISO", "words": "CAISO", "fuel": "solar", "year": 2019, "no_year": 0, "by_mw": False, "of_entered": of_entered, "tables": [], "asks": ""}
        return outcomes.card(rows, meta, outcomes.numbers(rows))["subtitle"]

    def test_the_shares_are_of_all_that_entered(self):
        n = outcomes.numbers(self.rows())
        self.assertEqual((n["entered"], n["operating_of_entered_pct"], n["withdrawn_of_entered_pct"], n["still_of_entered_pct"]), (4, 25, 50, 25))
        self.assertEqual(self.sentence(True), "Of the 4 solar projects that entered CAISO's interconnection queue in 2019, 25.0% had reached operation by the end of 2025, "
                                              "50.0% had withdrawn and 25.0% were still active or suspended (Berkeley Lab's Queued Up file)")

    def test_asked_of_those_that_left_the_sentence_is_as_before(self):
        s = self.sentence(False)
        self.assertTrue(s.startswith("Of the 3 solar projects that entered CAISO's interconnection queue in 2019 and had left by the end of 2025, 33.3% had reached"), s)

    def test_the_python_text_prints_the_shares_of_those_that_entered(self):
        for key in ("entered=", "operating_of_entered_pct=", "withdrawn_of_entered_pct=", "still_of_entered_pct="):
            self.assertIn(key, outcomes.PY)


if __name__ == "__main__":
    unittest.main()
