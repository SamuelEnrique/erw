"""Chain 910 (session 23041): the written answer "CO2 per MWh on each grid" (warehouse/analysis/research/q_grid_co2_rate.py) read by hour
of the day, the fifth thirty's gd02, and the sixth thirty's hd03 and hc05.

Asked by hour of the day, the answer gives the mean rate in each of the 24 hours of the grid's local standard time, the cleanest and the
dirtiest hour and the difference. Pinned on tables MADE UP here and written into a temporary folder (every rate is invented: a pattern,
not data): the 24 means against arithmetic done in the test, the cleanest and the dirtiest hour with a tie going to the earlier hour, the
standard clock held across both daylight saving changes of the year, an hour of the day under the 95 percent floor named and not ranked
(with the floor's edge), two grids over the hours both hold, a grid under the floor left out by name, the refusals kept (a part of the day,
a season, one hour of the year, the marginal rate by hour of the day, a held grid), the Python file reprinting every figure, and the older
card unchanged. Then the two questions of the sixth thirty: "the lowest-carbon electricity" comes to this answer and gets the card of the
year, and "at night compared with the daytime" is refused by name and never given a whole period's figure. No model is called:
RESEARCH_GENERAL is set to off for each test and put back after. No real table is read.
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

YEAR = 2019          # a made-up year of made-up rows; it holds both daylight saving changes (10 March and 3 November 2019)
TS = [(dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H:00:00Z") for i in range(8760)]
READ = "2020-02-02T02:02:02Z"
JANUARY, JULY = range(0, 31), range(181, 212)      # the days of the year, from 0: a month of standard time and one of daylight saving time


def central(i):
    """The hour of the day of the year's hour i on Central standard time (UTC-6), as the test reads it."""
    return (i % 24 - 6) % 24


def pacific(i):
    return (i % 24 - 8) % 24


# the made-up rates, each a function of the UTC hour alone, so that an hour of the day on the standard clock has one value all year:
# ERCOT 300 plus 10 for each hour after midnight (cleanest 00:00 at 300, dirtiest 23:00 at 530); CAISO 100 plus 10 for each hour away from
# 12:00 (cleanest 12:00 at 100, dirtiest 00:00 at 220); SPP 500 plus the hour
SHAPES = {"ERCO": lambda i: 300 + 10 * central(i), "CISO": lambda i: 100 + 10 * abs(pacific(i) - 12), "SWPP": lambda i: 500 + central(i)}


def write(folder, table, head, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910): {head}\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder, shapes=None, lacks=None, marginal=False):
    """The made-up rate table: every hour of the year for the three grids, by SHAPES or the shape given for a grid, without the hours
    (their index in the year) listed for a grid in `lacks`. With `marginal`, a made-up table of marginal rates too."""
    shapes, lacks = {**SHAPES, **(shapes or {})}, lacks or {}
    rows = []
    for ba, fn in shapes.items():
        skip = set(lacks.get(ba, ()))
        rows += [(f"eia930:{ba}", "intensity_demand", t, fn(i), READ) for i, t in enumerate(TS) if i not in skip]
    rows += [("eia930:ERCO", "intensity_generation", t, 999, READ) for t in TS[:48]]      # another variable: never read
    write(folder, "carbon_intensity_hourly", "carbon intensity", ["entity", "variable", "ts_utc", "value", "retrieved_at"], rows)
    if marginal:
        rows = []
        for entity, off in (("avert:texas", 6), ("avert:california", 8)):
            t = dt.datetime(2023, 1, 1)
            while t.year == 2023:
                rows.append((entity, rm.VARIABLE, (t + dt.timedelta(hours=off)).strftime("%Y-%m-%dT%H:00:00Z"), 600 + t.hour, READ))
                t += dt.timedelta(hours=1)
        write(folder, rm.TABLE, "hourly marginal rates", ["entity", "variable", "ts_utc", "value", "retrieved_at"], rows)


GD02 = f"On an average day in CAISO in {YEAR}, how many kilograms of CO2 per MWh separated the cleanest hour of the day from the dirtiest?"
BY_HOUR = "By hour of the day, how many kilograms of CO2 per MWh did {} emit in {}?"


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

    def answered(self, question, **kw):
        card = self.ask(question, **kw)
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))
        return card, card["numbers"]

    def refused(self, question, *said, **kw):
        card = self.ask(question, **kw)
        self.assertEqual(card["id"], "research_refusal", question)
        for s in said:
            self.assertIn(s, card["refusal"], question)
        return card


class ThePick(General):
    def test_the_set_s_question_and_other_wordings_of_the_hours_of_the_day_go_to_it(self):
        for question in (
                GD02.replace(str(YEAR), "2025"),
                "By hour of the day, how many kilograms of CO2 per MWh did CAISO's grid emit in 2025?",
                "Which hour of the day was the cleanest and which the dirtiest on the California grid in 2025, in kg of CO2 per MWh?",
                "What was the daily shape of the CO2 rate per MWh on the ERCOT grid in 2025?",
                "Hour by hour, how many kilograms of CO2 did a MWh carry on the California grid over the last twelve months?"):
            got = engine.pick(question)[0]
            self.assertIsNotNone(got, question)
            self.assertEqual(got.NAME, "grid_co2_rate", question)

    def test_the_sixth_thirty_s_two_questions_go_to_it(self):
        for question in ("Which grid had the lowest-carbon electricity in 2025: ERCOT, CAISO or SPP?",
                         "How clean is the Southwest Power Pool's grid at night compared with the daytime?",
                         "Which is the cleanest grid, ERCOT or CAISO, in 2025?",
                         "Which grid is the most carbon-intensive, ERCOT or CAISO?"):
            got = engine.pick(question)[0]
            self.assertIsNotNone(got, question)
            self.assertEqual(got.NAME, "grid_co2_rate", question)

    def test_it_takes_no_question_of_an_allowance_a_carbon_price_a_queue_a_load_or_a_battery(self):
        for question in (
                "What did a California carbon allowance cost per ton of CO2 in 2025?",
                "What was the carbon price at California's latest auction?",
                "What is the price of carbon in California?",
                "How much did a low-carbon fuel standard credit cost in California in 2025?",
                "How much low-carbon generation capacity is in the ERCOT queue?",
                "Which fuel has the lowest-carbon projects in the ERCOT queue?",
                "Is ERCOT's electricity low-carbon compared with CAISO's in 2025?",
                "What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 did it carry?",
                "How many tons of CO2 per MW did a 4-hour battery in ERCOT avoid at the grid's average rate?",
                "How many kilograms of CO2 per MWh does a gas turbine plant in Texas emit?"):
            got = engine.pick(question)[0]
            self.assertNotEqual(getattr(got, "NAME", None), "grid_co2_rate", question)

    def test_a_part_of_the_day_the_engine_names_and_a_held_grid_stay_refused_before_the_answer(self):
        for question, word in ((f"How many kilograms of CO2 per MWh did CAISO's grid emit in the solar hours of {YEAR}?", "solar hours"),
                               (f"How many kilograms of CO2 per MWh did ERCOT's grid emit in peak hours in {YEAR}?", "peak hours")):
            got, why = engine.pick(question)
            self.assertIsNone(got, question)
            self.assertEqual(why[0], "measure", question)
            self.assertIn(word, why[1][1], question)
        got, why = engine.pick("Which hour of the day was the cleanest on New York's grid in 2025, in kg of CO2 per MWh?")
        self.assertIsNone(got)
        self.assertEqual(why[0], "held")
        got, why = engine.pick("Which hour of the day was the cleanest on PJM's grid in 2025, in kg of CO2 per MWh?")
        self.assertIsNone(got)
        self.assertIn("PJM", why[1][0])
        got, why = engine.pick("Which hour of the day was the cleanest on Arizona's grid in 2025, in kg of CO2 per MWh?")
        self.assertIsNone(got)
        self.assertEqual((why[0], why[1][1]), ("place", "arizona"))


class TheHoursOfTheDay(General):
    def test_the_24_means_the_cleanest_and_the_dirtiest_hour_for_one_grid(self):
        card, n = self.answered(GD02)
        self.assertEqual((n["grids"], n["hours"], n["hours_period"], n["days_period"]), (1, 8760, 8760, 365))
        for k in range(24):      # the mean of each hour of the day on Pacific standard time, against the shape written into the table
            self.assertAlmostEqual(n[f"caiso_h{k:02d}_kg_mwh"], 100 + 10 * abs(k - 12), places=4, msg=k)
        self.assertEqual((n["caiso_cleanest_hour"], n["caiso_dirtiest_hour"], n["caiso_hours_of_day_ranked"]), (12, 0, 24))
        self.assertAlmostEqual(n["caiso_cleanest_kg_mwh"], 100.0, places=4)
        self.assertAlmostEqual(n["caiso_dirtiest_kg_mwh"], 220.0, places=4)
        self.assertAlmostEqual(n["caiso_cleanest_dirtiest_kg_apart"], 120.0, places=4)
        self.assertAlmostEqual(n["caiso_dirtiest_over_cleanest"], 2.2, places=4)
        self.assertAlmostEqual(n["caiso_kg_mwh"], 160.0, places=4)      # the plain mean of every hour: 100 + 10 * 144 / 24
        self.assertNotIn("ercot_kg_mwh", n)
        self.assertIn("the cleanest hour of the day began at 12:00 with 100.0 kg of CO2 per MWh and the dirtiest at 00:00 with 220.0 kg, 120.0 kg apart "
                      "(Pacific standard time)", card["subtitle"])
        self.assertIn(f"On an average day in {YEAR} on CAISO", card["subtitle"])
        self.assertIn("over the 8,760 hours it holds", card["subtitle"])
        self.assertIn("BY HOUR OF THE DAY", card["title"])
        # the card says which clock, how the mean is made and what it is not
        for said in ("Pacific standard time (UTC-8) for CAISO", "no daylight saving shift", "not weighted by the grid's demand",
                     "cut on the UTC clock", "16:00 of the day before on Pacific standard time", "a tie goes to the earlier hour",
                     "not what one more MWh of load would add", "no marginal rate is given by hour of the day", "no missing hour is filled"):
            self.assertIn(said, card["why"], said)
        self.assertIn("Pacific standard time, UTC-8, for CAISO", card["answers"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"] + card["answers"])
        # the chart: one line of 24 values, the hours named by their start
        self.assertEqual(card["chart"]["kind"], "lines")
        self.assertEqual((card["chart"]["x"][0], card["chart"]["x"][12], len(card["chart"]["x"])), ("00:00", "12:00", 24))
        self.assertEqual(card["chart"]["series"][0]["values"][12], 100.0)
        # the file: one row for each hour of the day, each held on every day of the year
        rows = [r for r in card["rows"] if r["measure"] == q.HOUR_MEASURE]
        self.assertEqual((len(rows), {r["hours"] for r in rows}, {r["ranked"] for r in rows}), (24, {365}, {1}))
        self.assertEqual({r["zone"] for r in rows}, {"Pacific standard time (UTC-8)"})

    def test_the_python_file_reprints_every_figure(self):
        card, n = self.answered(BY_HOUR.format("ERCOT's grid", YEAR) + " Against CAISO's?")
        rep = card["reproduced"]
        self.assertTrue(rep["python_all_matched"], rep)
        figures = {k for k, v in n.items() if not isinstance(v, str)}
        self.assertEqual(figures - {x["key"] for x in rep["python"]}, set())
        self.assertIn("hour_of_day", card["do_file"])
        self.assertNotIn("///", card["do_file"])

    def test_three_wordings_give_the_same_numbers(self):
        seen = [self.answered(question)[1] for question in (
            GD02, BY_HOUR.format("CAISO's grid", YEAR),
            f"Which hour of the day was the cleanest and which the dirtiest on the California grid in {YEAR}, in kg of CO2 per MWh?")]
        self.assertEqual(seen[0], seen[1])
        self.assertEqual(seen[0], seen[2])

    def test_ercot_and_spp_are_read_on_central_standard_time(self):
        card, n = self.answered(BY_HOUR.format("ERCOT's grid", YEAR))
        for k in range(24):
            self.assertAlmostEqual(n[f"ercot_h{k:02d}_kg_mwh"], 300 + 10 * k, places=4, msg=k)
        self.assertEqual((n["ercot_cleanest_hour"], n["ercot_dirtiest_hour"]), (0, 23))
        self.assertAlmostEqual(n["ercot_cleanest_dirtiest_kg_apart"], 230.0, places=4)
        self.assertIn("Central standard time (UTC-6) for ERCOT", card["why"])
        self.assertIn("18:00 of the day before on Central standard time", card["why"])
        card, n = self.answered(BY_HOUR.format("the SPP grid", YEAR))
        self.assertEqual((n["spp_cleanest_hour"], n["spp_dirtiest_hour"]), (0, 23))
        self.assertAlmostEqual(n["spp_h07_kg_mwh"], 507.0, places=4)
        self.assertIn("Central standard time (UTC-6) for SPP", card["why"])

    def test_the_clock_is_standard_time_in_january_and_in_july(self):
        # a rate of 1,000 in the hour from 20:00 UTC on each day of January and of July, 200 in every other hour. 20:00 UTC is 12:00 Pacific
        # standard time in both months; on the wall clock July's would be 13:00 (daylight saving time). All 62 hours are in the 12:00 mean,
        # and 13:00 holds none of them
        def marked(i):
            return 1000 if i % 24 == 20 and (i // 24 in JANUARY or i // 24 in JULY) else 200
        card, n = self.answered(GD02, shapes={"CISO": marked})
        self.assertAlmostEqual(n["caiso_h12_kg_mwh"], round((62 * 1000 + 303 * 200) / 365, 4), places=4)
        self.assertAlmostEqual(n["caiso_h13_kg_mwh"], 200.0, places=4)
        self.assertAlmostEqual(n["caiso_h11_kg_mwh"], 200.0, places=4)
        self.assertEqual((n["caiso_dirtiest_hour"], n["caiso_cleanest_hour"]), (12, 0))      # 23 hours tie at 200: the earliest is named
        # ERCOT the same way: 18:00 UTC is 12:00 Central standard time, 13:00 on July's wall clock
        card, n = self.answered(BY_HOUR.format("ERCOT's grid", YEAR), shapes={"ERCO": lambda i: 1000 if i % 24 == 18 and i // 24 in JULY else 200})
        self.assertAlmostEqual(n["ercot_h12_kg_mwh"], round((31 * 1000 + 334 * 200) / 365, 4), places=4)
        self.assertAlmostEqual(n["ercot_h13_kg_mwh"], 200.0, places=4)
        # and every hour of the day holds 365 hours: the day of a daylight saving change is 24 hours long on this clock
        self.assertEqual({r["hours"] for r in card["rows"] if r["measure"] == q.HOUR_MEASURE}, {365})

    def test_a_tie_goes_to_the_earlier_hour(self):
        card, n = self.answered(GD02, shapes={"CISO": lambda i: 100 if pacific(i) in (3, 9) else 300 if pacific(i) in (5, 21) else 200})
        self.assertEqual((n["caiso_cleanest_hour"], n["caiso_dirtiest_hour"]), (3, 5))
        self.assertAlmostEqual(n["caiso_cleanest_dirtiest_kg_apart"], 200.0, places=4)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])


class TheFloor(General):
    def lacking(self, days):
        """CAISO without the hour from 12:00 Pacific standard time (20:00 UTC) on the first `days` days of the year."""
        return {"CISO": [i for i in range(8760) if i % 24 == 20 and i // 24 < days]}

    def test_an_hour_of_the_day_under_the_floor_is_named_and_not_ranked(self):
        # 12:00 is the cleanest hour of the made-up shape, and it is held on 335 of 365 days (91.8 percent). The year still holds 99.7 percent
        card, n = self.answered(GD02, lacks=self.lacking(30))
        self.assertEqual((n["hours"], n["caiso_hours_of_day_ranked"]), (8730, 23))
        self.assertEqual(n["caiso_cleanest_hour"], 11)      # 11:00 and 13:00 tie at 110: the earlier; 12:00 is not ranked
        self.assertAlmostEqual(n["caiso_cleanest_kg_mwh"], 110.0, places=4)
        self.assertAlmostEqual(n["caiso_h12_kg_mwh"], 100.0, places=4)      # its mean over the days it holds stays in the file and the numbers
        self.assertIn("On CAISO the hour of the day from 12:00 (335 days) is held on under 95 percent of the period's 365 days and is not ranked",
                      card["subtitle"])
        self.assertIn("23 of the 24 hours of the day are ranked", card["why"])
        self.assertIn("Not ranked on CAISO, each with its mean over the days it holds: 12:00 (335 of 365 days, 100.0 kg)", card["why"])
        row = next(r for r in card["rows"] if r["measure"] == q.HOUR_MEASURE and r["hour_of_day"] == 12)
        self.assertEqual((row["hours"], row["ranked"]), (335, 0))
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_the_floor_s_edge_is_95_percent_of_the_period_s_days(self):
        # 95 percent of 365 days is 346.75: an hour of the day held on 347 days is ranked, one held on 346 is not
        card, n = self.answered(GD02, lacks=self.lacking(18))
        self.assertEqual((n["caiso_hours_of_day_ranked"], n["caiso_cleanest_hour"]), (24, 12))
        self.assertNotIn("not ranked", card["subtitle"])
        card, n = self.answered(GD02, lacks=self.lacking(19))
        self.assertEqual((n["caiso_hours_of_day_ranked"], n["caiso_cleanest_hour"]), (23, 11))
        self.assertIn("12:00 (346 days)", card["subtitle"])

    def test_a_grid_under_the_floor_for_the_period_is_refused_with_its_count(self):
        self.refused(BY_HOUR.format("the SPP grid", YEAR), "SPP 7,860 of 8,760 hours", lacks={"SWPP": range(900)})


class TwoGrids(General):
    def test_each_grid_s_own_hours_over_the_hours_both_hold(self):
        # CAISO lacks the year's first 300 hours (96.6 percent held): ERCOT's hours of the day are then counted over CAISO's hours too
        card, n = self.answered(BY_HOUR.format("ERCOT's grid", YEAR) + " Against CAISO's?", lacks={"CISO": range(300)})
        self.assertEqual((n["grids"], n["hours"], n["hours_period"]), (2, 8460, 8760))
        self.assertEqual((n["ercot_cleanest_hour"], n["ercot_dirtiest_hour"], n["caiso_cleanest_hour"], n["caiso_dirtiest_hour"]), (0, 23, 12, 0))
        self.assertAlmostEqual(n["ercot_cleanest_dirtiest_kg_apart"], 230.0, places=4)
        self.assertAlmostEqual(n["caiso_cleanest_dirtiest_kg_apart"], 120.0, places=4)
        self.assertEqual((n["widest_grid"], n["narrowest_grid"]), ("ERCOT", "CAISO"))
        self.assertEqual((n["ercot_hours_of_day_ranked"], n["caiso_hours_of_day_ranked"]), (24, 24))
        # 300 hours less: twelve or thirteen days less in each hour of the day, for both grids
        counts = {(r["grid"], r["hours"]) for r in card["rows"] if r["measure"] == q.HOUR_MEASURE}
        self.assertEqual(counts, {("ERCOT", 352), ("ERCOT", 353), ("CAISO", 352), ("CAISO", 353)})
        self.assertIn("the dirtiest hour of the day carried 230.0 kg of CO2 per MWh more than the cleanest on ERCOT (300.0 kg in the hour from 00:00, "
                      "530.0 kg from 23:00, Central standard time) and 120.0 kg more on CAISO (100.0 kg in the hour from 12:00, 220.0 kg from 00:00, "
                      "Pacific standard time), over the same 8,460 hours every grid compared holds", card["subtitle"])
        self.assertIn("widest on ERCOT and narrowest on CAISO", card["why"])
        self.assertEqual(len(card["chart"]["series"]), 2)
        self.assertIn("each grid's own local standard time", card["chart"]["x_label"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_a_grid_under_the_floor_is_left_out_by_name(self):
        card, n = self.answered(f"By hour of the day, how many kilograms of CO2 per MWh did the grids of ERCOT, CAISO and SPP emit in {YEAR}?",
                                lacks={"SWPP": range(900)})
        self.assertEqual(n["grids"], 2)
        self.assertNotIn("spp_cleanest_hour", n)
        self.assertIn("SPP was named and is left out: it holds an hourly CO2 rate in 7,860 of the period's 8,760 hours", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_the_period_s_mean_is_the_yearly_card_s_over_the_same_hours(self):
        _card, by_hour = self.answered(BY_HOUR.format("ERCOT's grid", YEAR) + " Against CAISO's?", lacks={"CISO": range(300)})
        card, year = self.answered(f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average in {YEAR}, against CAISO's?",
                                   lacks={"CISO": range(300)})
        self.assertEqual(by_hour["hours"], year["hours"])
        self.assertAlmostEqual(by_hour["ercot_kg_mwh"], year["ercot_kg_mwh"], places=3)
        self.assertAlmostEqual(by_hour["caiso_kg_mwh"], year["caiso_kg_mwh"], places=3)
        # and the yearly card is as it was: its own title, its own numbers, no hour of the day
        self.assertEqual(card["title"], q.TITLE)
        self.assertEqual([k for k in year if "cleanest" in k or "dirtiest" in k or "_h0" in k or "days" in k], [])
        self.assertEqual({r["measure"] for r in card["rows"]}, {"average"})
        self.assertIn("On average in 2019, a MWh carried", card["subtitle"])
        self.assertEqual((year["lowest_grid"], year["highest_grid"]), ("CAISO", "ERCOT"))


class TheRefusals(General):
    def test_a_part_of_the_day_is_refused_by_name_and_told_what_is_read(self):
        for question, word in ((f"How many kilograms of CO2 per MWh did ERCOT's grid emit overnight in {YEAR}?", "overnight"),
                               (f"How many kilograms of CO2 per MWh did ERCOT's grid emit in the evening in {YEAR}?", "evening"),
                               # chain 910 (session 23184, the sixteenth thirty's rf04): "between 10 a.m. and 4 p.m." stood here, refused;
                               # a window of the day is read from the 24 hours since then (pinned below on these tables)
                               (f"Which hour of the day was the cleanest on ERCOT's grid on weekends in {YEAR}, in kg of CO2 per MWh?", "weekends")):
            card = self.ask(question)
            self.assertEqual(card["id"], "research_refusal", question)
            if word != "weekends":      # the engine names weekends itself, before the answer is asked
                self.assertIn(f"part of the day or the week ({word})", card["refusal"], question)
                self.assertIn("the mean in each of the 24 hours of the day", card["refusal"], question)
            self.assertIn(word.split(",")[0], card["refusal"], question)
        # session 23184: ERCOT's made-up rate is 300 plus 10 for each hour after midnight, so the hours beginning 10 a.m. to 3 p.m. average 425
        n = self.ask(f"How many kilograms of CO2 per MWh did ERCOT's grid emit on average between 10 a.m. and 4 p.m. in {YEAR}?")["numbers"]
        self.assertEqual(n["ercot_window1_kg_mwh"], 425.0)

    def test_a_season_with_the_hours_of_the_day_is_refused_by_name(self):
        self.refused(f"Which hour of the day was the cleanest on CAISO's grid in the summer of {YEAR}, in kg of CO2 per MWh?", "summer")
        self.refused(f"What was the daily shape of the CO2 rate per MWh on the ERCOT grid in the winter of {YEAR}?", "winter")

    def test_the_months_of_the_period_stay_refused_by_name(self):
        # the words were the flat-load answer's until session 23040 took them out of its list; this answer keeps its own
        # Chain 910 (session 23175, the sixteenth thirty's ra04): the months of the period are ranked by the rate answer since then. The three
        # questions that ask for the months alone are answered (every month level on these tables, said as such); the hours of the day in
        # each month stay refused by name
        for question, grid in ((f"In which month of {YEAR} did ERCOT's grid emit the most CO2 per MWh?", "ERCOT"),
                               (f"How many kilograms of CO2 per MWh did CAISO's grid emit by month in {YEAR}?", "CAISO"),
                               (f"What was the cleanest month of {YEAR} on the CAISO grid, in kg of CO2 per MWh?", "CAISO")):
            card = self.ask(question)
            self.assertEqual(card.get("id"), "grid_co2_rate", card.get("refusal"))
            self.assertEqual(card["numbers"][f"{grid.lower()}_months_ranked"], 12, question)
            self.assertIn("every one of the 12 months ranked averaged the same CO2 rate", card["subtitle"], question)
        self.refused(f"Which hour of the day was the cleanest on CAISO's grid in each month of {YEAR}, in kg of CO2 per MWh?",
                     "a span this answer does not read (each month)")

    def test_one_hour_of_the_year_is_refused_by_name(self):
        self.refused(f"What was the single dirtiest hour of {YEAR} on ERCOT's grid, in kg of CO2 per MWh?", "single dirtiest hour", "names no single hour")
        self.refused(f"What was the cleanest hour of {YEAR} on CAISO's grid, in kg of CO2 per MWh?", f"hour of {YEAR}")
        self.refused(f"On which day of {YEAR} did ERCOT's grid emit the most CO2 per MWh?", "which day")

    def test_the_marginal_rate_by_hour_of_the_day_is_refused_and_names_the_table(self):
        question = f"What was the marginal CO2 rate per MWh by hour of the day on the ERCOT grid in {YEAR}?"
        card = self.refused(question, rm.TABLE, "not on this machine")      # a machine without the table: as the yearly figure refuses
        card = self.refused(question, rm.TABLE, "the marginal rate by hour of the day", marginal=True)      # and a machine that holds it
        self.assertNotIn("kg of CO2 per MWh on ERCOT", card["refusal"])
        self.refused(f"By hour of the day, what were both rates of CO2 per MWh on the CAISO grid in {YEAR}?", rm.TABLE, marginal=True)

    def test_a_share_is_refused_by_name(self):
        self.refused(f"What share of ERCOT's electricity was the lowest-carbon in {YEAR}?", "asks for a share")

    def test_two_years_and_a_year_not_held_are_refused(self):
        self.refused(f"By hour of the day, how many kilograms of CO2 per MWh did CAISO's grid emit in {YEAR} and in 2018?", "more than one year")
        self.refused("By hour of the day, how many kilograms of CO2 per MWh did CAISO's grid emit in 2017?", "CAISO 0 of 8,760 hours")


class TheSixthThirty(General):
    def test_the_lowest_carbon_electricity_gets_the_yearly_card_grid_against_grid(self):
        # hd03: CAISO and ERCOT over the same hours, SPP under the floor left out by name
        card, n = self.answered(f"Which grid had the lowest-carbon electricity in {YEAR}: ERCOT, CAISO or SPP?", lacks={"SWPP": range(900)})
        self.assertEqual((n["grids"], n["hours"]), (2, 8760))
        self.assertAlmostEqual(n["ercot_kg_mwh"], 415.0, places=4)      # 300 + 10 * 11.5
        self.assertAlmostEqual(n["caiso_kg_mwh"], 160.0, places=4)
        self.assertEqual((n["lowest_grid"], n["highest_grid"]), ("CAISO", "ERCOT"))
        self.assertNotIn("caiso_cleanest_hour", n)
        self.assertEqual(card["title"], q.TITLE)
        self.assertIn("160.0 kg of CO2 on CAISO and 415.0 kg of CO2 on ERCOT", card["subtitle"])
        self.assertIn("SPP was named and is left out: it holds an hourly CO2 rate in 7,860 of the period's 8,760 hours", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        # all three when all three hold the year
        card, n = self.answered(f"Which grid had the lowest-carbon electricity in {YEAR}: ERCOT, CAISO or SPP?")
        self.assertEqual((n["grids"], n["lowest_grid"], n["highest_grid"]), (3, "CAISO", "SPP"))

    def test_night_against_daytime_is_refused_by_name_and_names_spp_s_hours(self):
        # hc05: never a whole period's figure. SPP under the floor for the twelve months: its count is in the refusal
        question = "How clean is the Southwest Power Pool's grid at night compared with the daytime?"
        card = self.refused(question, "part of the day or the week (night, daytime)", "the mean in each of the 24 hours of the day",
                            "SPP holds an hourly CO2 rate in 7,860 of the 8,760 hours in the twelve months from 2019-01 to 2019-12, under 95 percent",
                            lacks={"SWPP": range(900)})
        self.assertNotIn("a MWh carried", card["refusal"])
        # SPP holding the period: still refused, and no count is added
        card = self.refused(question, "part of the day or the week (night, daytime)")
        self.assertNotIn("SPP holds an hourly CO2 rate", card["refusal"])


if __name__ == "__main__":
    unittest.main()
