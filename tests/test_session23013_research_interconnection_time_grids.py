"""Chain 910 (session 23013): the Research answer interconnection_time_grids, and three refusals that now say why.

interconnection_time_grids (warehouse/analysis/research/q_interconnection_time_grids.py): how long projects took from
interconnection request to operation in one grid against another (the thirty's v03). The one-grid answer keeps every
question that names one grid. Also pinned, with no table: the thirty's b07, i04 and i05, which were refused naming
nothing and are now refused by name (Northern Virginia is in PJM; the trackers of deals and data center projects are
held under the outlets' terms). The table is MADE UP in a temporary folder (invented projects and months).
RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

# made-up projects: (grid, fuel, year of operation, months)
PROJECTS = ([("ERCOT", "Solar", 2029, m) for m in (10, 20, 30, 40, 50)] + [("ERCOT", "Wind", 2029, m) for m in (5, 6, 7, 8, 9)]
            + [("CAISO", "Solar", 2029, m) for m in (60, 70, 80, 90, 100, 110)] + [("CAISO", "Solar", 2020, 999)]
            + [("SPP", "Solar", 2029, m) for m in (1, 2, 3)] + [("NYISO", "Solar", 2029, 444)])


def table(folder):
    with open(os.path.join(folder, "interconnection_durations.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): interconnection durations\n# Retrieved: 20300105T000000Z (UTC) by a test\n")
        f.write("entity_id,name,grid,fuel,capacity_mw,request_date,operation_date,operation_year,months_to_operation,retrieved_at\n")
        for i, (grid, fuel, year, months) in enumerate(PROJECTS):
            f.write(f"made_up:{i},Made up project {i},{grid},{fuel},100,2020-01-01,{year}-06-01,{year},{months},2030-01-05T00:00:00Z\n")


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


class ThePick(General):
    def test_three_wordings_of_two_grids_go_to_it(self):
        for question in ("For solar projects that reached operation in ERCOT, how many months did it take from interconnection request to operation, against CAISO?",
                         "How long did solar projects take from interconnection request to operation in ERCOT against CAISO?",
                         "Interconnection request to operation for solar: the median months in ERCOT compared with CAISO?"):
            mod, _ = engine.pick(question)
            self.assertIsNotNone(mod, question)
            self.assertEqual(mod.NAME, "interconnection_time_grids", question)

    def test_one_grid_stays_with_the_one_grid_answer(self):
        self.assertEqual(engine.pick("How long did projects take from interconnection request to commercial operation in ERCOT?")[0].NAME, "interconnection_time")

    def test_a_held_grid_pjm_and_a_forecast_are_refused_before_any_table(self):
        for question, kind in (("How long did solar projects take from interconnection request to operation in ERCOT against New York?", "held"),
                               ("How long did solar projects take from interconnection request to operation in ERCOT against PJM?", "none"),
                               ("How long will solar projects take from interconnection request to operation in ERCOT against CAISO next year?", "none")):
            mod, why = engine.pick(question)
            self.assertIsNone(mod, question)
            self.assertEqual(why[0], kind, question)


class TheRefusalsThatNowSayWhy(General):
    def test_northern_virginia_is_named_as_pjm(self):
        mod, why = engine.pick("What would a 100 MW data center pay for power in Northern Virginia against Dallas?")
        self.assertIsNone(mod)
        self.assertIn("Northern Virginia is in PJM, whose prices are not held", why[1])

    def test_the_trackers_are_named_as_held(self):
        for question in ("How many data center projects in the ERW's tracker name on-site gas as their power source, against nuclear?",
                         "How many dollars of energy deals with an AI lab or a data center operator as the buyer were announced in each quarter of 2026?"):
            mod, why = engine.pick(question)
            self.assertIsNone(mod, question)
            self.assertTrue(any("license needed" in x for x in why[1]), (question, why))

    def test_a_state_s_own_figures_are_not_refused_as_pjm(self):
        mod, _ = engine.pick("What did industrial customers pay per kWh for electricity in Virginia in 2025?")
        self.assertIsNotNone(mod)
        self.assertEqual(mod.NAME, "retail_power")


class TheNumbers(General):
    def test_two_grids_one_fuel_the_five_latest_years(self):
        card = self.ask("How long did solar projects take from interconnection request to operation in ERCOT against CAISO?")
        self.assertEqual(card["id"], "interconnection_time_grids", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["ercot_projects"], n["caiso_projects"]), (5, 6))            # the wind projects and the 2020 one are not in it
        self.assertAlmostEqual(n["ercot_median_months"], 30.0)
        self.assertAlmostEqual(n["caiso_median_months"], 85.0)
        self.assertAlmostEqual(n["ercot_p25_months"], 20.0)
        self.assertAlmostEqual(n["caiso_p75_months"], 97.5)
        self.assertAlmostEqual(n["medians_apart_months"], 55.0)
        self.assertEqual((n["shortest_median_grid"], n["longest_median_grid"]), ("ERCOT", "CAISO"))
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertIn("30.0 months in ERCOT (5 projects) and 85.0 months in CAISO (6 projects)", card["subtitle"])
        self.assertIn("not why", card["why"])
        self.assertNotIn("444", card["csv_text"])                                       # a held grid's row is never in the CSV

    def test_a_grid_with_fewer_than_five_projects_is_not_compared(self):
        card = self.ask("How long did solar projects take from interconnection request to operation in ERCOT against SPP?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("fewer than five solar projects in the Southwest Power Pool", card["refusal"])

    def test_one_grid_and_two_years_is_not_answered_by_this_card(self):
        card = self.ask("How long did solar projects take from interconnection request to operation in ERCOT in 2028 against 2029?")
        self.assertEqual(card["id"], "research_refusal")


if __name__ == "__main__":
    unittest.main()
