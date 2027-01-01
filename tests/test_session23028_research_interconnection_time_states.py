"""Chain 910 (session 23028): the Research answer interconnection_time_states, connection waits by state and by county.

warehouse/analysis/research/q_interconnection_time_states.py: how long projects took from interconnection request to
operation, the states ranked, one to three states named, the counties of one state ranked, or one county named.

The table is MADE UP in a temporary folder (invented projects, months and counties; 100 MW each):
  Arizona (West), solar, 2029: 12 projects, months 100, 110 ... 210 (median 155; quartiles 127.5 and 182.5)
      counties: "St. Made" 100, 110, 120 and "St Made" 130, 140 (one county written two ways: 5 projects, median 120),
      Gamma 150 ... 200 (6 projects, median 175), Delta 210 (1 project, under the county floor of 5)
  Texas (ERCOT), solar, 2029: 10 projects, months 10 ... 100 (median 55): Alpha 10 ... 50, Beta 60 ... 100
  Texas (ERCOT), solar, 2020: 10 projects of 777 months, outside the five latest years (2025 to 2029)
  Kansas (SPP), wind, 2029: 10 projects, months 1 ... 10 (median 5.5): Kappa 1 ... 6, Lambda 7 ... 10
  Georgia (Southeast), solar, 2029: 4 projects (under the state floor of 10)
  no state (ERCOT), solar, 2029: 2 projects; state MX (CAISO): 1 project (no US state)
  Virginia (PJM): 12 projects of 999 months, and Texas (MISO): 3 of 888 months: regions the answer never reads
so over the five latest years the answer reads 39 projects in 4 states; three reach the floor: Arizona 155, Texas 55,
Kansas 5.5.

Pinned: the pick for three wordings, the three questions it was written for and its neighbours (no table needed); the
numbers on the made-up table, the Python file reprinting every one of them, and the refusals by name.
RESEARCH_GENERAL is set to off for each test and put back after.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest

# Session 49400 (chain 1015): a year to come by the clock, as engine.pick counts it (the test named 2027 and failed on a
# clean copy of main from 00:00 UTC on 1 January 2027).
NEXT_YEAR = dt.datetime.now(dt.timezone.utc).year + 1

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_interconnection_time_states as mod  # noqa: E402
from research_common import NoData  # noqa: E402

# made-up projects: (grid, state, county, fuel, year of operation, months)
PROJECTS = ([("West", "AZ", "St. Made", "Solar", 2029, m) for m in (100, 110, 120)] + [("West", "AZ", "St Made", "Solar", 2029, m) for m in (130, 140)]
            + [("West", "AZ", "Gamma", "Solar", 2029, m) for m in (150, 160, 170, 180, 190, 200)] + [("West", "AZ", "Delta", "Solar", 2029, 210)]
            + [("ERCOT", "TX", "Alpha", "Solar", 2029, m) for m in (10, 20, 30, 40, 50)] + [("ERCOT", "TX", "Beta", "Solar", 2029, m) for m in (60, 70, 80, 90, 100)]
            + [("ERCOT", "TX", "Alpha", "Solar", 2020, 777)] * 10
            + [("SPP", "KS", "Kappa", "Wind", 2029, m) for m in (1, 2, 3, 4, 5, 6)] + [("SPP", "KS", "Lambda", "Wind", 2029, m) for m in (7, 8, 9, 10)]
            + [("Southeast", "GA", "Omega", "Solar", 2029, m) for m in (300, 301, 302, 303)]
            + [("ERCOT", "", "", "Solar", 2029, m) for m in (400, 401)] + [("CAISO", "MX", "", "Solar", 2029, 500)]
            + [("PJM", "VA", "Sigma", "Solar", 2029, 999)] * 12 + [("MISO", "TX", "Tau", "Solar", 2029, 888)] * 3)

WRITTEN_FOR = ("In which five states did solar projects take longest from interconnection request to operation?",
               "How long did projects in Arizona take from interconnection request to commercial operation, against Nevada?",
               "In which Texas counties did wind projects wait longest between interconnection request and operation?")


def table(folder):
    with open(os.path.join(folder, "interconnection_durations.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): interconnection request to operation, every completed project with both dates\n"
                "# Shape: entities. months_to_operation = days from request_date to operation_date / 30.4375, one decimal; grid Berkeley Lab's region.\n"
                "# Retrieved: 20300105T000000Z (UTC) by a test\n")
        f.write("entity_id,name,capacity_mw,retrieved_at,grid,state,county,fuel,request_date,operation_date,months_to_operation,request_year,operation_year\n")
        for i, (grid, state, county, fuel, year, months) in enumerate(PROJECTS):
            f.write(f"made_up:{i:03d},Made up project {i},100,2030-01-05T00:00:00Z,{grid},{state},{county},{fuel},2019-01-01,{year}-06-01,{months},2019,{year}\n")


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def name(self, question):
        m, why = engine.pick(question)
        return m.NAME if m is not None else f"none ({why[0]})"

    def refused(self, question, *words):
        card = self.ask(question)
        self.assertEqual(card["id"], "research_refusal", question)
        for w in words:
            self.assertIn(w, card["refusal"], question)
        return card

    def whole(self, card):
        """The Python file reprinted every number of the card, and each matched."""
        self.assertTrue(card["reproduced"]["python_all_matched"], [x for x in card["reproduced"]["python"] if not x["matched"]])
        self.assertEqual({x["key"] for x in card["reproduced"]["python"]}, set(card["numbers"]))
        text = card["subtitle"] + card["why"] + card["answers"]
        self.assertNotIn(chr(0x2014), text)
        for w in (" best ", " worst ", "should"):
            self.assertNotIn(w, text.lower())
        self.assertNotIn("999", card["csv_text"])      # a row of PJM is never read
        self.assertNotIn("888", card["csv_text"])      # nor one of MISO, though its state is Texas


class ThePick(General):
    def test_three_wordings_and_its_example(self):
        for q in (mod.EXAMPLE, "Which states had the longest median time from interconnection request to operation?",
                  "By state, where did projects wait longest between their interconnection request and commercial operation?"):
            self.assertEqual(self.name(q), "interconnection_time_states", q)

    def test_the_three_questions_it_was_written_for(self):
        for q in WRITTEN_FOR:
            self.assertEqual(self.name(q), "interconnection_time_states", q)

    def test_a_grid_s_name_with_no_word_of_a_state_stays_where_it_was(self):
        self.assertEqual(self.name("How long did projects take from interconnection request to commercial operation in Texas?"), "interconnection_time")
        self.assertEqual(self.name("How long did projects take from interconnection request to commercial operation in ERCOT?"), "interconnection_time")
        self.assertEqual(self.name("How long did solar projects take from interconnection request to operation in Texas against California?"), "interconnection_time_grids")
        self.assertEqual(self.name("How long did solar projects take from interconnection request to operation in ERCOT against CAISO?"), "interconnection_time_grids")
        self.assertEqual(self.name("How long did projects in the United States take from interconnection request to commercial operation?"), "interconnection_time")
        # a grid named keeps the question with the grid answers, whatever else it says ("the state of the queue" is no state)
        self.assertEqual(self.name("What is the state of the interconnection queue in ERCOT and how long do projects wait?"), "interconnection_time")
        self.assertNotEqual(self.name("In which ERCOT counties did projects wait longest between interconnection request and operation?"), "interconnection_time_states")

    def test_the_word_state_or_a_state_that_is_no_grid_s_name_brings_it_here(self):
        for q in ("How long did projects in the state of Texas take from interconnection request to operation?",
                  "How long did projects in Georgia take from interconnection request to commercial operation?",
                  "How long did solar projects in Florida take from interconnection request to operation, against Texas?",
                  "How long did projects in Kern County, California take from interconnection request to operation?",
                  "How long did projects in Contra Costa County, California take from interconnection request to operation?",
                  "How long did projects in Payette County, Idaho take from interconnection request to operation?",
                  "How long did projects in Dallas County, Texas take from interconnection request to operation?"):
            self.assertEqual(self.name(q), "interconnection_time_states", q)

    def test_a_held_grid_pjm_and_a_forecast_are_refused_before_any_table(self):
        for q, kind in (("In which states did projects take longest from interconnection request to operation, New York included?", "none (held)"),
                        ("How long did projects in Minnesota take from interconnection request to commercial operation?", "none (held)"),
                        ("How long did projects in the state of Massachusetts take from interconnection request to operation?", "none (held)"),
                        ("In which PJM states did projects take longest from interconnection request to operation?", "none (none)"),
                        (f"In which states will projects take longest from interconnection request to operation in {NEXT_YEAR}?", "none (none)"),
                        ("In which states did projects take longest from interconnection request to operation in March 2024?", "none (period)")):
            self.assertEqual(self.name(q), kind, q)
        # session 23044 (the sixth thirty's ha05): "since 2015" was pinned here as refused at the pick (none (period)), which with the general
        # path on sends it to the planner. The answer now takes a "since" itself: the card's own five years are read, and any other span,
        # this one included, is refused by name in compute (tests/test_session23044_research_sixth_thirty_mends.py)
        q = "In which states did projects take longest from interconnection request to operation since 2015?"
        self.assertEqual(self.name(q), "interconnection_time_states", q)
        self.assertEqual(mod.read_question(q)["year"], (2015, None))

    def test_a_neighbouring_measure_is_not_taken(self):
        for q in ("In which states did the most MW withdraw from the interconnection queue?",
                  "How many projects in Arizona reached operation after an interconnection request?",
                  "In which states did interconnection cost the most per MW and take longest?",
                  "What share of the projects that entered the interconnection queue in Arizona reached operation?",
                  "Which states have the longest interconnection queues?",      # the most projects or MW, perhaps: no word of the wait
                  "In which states did interconnection take the longest for projects over 100 MW?",
                  "Which states have the most solar capacity operating?"):
            self.assertNotEqual(self.name(q), "interconnection_time_states", q)


class TheQuestionRead(General):
    def test_the_count_the_order_the_fuel_and_the_year(self):
        a = mod.read_question("In which five states did solar projects take longest from interconnection request to operation?")
        self.assertEqual((a["mode"], a["states"], a["k"], a["order"], a["fuel"], a["year"]), ("states", [], 5, "longest", "Solar", None))
        a = mod.read_question("Which 3 states had the fastest wind projects from interconnection request to operation in 2024?")
        self.assertEqual((a["k"], a["order"], a["fuel"], a["year"]), (3, "shortest", "Wind", 2024))
        a = mod.read_question("How long did projects in Arizona take from interconnection request to commercial operation, against Nevada?")
        self.assertEqual((a["mode"], a["states"]), ("states", ["AZ", "NV"]))
        a = mod.read_question("In which Texas counties did wind projects wait longest between interconnection request and operation?")
        self.assertEqual((a["mode"], a["states"], a["fuel"], a["k"]), ("counties", ["TX"], "Wind", 5))
        self.assertEqual(mod.read_question("Which states took longest from interconnection request to operation in 2021 to 2025?")["year"], (2021, 2025))
        self.assertEqual(mod.read_question("In which states do solar projects reach operation fastest after their interconnection request?")["order"], "shortest")
        self.assertEqual(mod.read_question("In which states did projects take longest and in which shortest?")["order"], "longest")

    def test_what_it_does_not_read_is_refused_by_name(self):
        for q, words in (("Which twenty states had the longest interconnection waits?", "asks for twenty states"),
                         ("Which 15 states had the longest interconnection waits?", "asks for 15 states"),
                         ("In which states did solar and wind projects take longest?", "more than one fuel"),
                         ("In which states did hydro projects take longest?", "names hydro"),
                         ("In which states did projects take longest in 2020 and 2024?", "more than one year"),
                         ("In which states do projects wait longest today?", "asks about today"),
                         ("In which states of the Southeast did projects take longest?", "names a region (southeast)"),
                         ("Which counties had the longest wait?", "names no state"),
                         ("How long did projects in Dallas, in the state of Texas, take?", "names Dallas"),
                         ("Which state is best for a fast interconnection, by the time from request to operation?", "which place is best"),
                         ("What was the mean time from interconnection request to operation in Florida?", "asks for a mean"),
                         ("How long did projects in Arizona, Nevada, Utah and Idaho take?", "names 4 states")):
            with self.assertRaises(NoData) as e:
                mod.read_question(q)
            self.assertIn(words, str(e.exception), q)


class TheStates(General):
    def test_the_states_ranked_over_the_five_latest_years(self):
        card = self.ask(mod.EXAMPLE)
        self.assertEqual(card["id"], "interconnection_time_states", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["projects"], n["places"], n["places_ranked"], n["floor"], n["top_n"]), (39, 4, 3, 10, 5))
        self.assertEqual([(n[f"rank_{i}_place"], n[f"rank_{i}_median_months"], n[f"rank_{i}_projects"], n[f"rank_{i}_mw"]) for i in (1, 2, 3)],
                         [("AZ", 155.0, 12, 1200.0), ("TX", 55.0, 10, 1000.0), ("KS", 5.5, 10, 1000.0)])
        self.assertNotIn("rank_4_place", n)
        self.assertEqual((n["under_floor_places"], n["under_floor_projects"], n["under_ga_projects"]), (1, 4, 4))
        self.assertEqual((n["no_place_projects"], n["no_place_ercot_projects"], n["no_place_caiso_projects"]), (3, 2, 1))      # no state, and MX
        self.assertNotIn("777", card["csv_text"])                                          # 2020 is outside 2025 to 2029
        self.assertIn("Of the 3 states with at least 10 projects that reached commercial operation in 2025 to 2029 in the regions read, they took longest from "
                      "interconnection request to operation in Arizona, a median 155.0 months (12 projects); then Texas 55.0 months (10), Kansas 5.5 months (10); "
                      "five were asked and 3 reach the floor of 10 projects", card["subtitle"])
        for words in ("Not ranked, under 10 projects: Georgia 4.", "Of the 39 projects, 3 carried no US state in the file (CAISO 1, ERCOT 2)",
                      "its projects in PJM, MISO, NYISO or ISO-NE are not read", "says nothing about projects still waiting or withdrawn",
                      "a recent year's completions began long ago", "not the wait of a request made today", "not why"):
            self.assertIn(words, card["why"])
        self.assertIn("CAISO, ERCOT, the Southwest Power Pool and Berkeley Lab's non-ISO West and Southeast", card["answers"])
        self.whole(card)

    def test_the_shortest_first_a_count_and_a_fuel(self):
        card = self.ask("Which two states had the fastest solar projects from interconnection request to operation?")
        n = card["numbers"]
        self.assertEqual((n["top_n"], n["places_ranked"], n["rank_1_place"], n["rank_1_median_months"], n["rank_2_place"]), (2, 2, "TX", 55.0, "AZ"))
        self.assertEqual(n["projects"], 29)                                                # the ten wind projects of Kansas are not in it
        self.assertIn("they took shortest from interconnection request to operation in Texas, a median 55.0 months (10 projects); then Arizona 155.0 months (12)",
                      card["subtitle"])
        self.assertNotIn("were asked", card["subtitle"])
        self.whole(card)

    def test_two_states_named_with_their_ranks(self):
        card = self.ask("How long did solar projects in Arizona take from interconnection request to operation, against Texas?")
        self.assertEqual(card["id"], "interconnection_time_states", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["az_projects"], n["az_median_months"], n["az_p25_months"], n["az_p75_months"], n["az_mw"], n["az_rank"]), (12, 155.0, 127.5, 182.5, 1200.0, 1))
        self.assertEqual((n["tx_projects"], n["tx_median_months"], n["tx_rank"]), (10, 55.0, 2))
        self.assertEqual((n["medians_apart_months"], n["longest_median_place"], n["shortest_median_place"]), (100.0, "AZ", "TX"))
        self.assertIn("155.0 months in Arizona (12 projects) and 55.0 months in Texas (10 projects)", card["subtitle"])
        self.assertIn("the 1st and 2nd longest of the 2 states with at least 10 such projects", card["subtitle"])
        self.whole(card)

    def test_one_state_named_and_a_year_named(self):
        card = self.ask("How long did projects in Kansas take from interconnection request to commercial operation?")
        n = card["numbers"]
        self.assertEqual((n["ks_projects"], n["ks_median_months"], n["ks_rank"], n["places_ranked"]), (10, 5.5, 3, 3))
        self.assertIn("The 10 projects in Kansas that reached commercial operation in 2025 to 2029 in the regions read took a median 5.5 months (0.5 years)", card["subtitle"])
        self.assertIn("the shortest of the 3 states with at least 10 such projects", card["subtitle"])
        self.whole(card)
        card = self.ask("How long did projects in the state of Texas take from interconnection request to operation in 2020?")
        n = card["numbers"]
        self.assertEqual((n["tx_projects"], n["tx_median_months"], n["projects"]), (10, 777.0, 10))
        self.assertIn("in 2020", card["subtitle"])
        self.assertIn("the only state with at least 10 such projects", card["subtitle"])
        self.assertIn("Texas the state is not ERCOT the grid", card["why"])                # said only on a card that names Texas or California
        self.assertNotIn("is not ERCOT the grid", self.ask(mod.EXAMPLE)["why"])

    def test_a_state_under_the_floor_or_with_no_project_read_is_refused_by_name(self):
        self.refused("How long did projects in Georgia take from interconnection request to commercial operation?", "at least 10 projects", "under that: Georgia 4")
        self.refused(WRITTEN_FOR[1], "no completed project in Nevada", "PJM, MISO, NYISO or ISO-NE are not read")
        self.refused("How long did projects in Virginia take from interconnection request to commercial operation?", "no completed project in Virginia")
        self.refused("How long did wind projects in Arizona take from interconnection request to operation, against Kansas?", "under that: Arizona 0")
        self.refused("How long did projects in Kansas take from interconnection request to operation in 1990?", "years of operation from 2020 to 2029, not 1990")
        self.refused("What was the longest any project in Arizona took from interconnection request to operation?", "not the longest or shortest a single project took")
        self.refused("In which states did wind projects take longest from interconnection request to operation?", "1 has at least 10", "Kansas (10)",
                     "a ranking needs two", "with no fuel named, 3 states do")


class TheCounties(General):
    def test_the_counties_of_one_state_ranked_and_a_name_written_two_ways(self):
        card = self.ask("In which Arizona counties did projects take longest from interconnection request to operation?")
        self.assertEqual(card["id"], "interconnection_time_states", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["projects"], n["floor"], n["places"], n["places_ranked"], n["under_floor_places"], n["under_floor_projects"]), (12, 5, 3, 2, 1, 1))
        self.assertEqual([(n[f"rank_{i}_place"], n[f"rank_{i}_median_months"], n[f"rank_{i}_projects"]) for i in (1, 2)], [("Gamma", 175.0, 6), ("St. Made", 120.0, 5)])
        self.assertEqual(n["all_median_months"], 155.0)
        self.assertIn("Of the 2 counties of Arizona with at least 5 projects", card["subtitle"])
        self.assertIn("in Gamma County, a median 175.0 months (6 projects); then St. Made 120.0 months (5)", card["subtitle"])
        self.assertIn("A county the file writes two ways is one county here (St Made; St. Made).", card["why"])
        self.assertIn("Not ranked, under 5 projects: 1 other county holding 1 such project in all.", card["why"])
        self.assertNotIn("Alpha", card["csv_text"])                                        # another state's rows are not in it
        self.whole(card)

    def test_one_county_named(self):
        card = self.ask("How long did projects in Gamma County, Arizona take from interconnection request to operation?")
        n = card["numbers"]
        self.assertEqual((n["county_projects"], n["county_median_months"], n["county_p25_months"], n["county_p75_months"], n["county_mw"], n["county_rank"]),
                         (6, 175.0, 162.5, 187.5, 600.0, 1))
        self.assertIn("The 6 projects in Gamma County, Arizona, that reached commercial operation in 2025 to 2029 in the regions read took a median 175.0 months", card["subtitle"])
        self.assertIn("the longest of the 2 counties of Arizona with at least 5 such projects", card["subtitle"])
        self.whole(card)
        card = self.ask("How long did projects in St Made County, Arizona take from interconnection request to operation?")
        self.assertEqual((card["numbers"]["county_projects"], card["numbers"]["county_median_months"], card["numbers"]["county_rank"]), (5, 120.0, 2))

    def test_a_county_under_the_floor_a_county_not_held_and_a_ranking_of_one_are_refused_by_name(self):
        self.refused("How long did projects in Delta County, Arizona take from interconnection request to operation?", "Delta County, Arizona: 1 of the projects", "under the 5")
        self.refused("How long did projects in Nowhere County, Arizona take from interconnection request to operation?", "Nowhere County")
        self.refused("In which Kansas counties did wind projects take longest from interconnection request to operation?", "of the 2 counties of Kansas",
                     "1 has at least 5", "Kappa (6)", "a ranking needs two")
        self.refused(WRITTEN_FOR[2], "no wind projects reached operation in 2025 to 2029 in Texas")
        self.refused("In which counties of Texas and Arizona did projects take longest from interconnection request to operation?", "one state at a time", "2 states")

    def test_a_state_s_name_that_is_a_county_s_is_read_as_the_county(self):
        frame = __import__("pandas").DataFrame([("OK", "Texas"), ("OK", "Cimarron"), ("TX", "Alpha")], columns=["state", "county"])
        ask = mod.read_question("How long did projects in Texas County, Oklahoma take from interconnection request to operation?")
        self.assertEqual(mod.one_state(ask, frame), "OK")
        ask = mod.read_question("Which Texas county or Oklahoma county took longest from interconnection request to operation?")
        with self.assertRaises(NoData):
            mod.one_state(ask, frame)


if __name__ == "__main__":
    unittest.main()
