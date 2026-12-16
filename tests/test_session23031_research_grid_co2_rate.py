"""Chain 910 (session 23031): the written answer "CO2 per MWh on each grid" (warehouse/analysis/research/q_grid_co2_rate.py), the
fourth thirty's fb05 and fd01.

How many kilograms of CO2 a MWh carried on average on ERCOT, CAISO and SPP, one grid against another, at the grid's average hourly
rate, and at EPA AVERT's marginal rate when that is asked for. Pinned on tables MADE UP here and written into a temporary folder
(every rate is invented: a pattern, not data): the plain mean of the hours against arithmetic done in the test, the same hours for
every grid compared, a grid under the 95 percent floor left out by name in the first sentence, the marginal rate for ERCOT and CAISO
only, the refusals by name, the Python file reprinting every figure, and that a flat load's question stays with the flat-load answer.
No model is called: RESEARCH_GENERAL is set to off for each test and put back after. No real table is read.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_grid_co2_rate as q  # noqa: E402
import research_marginal as rm  # noqa: E402

YEAR = 2019          # a made-up year of made-up rows
TS = [(dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H:00:00Z") for i in range(8760)]
READ = "2020-02-02T02:02:02Z"
DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def write(folder, table, head, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910): {head}\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder, marginal=True, swpp_lacks=0, ciso_lacks=0):
    """Average rates: ERCO 400 in the first half of the year's hours and 300 in the second, CISO 200 (its first `ciso_lacks` hours
    missing), SWPP 500 (its first `swpp_lacks` hours missing). Marginal rates of 2023's hours: Texas 600 plus the local standard hour of
    the day, California 350 plus the local standard month."""
    write(folder, "carbon_intensity_hourly", "carbon intensity", ["entity", "variable", "ts_utc", "value", "retrieved_at"],
          [("eia930:ERCO", "intensity_demand", t, 400 if i < 4380 else 300, READ) for i, t in enumerate(TS)]
          + [("eia930:CISO", "intensity_demand", t, 200, READ) for t in TS[ciso_lacks:]]
          + [("eia930:SWPP", "intensity_demand", t, 500, READ) for t in TS[swpp_lacks:]]
          + [("eia930:ERCO", "intensity_generation", t, 999, READ) for t in TS[:48]])      # another variable: never read
    if marginal:
        rows = []
        for entity, off in (("avert:texas", 6), ("avert:california", 8)):
            t = dt.datetime(2023, 1, 1)
            while t.year == 2023:
                v = 600 + t.hour if entity == "avert:texas" else 350 + t.month
                rows.append((entity, rm.VARIABLE, (t + dt.timedelta(hours=off)).strftime("%Y-%m-%dT%H:00:00Z"), v, READ))
                t += dt.timedelta(hours=1)
        write(folder, rm.TABLE, "hourly marginal rates", ["entity", "variable", "ts_utc", "value", "retrieved_at"], rows)


# a UTC year is 8,760 hours in a row: every local hour of the day 365 times, and every local month its own days
TX_MEAN = (8760 * 600 + 365 * sum(range(24))) / 8760
CA_MEAN = (8760 * 350 + 24 * sum(d * (m + 1) for m, d in enumerate(DAYS))) / 8760


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"
        rm._cache.clear()

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def ask(self, question, **kw):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, **kw)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class ThePick(General):
    def test_three_wordings_and_the_set_s_two_questions_go_to_it(self):
        for question in (
                "How many kilograms of CO2 per MWh did ERCOT's grid emit on average in 2025, against CAISO's?",
                "How many more kilograms of CO2 does a MWh used in Texas carry than a MWh used in California, on average over the last twelve months?",
                "What was the carbon intensity of the grid in ERCOT against CAISO in 2025, in kg of CO2 per MWh?",
                "CO2 per MWh on the ERCOT grid against the California grid in 2025?",
                "Which grid carried less CO2 per MWh in 2025, ERCOT, CAISO or SPP?"):
            got = engine.pick(question)[0]
            self.assertIsNotNone(got, question)
            self.assertEqual(got.NAME, "grid_co2_rate", question)

    def test_it_takes_no_question_of_a_load_a_battery_or_a_plant(self):
        for question in (
                "What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 did it carry?",
                "How many tons of CO2 would a flat 100 MW load have carried in CAISO over the last twelve months at the grid's average rate, against ERCOT?",
                "How many tons of CO2 per MW did a 4-hour battery in ERCOT avoid at the grid's average rate?",
                "How many kilograms of CO2 per MWh does a gas turbine plant in Texas emit?",
                "What did a California carbon allowance cost per ton of CO2 in 2025?"):
            got = engine.pick(question)[0]
            self.assertNotEqual(getattr(got, "NAME", None), "grid_co2_rate", question)


class TheNumbers(General):
    def test_the_plain_mean_of_the_hours_grid_against_grid(self):
        card = self.ask(f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average in {YEAR}, against CAISO's?", marginal=False)
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["grids"], n["hours"], n["hours_period"]), (2, 8760, 8760))
        self.assertAlmostEqual(n["ercot_kg_mwh"], 350.0, places=4)
        self.assertAlmostEqual(n["caiso_kg_mwh"], 200.0, places=4)
        self.assertAlmostEqual(n["kg_apart"], 150.0, places=4)
        self.assertAlmostEqual(n["highest_over_lowest"], 1.75, places=4)
        self.assertEqual((n["lowest_grid"], n["highest_grid"]), ("CAISO", "ERCOT"))
        self.assertNotIn("spp_kg_mwh", n)
        self.assertNotIn("ercot_kg_mwh_marginal", n)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertIn("200.0 kg of CO2 on CAISO and 350.0 kg of CO2 on ERCOT", card["subtitle"])
        self.assertIn("150.0 kg apart", card["subtitle"])
        self.assertIn("not what one more MWh of load would add", card["why"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_the_grids_are_compared_over_the_same_hours(self):
        # CAISO lacks the year's first 300 hours (96.6 percent held): ERCOT's mean is then taken over CAISO's hours, not its own
        card = self.ask(f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average in {YEAR}, against CAISO's?", marginal=False, ciso_lacks=300)
        n = card["numbers"]
        self.assertEqual(n["hours"], 8460)
        self.assertAlmostEqual(n["ercot_kg_mwh"], round((400 * 4080 + 300 * 4380) / 8460, 4), places=4)
        self.assertIn("the same 8,460 hours every grid compared holds", card["subtitle"])
        self.assertIn("Months with under 99 percent of their hours in the comparison: 2019-01", card["why"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_a_grid_under_the_floor_is_left_out_by_name_in_the_first_sentence(self):
        card = self.ask(f"Which grid carried less CO2 per MWh in {YEAR}, ERCOT, CAISO or SPP?", marginal=False, swpp_lacks=900)
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))
        self.assertEqual(card["numbers"]["grids"], 2)
        self.assertNotIn("spp_kg_mwh", card["numbers"])
        self.assertIn("SPP was named and is left out: it holds an hourly CO2 rate in 7,860 of the period's 8,760 hours", card["subtitle"])

    def test_no_year_named_reads_the_last_twelve_whole_months(self):
        card = self.ask("How many more kilograms of CO2 does a MWh used in Texas carry than a MWh used in California, on average over the last twelve months?",
                        marginal=False)
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))
        self.assertIn("in the twelve months from 2019-01 to 2019-12", card["subtitle"])
        self.assertAlmostEqual(card["numbers"]["kg_apart"], 150.0, places=4)

    def test_both_rates_when_the_marginal_rate_is_asked_beside_the_average(self):
        card = self.ask(f"How many kilograms of CO2 per MWh did ERCOT's grid emit in {YEAR} against CAISO's, at the average rate and at the marginal rate?")
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))
        n = card["numbers"]
        self.assertAlmostEqual(n["ercot_kg_mwh"], 350.0, places=4)
        self.assertAlmostEqual(n["ercot_kg_mwh_marginal"], round(TX_MEAN, 4), places=4)
        self.assertAlmostEqual(n["caiso_kg_mwh_marginal"], round(CA_MEAN, 4), places=4)
        self.assertAlmostEqual(n["ercot_marginal_over_average"], round(TX_MEAN / 350, 4), places=4)
        self.assertAlmostEqual(n["kg_apart_marginal"], round(round(TX_MEAN, 4) - round(CA_MEAN, 4), 4), places=4)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertIn("at EPA AVERT's marginal rate", card["subtitle"])
        self.assertIn("2023 fossil fleet", card["why"])

    def test_the_marginal_rate_alone_leaves_spp_out_by_name(self):
        card = self.ask(f"What was the marginal CO2 rate per MWh on the grid in ERCOT, CAISO and SPP in {YEAR}?")
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["grids"], n["hours"]), (2, 8760))
        self.assertNotIn("ercot_kg_mwh", n)
        self.assertAlmostEqual(n["ercot_kg_mwh_marginal"], round(TX_MEAN, 4), places=4)
        self.assertIn("SPP was named and is left out: no marginal rate is held for it", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])


class TheRefusals(General):
    def test_a_machine_without_the_marginal_table_refuses_and_names_it(self):
        card = self.ask(f"What was the marginal CO2 rate per MWh on the ERCOT grid in {YEAR}?", marginal=False)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn(rm.TABLE, card["refusal"])
        self.assertIn("not on this machine", card["refusal"])

    def test_spp_alone_at_the_marginal_rate_is_refused_by_name(self):
        card = self.ask(f"What was the marginal CO2 rate per MWh on the SPP grid in {YEAR}?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("no marginal CO2 rate is held for SPP", card["refusal"])

    def test_a_season_and_two_years_are_refused_by_name(self):
        card = self.ask(f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average in the summer of {YEAR}?", marginal=False)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("summer", card["refusal"])
        card = self.ask(f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average in {YEAR} and in 2018?", marginal=False)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("more than one year", card["refusal"])

    def test_a_grid_the_answer_does_not_compare_is_refused_by_the_engine(self):
        # a state outside the three grids: the engine names the place; PJM and a grid under a license the ERW does not have: its own refusals
        got, why = engine.pick("How many kilograms of CO2 per MWh did the grid in Arizona emit on average in 2025?")
        self.assertIsNone(got)
        self.assertEqual((why[0], why[1][1]), ("place", "arizona"))
        got, why = engine.pick("How many kilograms of CO2 per MWh did PJM's grid emit on average in 2025, against CAISO's?")
        self.assertIsNone(got)
        self.assertIn("PJM", why[1][0])
        got, why = engine.pick("How many kilograms of CO2 per MWh did New York's grid emit on average in 2025?")
        self.assertIsNone(got)
        self.assertEqual(why[0], "held")

    def test_displaced_tons_hours_of_the_day_and_a_month_are_refused_by_name(self):
        # session 23034, the fifth thirty's ga05 and gd02: each was given the period's mean thirteen minutes after this answer was written
        for question, said in (
                ("How many tons of CO2 does a MWh of new solar displace in ERCOT, against one in CAISO?", "displace"),
                ("How many kilograms of CO2 per MWh does a MWh of wind avoid on the Texas grid?", "avoid"),
                # session 23041: the fifth thirty's gd02 ("the cleanest hour of the day from the dirtiest") stood here, refused as "part of
                # the day or the week (cleanest hour)". The answer now gives the 24 hours of the day, so that one assertion is changed: it is
                # answered (below), and tests/test_session23041_research_grid_co2_rate_hours.py pins its numbers. Every other refusal stands
                # chain 910 (session 23184, the sixteenth thirty's rf04): "between 10 a.m. and 4 p.m." stood here, refused as "10 a m"; a
                # window of the day is read from the 24 hours of the day since then (below, and tests/test_session23184_research_co2_windows.py)
                (f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average at night in {YEAR}?", "night")):
            card = self.ask(question, marginal=False)
            self.assertEqual(card["id"], "research_refusal", question)
            self.assertIn(said, card["refusal"], question)
        card = self.ask(f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average between 10 a.m. and 4 p.m. in {YEAR}?", marginal=False)
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))
        self.assertEqual(card["numbers"]["ercot_window1_hours"], 6 * 365)      # session 23184: the hours beginning 10 a.m. to 3 p.m.
        # chain 910 (session 23175, the sixteenth thirty's ra04): "in which month of 2019 did ERCOT's grid emit the most" stood in the list
        # above, refused as a span. The months are ranked since then; on these tables January is the highest and August the lowest
        n = self.ask(f"In which month of {YEAR} did ERCOT's grid emit the most CO2 per MWh?", marginal=False)["numbers"]
        self.assertEqual((n["ercot_top_month"], n["ercot_top_month_kg_mwh"], n["ercot_low_month"], n["ercot_low_month_kg_mwh"]),
                         (f"{YEAR}-01", 400.0, f"{YEAR}-08", 300.0))
        # session 23041: gd02 is answered by hour of the day, no longer refused (see the comment in the list above)
        card = self.ask(f"On an average day in CAISO in {YEAR}, how many kilograms of CO2 per MWh separated the cleanest hour of the day from the dirtiest?",
                        marginal=False)
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))

    def test_a_year_with_too_few_hours_is_refused_with_the_count(self):
        card = self.ask(f"How many kilograms of CO2 per MWh did the SPP grid emit on average in {YEAR}?", marginal=False, swpp_lacks=900)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("SPP 7,860 of 8,760 hours", card["refusal"])


if __name__ == "__main__":
    unittest.main()
