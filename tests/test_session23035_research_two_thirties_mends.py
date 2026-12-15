"""Chain 910 (session 23035): what the fourth and the fifth thirty of decision questions taught the engine and four answers.

  fa07, ga08, gb07, gc06, gd04, gd05  six questions that no written answer took and no refusal named: what a solar farm displaces, what it
        costs to connect a project, a default rate on loans, the cost of a 24/7 carbon-free supply, the largest raise, data center projects
        announced. Each is now refused before any module, with what is not held (engine_places.NOT_HELD_RE)
  fa08  "how much wind did the Southwest Power Pool curtail between midnight and 6 a.m." was taken by no answer: it now reaches the answer
        that reads curtailment by hour, which refuses it by name (the Southwest Power Pool's table is daily)
  fb04  "the median wait from interconnection request to operation for battery projects ... that began operating in 2024" went to the
        battery capacity card and was refused for its wait: it is the interconnection-time answer's question
  ga04  "in which month of 2025 did CAISO curtail the most wind and solar, and in which the least" was refused against another question's
        answer: the yearly curtailment answer holds the twelve months and leads with their range
  and, found by the builder of the curtailment hours' price: "what would a battery have paid to charge only in the hours CAISO curtailed
        solar" was given the year's MWh by the yearly curtailment answer: no longer taken

Every table and row here is MADE UP. RESEARCH_GENERAL is set to off for each test and put back after. No model is called.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_curtailment_year as curt  # noqa: E402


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


class FiguresNoTableHolds(General):
    def test_six_questions_are_refused_before_any_module_with_what_is_not_held(self):
        for question, said in (
                ("How many tons of CO2 would a 100 MW solar farm in West Texas have displaced in 2025 at the marginal rate?", "what a wind or solar project displaces is not held"),
                ("How many tons of CO2 does a MWh of new solar displace in ERCOT, against one in CAISO?", "what a wind or solar project displaces is not held"),
                ("What does it cost to connect a 100 MW solar project to the grid in Texas?", "no table of interconnection or network-upgrade costs"),
                ("What were interconnection costs for wind projects in the Southwest Power Pool?", "no table of interconnection or network-upgrade costs"),
                ("What is the default rate on loans to battery storage projects in ERCOT?", "no loan, default or cost-of-capital series"),
                ("What would a 24/7 carbon-free supply cost per MWh for a 100 MW load in ERCOT?", "no price of a round-the-clock or carbon-free supply contract"),
                ("Which company raised the most money for long-duration storage in 2026?", "trackers of deals and data center projects"),
                ("How many MW of data center projects were announced in Texas in 2026?", "trackers of deals and data center projects")):
            m, why = engine.pick(question)
            self.assertIsNone(m, question)
            self.assertEqual(why[0], "none", question)
            self.assertTrue(any(said in reason for reason in why[1]), (question, why))

    def test_the_refusal_a_person_reads_names_it(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            card = engine.answer("What does it cost to connect a 100 MW solar project to the grid in Texas?", in_dir=d, out_dir=out, checks=True,
                                 log=lambda *a: None)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("no table of interconnection or network-upgrade costs is held", card["refusal"])

    def test_the_patterns_take_no_question_an_answer_holds(self):
        for question, name in (
                ("How long did solar projects take from interconnection request to commercial operation in ERCOT?", "interconnection_time"),
                ("How many MW of battery storage were operating in Texas?", "battery_capacity"),
                ("What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 did it carry?", "flat_load_dollars_tons"),
                ("How much wind and solar did CAISO curtail in 2025, in MWh?", "curtailment_year"),
                ("Of the projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?", "queue_outcomes")):
            self.assertEqual(self.name(question), name, question)
        for question in ("What share of ERCOT's electricity was carbon-free in 2025?",
                         "How many MW of data center load did ERCOT approve to energize?",
                         "What was the 10-year Treasury yield at the end of 2025?"):
            _, why = engine.pick(question)
            for _rx, reason in engine.ep.NOT_HELD_RE:
                self.assertNotIn(reason, why[1], question)


class WhereThreeQuestionsGo(General):
    def test_a_wait_for_battery_projects_is_the_interconnection_time_answer_s(self):
        self.assertEqual(self.name("What was the median wait from interconnection request to operation for battery projects in California that began "
                                   "operating in 2024?"), "interconnection_time")
        self.assertEqual(self.name("How long did battery projects take from interconnection request to operation in ERCOT?"), "interconnection_time")

    def test_the_card_says_which_hybrids_are_not_in_a_fuel_s_figure(self):
        # MADE UP: six batteries and three solar-plus-battery hybrids reached operation in CAISO in 2024; the figure is of the six
        import q_interconnection_time as one
        cols = ("entity_id,entity_type,name,geo,lat,lon,capacity_mw,status,status_date,operator,source,source_url,retrieved_at,vintage,queue_id,grid,state,"
                "county,utility,transmission_provider,fuel,request_date,operation_date,months_to_operation,request_year,operation_year").split(",")
        made = [("Battery", 40 + 10 * i) for i in range(6)] + [("Solar+Battery", 200.0)] * 3 + [("Solar", 30.0)] * 5
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            with open(os.path.join(d, "interconnection_durations.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# MADE UP for a test (chain 910)\n# Retrieved: 2026-10-02T09:16:25Z (UTC) by a test\n" + ",".join(cols) + "\n")
                for i, (fuel, months) in enumerate(made):
                    r = dict.fromkeys(cols, "")
                    r.update({"entity_id": f"lbnl:MADEUP:{i}", "entity_type": "project", "name": f"Made-up project {i}", "capacity_mw": "100", "status": "operating",
                              "retrieved_at": "2026-10-02T09:16:25Z", "queue_id": f"MU{i}", "grid": "CAISO", "state": "CA", "fuel": fuel,
                              "request_date": "2016-01-01", "operation_date": "2024-06-01", "months_to_operation": str(months), "request_year": "2016",
                              "operation_year": "2024"})
                    f.write(",".join(r[c] for c in cols) + "\n")
            card = engine.answer("What was the median wait from interconnection request to operation for battery projects in California that began "
                                 "operating in 2024?", in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], one.NAME, card.get("refusal"))
            self.assertEqual(card["numbers"]["projects"], 6)
            self.assertAlmostEqual(card["numbers"]["median_months"], 65.0, places=3)
            self.assertIn("Not counted: 3 more projects that reached operation in 2024 in CAISO and name battery beside another technology (Solar+Battery 3)",
                          card["why"])
            card = engine.answer("How long did projects take from interconnection request to operation in CAISO in 2024?", in_dir=d, out_dir=out, checks=True,
                                 log=lambda *a: None)
            self.assertEqual(card["numbers"]["projects"], 14)
            self.assertNotIn("Not counted", card["why"])

    def test_curtailment_by_the_clock_reaches_the_answer_that_refuses_it_by_name(self):
        question = "How much wind did the Southwest Power Pool curtail between midnight and 6 a.m. in 2025?"
        self.assertEqual(self.name(question), "curtailment_hours_price_co2")
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:      # an empty folder: the refusal reads no table
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn("spp_curtailment_daily", card["refusal"])
            self.assertIn("daily", card["refusal"])
            # chain 910 (session 23071): CAISO's curtailment in a daily window is now answered by curtailment_window (the window's MWh
            # against the period's); until then it was refused here by name. A single named hour is still refused by name
            self.assertEqual(self.name("How much solar did CAISO curtail between 10 a.m. and 2 p.m. in 2025?"), "curtailment_window")
            card = engine.answer("How much of CAISO's solar curtailment fell at 11 a.m. in 2025?", in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn("does not answer for one named hour", card["refusal"])

    def test_a_battery_s_bill_is_not_the_year_s_mwh(self):
        self.assertNotEqual(self.name("What would a battery have paid to charge only in the hours CAISO curtailed solar in 2025?"), "curtailment_year")
        self.assertEqual(self.name("How much solar did CAISO curtail in 2025?"), "curtailment_year")


class TheMonthOfTheMostAndTheLeast(General):
    QUESTION = "In which month of 2025 did CAISO curtail the most wind and solar, and in which the least?"

    def table(self, folder):      # MADE UP: solar 100 x the month's number and wind 10 a month in 2025; half of each in 2024
        cols = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage"
        with open(os.path.join(folder, curt.TABLES[0] + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20260105T000000Z (UTC) by a test\n" + cols + "\n")
            for year, k in ((2024, 0.5), (2025, 1.0)):
                for m in range(1, 13):
                    for var, v in (("curtailed_solar_mwh", 100.0 * m * k), ("curtailed_wind_mwh", 10.0 * k)):
                        f.write(f"caiso:ISO,{var},{year}-{m:02d}-01T00:00:00Z,{v},MWh,P1M,US-CA,,,made up,made up,2026-01-05T00:00:00Z,\n")

    def test_it_goes_to_the_yearly_answer_and_leads_with_the_two_months(self):
        self.assertEqual(self.name(self.QUESTION), "curtailment_year")
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            self.table(d)
            card = engine.answer(self.QUESTION, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "curtailment_year", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["low_month"], n["top_month"]), ("2025-01", "2025-12"))
        self.assertAlmostEqual(n["low_month_mwh"], 110.0, places=3)
        self.assertAlmostEqual(n["top_month_mwh"], 1210.0, places=3)
        self.assertTrue(card["subtitle"].startswith("In each month of 2025, CAISO curtailed"), card["subtitle"])
        self.assertIn("from 110 MWh in 2025-01 to 1,210 MWh in 2025-12", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_the_year_s_question_is_as_before(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            self.table(d)
            card = engine.answer("How much wind and solar did CAISO curtail in 2025, in MWh?", in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "curtailment_year", card.get("refusal"))
        self.assertTrue(card["subtitle"].startswith("In 2025, CAISO curtailed 7,920 MWh"), card["subtitle"])


if __name__ == "__main__":
    unittest.main()
