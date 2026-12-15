"""Chain 910 (session 23030): the Research answer battery_dollars_tons (the fourth thirty's fb01, fb02, fb03 and fd05).

A modeled battery in ERCOT and in CAISO, one against the other or one alone: the dollars from battery_stack_monthly and the
tons of CO2 its dispatch avoids or adds, computed the battery tab's own way (warehouse/derived/battery_carbon.py) at the
grid's average rate and, when asked, at EPA AVERT's marginal rate (battery_carbon_marginal.py's reader). Pinned here:

  the pick      three wordings and the thirty's four questions come here; the neighbours keep theirs; a held grid, a
                forecast and a battery's making do not (no table needed)
  the question  the grids, the duration, the strategy, the dollars and the rates it reads; and each refusal by name: SPP,
                a duration not modeled, a period other than the last twelve months, a real battery or a fleet, a stated
                size, another step of efficiency or cycles, a ratio, another gas
  a MADE-UP     one year of made-up hourly tables written into a temporary folder (every price, rate and revenue is
  world         invented: a pattern, not data), built so that the model's dispatch can be worked out by hand: energy
                prices by local standard hour with five cheap hours (1 to 5) and four dear ones (17 to 20), every ancillary
                price 0, so a 4-hour battery charges 1 MW in the four cheapest hours and 4/eta - 4 in the fifth, and
                discharges 1 MW in the three dearest and 4 x eta - 3 in the fourth (eta the square root of 0.86), and ends
                each day empty. The whole model runs on it (the builder's own check that it reproduces the monthly table
                included), at the average rate and at the marginal rate, and the card's dollars and tons are held against
                that arithmetic, with the days left out, the unlike windows of two grids, the sign said in words and the
                Python file reprinting every number.

No test reads a warehouse table, the network or the live database. RESEARCH_GENERAL is set to off around each test and
put back after it. The made-up year runs the model's linear program about 365 times a grid and a rate, a few seconds each.
"""
import calendar
import datetime as dt
import math
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_dollars_tons as mod  # noqa: E402
import research_marginal as rm  # noqa: E402
from research_common import NoData  # noqa: E402

WORDINGS = ["What did a modeled 4-hour battery earn per MW in ERCOT against CAISO over the last twelve months, and how many tons of CO2 did it avoid "
            "or add at the average rate?",
            "Over the past 12 months, what revenue per MW did a modeled four-hour battery make in Texas compared with California, and how much carbon "
            "did its dispatch avoid or add at each grid's average rate?",
            "ERCOT versus CAISO, a modeled 4-hour battery over the last twelve months: dollars earned per MW and tons of CO2 avoided or added at the "
            "grid's average rate?"]
THIRTY = ["At the marginal rate, how many tons of CO2 did a 2-hour battery in CAISO avoid per MW over the last twelve months?",
          "Does a 4-hour battery in ERCOT add or avoid CO2 at the grid's average rate, and does the sign change at the marginal rate?",
          "Is the CO2 a 4-hour battery avoids in California larger at the marginal rate than at the average rate?"]

# ---------------------------------------------------------------------------------------------------------------------------
# the made-up world
ETA = math.sqrt(0.86)
C5, D4 = 4 / ETA - 4, 4 * ETA - 3      # the part hours: the fifth cheapest hour's charge, the fourth dearest hour's discharge, MW
STD = {"ercot": -6, "caiso": -8}       # local standard time, hours from UTC
CHEAP, DEAR = {1: 10.0, 2: 11.0, 3: 12.0, 4: 13.0, 5: 14.0}, {17: 90.0, 18: 91.0, 19: 92.0, 20: 93.0}
DAILY_USD = 93 + 92 + 91 + 90 * D4 - (10 + 11 + 12 + 13 + 14 * C5)
AVERAGE = {"ercot": lambda h: 100.0 + 10 * h, "caiso": lambda h: 500.0 - 10 * h}                     # kg per MWh by local standard hour
MARGINAL = {"ercot": lambda m, h: 400.0 + 5 * m + 7 * h, "caiso": lambda m, h: 200.0 + 3 * m + 4 * h}   # by month and local standard hour
ENTITY = {"ercot": "ercot:HB_HUBAVG", "caiso": "caiso:TH_SP15_GEN-APND"}
BA = {"ercot": "eia930:ERCO", "caiso": "eia930:CISO"}
AVERT = {"ercot": "avert:texas", "caiso": "avert:california"}
MONTHS = {"ercot": [f"2030-{m:02d}" for m in range(1, 13)], "caiso": [f"2030-{m:02d}" for m in range(1, 13)] + ["2031-01"]}
PRICE_GAP = "2030-10-31"                                   # ERCOT: one energy price of this local day is not held, so the model leaves the day out
RATE_GAPS = ["2030-03-10", "2030-07-04", "2030-07-05"]     # ERCOT: no average rate in a discharging hour of these days
FIRST, LAST = dt.datetime(2030, 1, 1), dt.datetime(2031, 2, 2)
MADE_UP = "MADE-UP ROWS FOR A TEST (tests/test_session23030_research_battery_dollars_tons.py): no figure here is a real one"
SERIES = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage"


def price(h):
    return CHEAP.get(h, DEAR.get(h, 40.0 + 0.1 * h))


def daily_kg(rate):
    """One day's kg avoided per MW at a rate given by local standard hour: the discharge's less the charge's; the day ends empty."""
    return rate(20) + rate(19) + rate(18) + D4 * rate(17) - (rate(1) + rate(2) + rate(3) + rate(4) + C5 * rate(5))


def days_of(month, grid):
    y, m = int(month[:4]), int(month[5:7])
    return calendar.monthrange(y, m)[1] - (1 if grid == "ercot" and month == PRICE_GAP[:7] else 0)


def hours():
    t = FIRST
    while t < LAST:
        yield t
        t += dt.timedelta(hours=1)


def stamp(t):
    return t.strftime("%Y-%m-%dT%H:00:00Z")


def write_file(folder, name, head, columns, lines, retrieved="20310203T000000Z"):
    with open(os.path.join(folder, name + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# {MADE_UP}\n# {head}\n# Retrieved: {retrieved} (UTC) by a test\n# License: public.\n")
        f.write(columns + "\n" + "\n".join(lines) + "\n")


def monthly_lines(wrong=None):
    """The made-up battery_stack_monthly: each month's revenue is its solved days times the day's revenue worked out by hand."""
    out = []
    for grid, months in MONTHS.items():
        for month in months:
            held, in_month = days_of(month, grid), calendar.monthrange(int(month[:4]), int(month[5:7]))[1]
            total = round(held * DAILY_USD, 4) + (25.0 if wrong == (grid, month) else 0.0)
            for metric, value, unit in (("revenue_total_usd_per_mw", total, "USD/MW"), ("revenue_energy_usd_per_mw", total, "USD/MW"),
                                        ("revenue_ancillary_usd_per_mw", 0.0, "USD/MW"), ("days_held", float(held), "count"),
                                        ("days_in_month", float(in_month), "count"), ("days_left_out", float(in_month - held), "count")):
                out.append(f"{ENTITY[grid]},foresight_4h_{metric},{month}-01T00:00:00Z,{value},{unit},P1M,US,{grid},{ENTITY[grid].split(':')[1]},"
                           f"test:made_up,,2031-02-01T00:00:00Z,,foresight,4,{metric}")
    for metric in ("revenue_total_usd_per_mw", "days_held", "days_in_month"):      # an entity the answer must never read
        out.append(f"nyiso:MADE_UP,foresight_4h_{metric},2030-06-01T00:00:00Z,777777.0,USD/MW,P1M,US,nyiso,MADE_UP,test:made_up,,2031-02-01T00:00:00Z,,"
                   f"foresight,4,{metric}")
    return out


def write_monthly(folder, wrong=None):
    write_file(folder, "battery_stack_monthly", "the battery revenue stack, per MW, by market, hub, duration, strategy and local month (made up)",
               SERIES + ",x_strategy,x_duration_hours,x_metric", monthly_lines(wrong))


def write_world(folder):
    """Every table the answer and the model behind it read, made up for 1 January 2030 to 1 February 2031."""
    write_monthly(folder)
    hub = {"ercot": [], "caiso": []}
    reserve = {"ercot": [], "caiso": []}
    rate = []
    products = {"ercot": [(f"ercot:{k}", "mcpc_dam") for k in ("REGUP", "REGDN", "RRS", "ECRS", "NSPIN")],
                "caiso": [("caiso:AS_CAISO_EXP", f"as_price_dam_{k}") for k in ("ru", "rd", "sr", "nr")]}
    gap_hour = dt.datetime(2030, 10, 31, 12) - dt.timedelta(hours=STD["ercot"])               # a midday hour of the local day
    no_rate = {dt.datetime.strptime(d, "%Y-%m-%d") + dt.timedelta(hours=18 - STD["ercot"]) for d in RATE_GAPS}      # local standard hour 18
    for t in hours():
        ts = stamp(t)
        for grid in ("ercot", "caiso"):
            local = t + dt.timedelta(hours=STD[grid])
            node = ENTITY[grid].split(":")[1]
            if not (grid == "ercot" and t == gap_hour):
                hub[grid].append(f"{ENTITY[grid]},lmp_rtm,{ts},{price(local.hour)},USD/MWh,PT1H,US,{grid}_rtm,{node},test:made_up,,2031-02-01T00:00:00Z,")
            for entity, variable in products[grid]:
                reserve[grid].append(f"{entity},{variable},{ts},0.0,USD/MW-hour,PT1H,US,{grid}_dam,{entity.split(':')[1]},test:made_up,,2031-02-01T00:00:00Z,")
            if not (grid == "ercot" and t in no_rate):
                read = "2031-02-05T00:00:00Z" if grid == "ercot" and ts.startswith("2030-07-1") else "2031-02-02T00:00:00Z"
                rate.append(f"{BA[grid]},intensity_demand,{ts},{AVERAGE[grid](local.hour)},kgCO2/MWh,PT1H,US,,,test:made_up,,{read},,{BA[grid][-4:].lower()}")
        if t.day == 1 and t.month == 6:      # rows the answer must never read: another variable, a held grid
            rate.append(f"eia930:ERCO,intensity_generation,{ts},99999.0,kgCO2/MWh,PT1H,US,,,test:made_up,,2031-02-02T00:00:00Z,,erco")
            rate.append(f"eia930:NYIS,intensity_demand,{ts},88888.0,kgCO2/MWh,PT1H,US,,,test:made_up,,2031-02-02T00:00:00Z,,nyis")
    write_file(folder, "ercot_all_hub_prices_history", "ERCOT's hub prices, hourly (made up)", SERIES, hub["ercot"])
    # the rolling table: CAISO's hours, ERCOT's first hour (the model takes ERCOT's from the history and only later hours from here), and a
    # held grid's row the model must never keep
    write_file(folder, "iso_rtm_hub_prices", "real-time hub prices (made up)", SERIES,
               hub["caiso"] + [hub["ercot"][0].replace(",lmp_rtm,", ",lmp_rtm_15m_mean,"),
                               "miso:INDIANA.HUB,lmp_rtm,2030-06-01T00:00:00Z,999999.0,USD/MWh,PT1H,US,miso_rtm,INDIANA.HUB,test:made_up,,2031-02-01T00:00:00Z,"])
    write_file(folder, "ercot_as_prices", "ERCOT's ancillary prices (made up: every price 0)", SERIES, reserve["ercot"])
    write_file(folder, "caiso_as_prices", "CAISO's ancillary prices (made up: every price 0)", SERIES, reserve["caiso"])
    write_file(folder, "carbon_intensity_hourly", "carbon intensity per balancing authority, hourly (made up)", SERIES + ",ba", rate)


def write_marginal(folder):
    lines = []
    for grid, entity in AVERT.items():
        t = dt.datetime(2023, 1, 1)
        while t.year == 2023:      # t is local standard time; every hour of a cell holds the cell's own made-up rate
            lines.append(f"{entity},{rm.VARIABLE},{stamp(t - dt.timedelta(hours=STD[grid]))},{MARGINAL[grid](t.month, t.hour)},2031-02-04T00:00:00Z")
            t += dt.timedelta(hours=1)
    write_file(folder, rm.TABLE, "hourly marginal CO2 rates (made up)", "entity,variable,ts_utc,value,retrieved_at", lines, retrieved="20310204T000000Z")


def expected_usd(grid, months):
    return sum(round(days_of(m, grid) * DAILY_USD, 4) for m in months)


# ---------------------------------------------------------------------------------------------------------------------------
class General(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)


class ThePick(General):
    def test_three_wordings_and_the_thirtys_questions_come_here(self):
        for q in WORDINGS + THIRTY + [mod.EXAMPLE]:
            got, _ = engine.pick(q)
            self.assertIsNotNone(got, q)
            self.assertEqual(got.NAME, "battery_dollars_tons", q)

    def test_the_neighbours_keep_their_questions(self):
        for q, name in (("What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months, and how far was the lowest month below the highest?",
                         "battery_month_revenue"),
                        ("In which hours of the year does a 2 hour battery in Texas earn half of its revenue?", "battery_half_revenue_texas"),
                        ("How many MW of battery storage were operating in ERCOT at the end of each year?", "battery_fleet_years"),
                        ("What was the highest hourly battery discharge in ERCOT in August 2026, in MW?", "ercot_battery_month"),
                        ("What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 did it carry?",
                         "flat_load_dollars_tons")):
            got, _ = engine.pick(q)
            self.assertIsNotNone(got, q)
            self.assertEqual(got.NAME, name, q)
        for name in ("q_battery_month_revenue", "q_battery_half_revenue", "q_battery_spread_hubs", "q_battery_fleet_years", "q_battery_capacity",
                     "q_battery_counties"):      # each neighbour's own example stays its own
            other = engine.load(name)
            own = getattr(other, "EXAMPLE", other.ASKS)
            got, _ = engine.pick(own)
            self.assertTrue(got is None or got.NAME != "battery_dollars_tons", own)

    def test_a_battery_question_with_no_co2_word_never_comes_here(self):
        for q in ("What did a modeled 4-hour battery earn per MW in ERCOT against CAISO over the last twelve months?",
                  "How many MW of batteries were operating in Texas at the end of 2025?",
                  "What is the spread between the cheapest and the dearest hours for a 4-hour battery in ERCOT?"):
            got, _ = engine.pick(q)
            self.assertTrue(got is None or got.NAME != "battery_dollars_tons", q)

    def test_questions_refused_before_the_answer_is_asked(self):
        for q, kind in (("How many tons of CO2 did a modeled 4-hour battery in New York avoid at the average rate over the last twelve months?", "held"),
                        ("How many tons of CO2 did a modeled 4-hour battery in New England avoid at the average rate over the last twelve months?", "held"),
                        ("How many tons of CO2 did a modeled 4-hour battery in MISO avoid at the average rate over the last twelve months?", "held"),
                        ("How many tons of CO2 will a 4-hour battery in ERCOT avoid next year?", "none"),
                        ("How many tons of CO2 is a 4-hour battery in ERCOT forecast to avoid at the average rate?", "none"),
                        ("How many tons of CO2 did a 4-hour battery on the grid in Arizona avoid at the average rate over the last twelve months?", "place")):
            got, why = engine.pick(q)
            self.assertIsNone(got, q)
            self.assertEqual(why[0], kind, q)

    def test_the_co2_of_making_a_battery_is_another_question(self):
        for q in ("How many tons of CO2 does manufacturing a 4-hour battery in Texas emit?",
                  "How many tons of CO2 would batteries avoid by absorbing curtailed solar in California each hour?",
                  "What is the lifecycle carbon footprint of a 4-hour battery in California, in tons?"):
            got, _ = engine.pick(q)
            self.assertTrue(got is None or got.NAME != "battery_dollars_tons", q)


class TheQuestion(General):
    def test_grids_duration_strategy_dollars_and_rates_are_read(self):
        a = mod.read_question(WORDINGS[0])
        self.assertEqual((a["grids"], a["duration"], a["strategy"], a["usd"], a["rates"]), (["ercot", "caiso"], 4, "foresight", True, ["average"]))
        self.assertEqual(len(a["unsaid"]), 1)      # the strategy was not named, and the card says so
        a = mod.read_question(WORDINGS[1])
        self.assertEqual((a["grids"], a["duration"], a["usd"], a["rates"]), (["ercot", "caiso"], 4, True, ["average"]))
        a = mod.read_question(THIRTY[0])
        self.assertEqual((a["grids"], a["duration"], a["usd"], a["rates"]), (["caiso"], 2, False, ["marginal"]))
        a = mod.read_question(THIRTY[1])
        self.assertEqual((a["grids"], a["duration"], a["usd"], a["rates"]), (["ercot"], 4, False, ["average", "marginal"]))
        a = mod.read_question(THIRTY[2])
        self.assertEqual((a["grids"], a["duration"], a["rates"]), (["caiso"], 4, ["average", "marginal"]))
        a = mod.read_question("How many tons of CO2 did an eight-hour battery in Texas avoid on the day-ahead schedule at the grid's average rate?")
        self.assertEqual((a["grids"], a["duration"], a["strategy"], a["unsaid"]), (["ercot"], 8, "dayahead", []))
        a = mod.read_question("Does a modeled battery add or avoid CO2 on the grid at the average rate?")
        self.assertEqual((a["grids"], a["duration"], a["strategy"]), (["ercot", "caiso"], 4, "foresight"))
        self.assertEqual(len(a["unsaid"]), 3)      # no grid, no duration, no strategy: each is said

    def test_what_it_does_not_give_is_refused_by_name(self):
        tail = " avoid at the grid's average rate over the last twelve months?"
        for q, word in (("How many tons of CO2 did a modeled 4-hour battery in SPP" + tail, "review table"),
                        ("How many tons of CO2 did a modeled 4-hour battery in ERCOT and in the Southwest Power Pool" + tail, "that is not public"),
                        ("How many tons of CO2 did a modeled 6-hour battery in ERCOT" + tail, "6-hour battery is not modeled"),
                        ("How many tons of CO2 did a 2-hour and a 4-hour battery in ERCOT" + tail, "two durations"),
                        ("How many tons of CO2 did ERCOT's battery fleet" + tail, "not of a real battery or a fleet"),
                        ("How many tons of CO2 did the batteries operating in CAISO" + tail, "not of a real battery or a fleet"),
                        ("How many tons of CO2 did a real 4-hour battery in ERCOT actually" + tail, "not of a real battery or a fleet"),
                        ("How many tons of CO2 did batteries in Texas" + tail, "not of a real battery or a fleet"),
                        ("How many tons of CO2 did a 100 MW 4-hour battery in ERCOT" + tail, "not scaled here"),
                        ("How many tons of CO2 did a 4-hour battery in ERCOT at 92 percent round trip efficiency" + tail, "default step only"),
                        ("How many tons of CO2 did a 4-hour battery in ERCOT at two cycles a day" + tail, "default step only"),
                        ("How many dollars per ton of CO2 avoided did a 4-hour battery in ERCOT earn over the last twelve months?", "no ratio"),
                        ("How many tons of CO2 and NOx did a 4-hour battery in ERCOT" + tail, "only CO2 is held"),
                        ("How many tons of CO2 did a 4-hour battery at ERCOT's West hub" + tail, "hub average"),
                        ("How many tons of CO2 is a 4-hour battery in ERCOT projected to" + tail, "not forecasts"),
                        ("How many tons of CO2 did a 4-hour battery in ERCOT with perfect foresight and on the day-ahead schedule" + tail, "two strategies")):
            with self.assertRaises(NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)
        with self.assertRaises(NoData) as e:      # a real-time price is not a real battery
            mod.read_question("How many tons of CO2 did a 5-hour battery in ERCOT at real-time prices" + tail)
        self.assertIn("5-hour battery is not modeled", str(e.exception))

    def test_a_period_other_than_the_last_twelve_months_is_named(self):
        lead = "How many tons of CO2 did a modeled 4-hour battery in ERCOT avoid at the average rate "
        for tail, word in (("in 2024?", "2024"), ("in July 2026?", "july"), ("over the last 36 months?", "36 months"), ("over the last six months?", "six months"),
                           ("last year?", "last year"), ("last summer?", "summer"), ("in each month of the last twelve months?", "each month"),
                           ("since 2021?", "since 2021"), ("over the last five years?", "five years"), ("last month?", "one month alone"),
                           ("over the last few months?", "the last few months"), ("this year?", "this year"), ("so far?", "so far")):
            self.assertEqual(mod.period_not_read(lead + tail), word, tail)
        for tail in ("over the last twelve months?", "over the past 12 months?", "over the trailing twelve whole months?", "?"):
            self.assertIsNone(mod.period_not_read(lead + tail), tail)
        for q in WORDINGS + THIRTY:
            self.assertIsNone(mod.period_not_read(q), q)


class OnAMadeUpWorld(General):
    """The whole model on a made-up year. The tables are written once; the model runs a few seconds for each grid and rate asked."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.world = os.path.join(cls.tmp.name, "world")              # every table but EPA's
        cls.with_epa = os.path.join(cls.tmp.name, "with_epa")        # the same, and the made-up marginal table
        os.makedirs(cls.world)
        write_world(cls.world)
        shutil.copytree(cls.world, cls.with_epa)
        write_marginal(cls.with_epa)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_two_grids_dollars_and_tons_by_hand_and_the_python_file(self):
        with tempfile.TemporaryDirectory() as out:
            log = []
            card = engine.answer(WORDINGS[0], in_dir=self.world, out_dir=out, checks=True, log=log.append)
        self.assertEqual(card["id"], "battery_dollars_tons", card.get("refusal"))
        n = card["numbers"]
        # CAISO's own last twelve months are February 2030 to January 2031; set against ERCOT both are read over 2030
        self.assertEqual((n["grids"], n["months"], n["first_month"], n["last_month"], n["duration_hours"]), (2, 12, "2030-01", "2030-12", 4))
        self.assertAlmostEqual(n["ercot_usd_per_mw"], expected_usd("ercot", MONTHS["ercot"]), places=3)
        self.assertAlmostEqual(n["caiso_usd_per_mw"], expected_usd("caiso", MONTHS["ercot"]), places=3)
        self.assertEqual((n["ercot_days_held"], n["ercot_days_in_months"], n["caiso_days_held"]), (364, 365, 365))
        # ERCOT: 364 solved days, three of them with no rate in a discharging hour and left out whole; CAISO: every day
        self.assertEqual((n["ercot_days_solved"], n["ercot_days_carbon"], n["ercot_days_out"]), (364, 361, 3))
        self.assertEqual((n["caiso_days_solved"], n["caiso_days_carbon"], n["caiso_days_out"]), (365, 365, 0))
        self.assertAlmostEqual(n["ercot_t_avoided_per_mw"], 361 * daily_kg(AVERAGE["ercot"]) / 1000, places=3)
        self.assertAlmostEqual(n["caiso_t_avoided_per_mw"], 365 * daily_kg(AVERAGE["caiso"]) / 1000, places=3)
        self.assertGreater(n["ercot_t_avoided_per_mw"], 0)      # the made-up Texas is dirtier when the battery discharges: avoided
        self.assertLess(n["caiso_t_avoided_per_mw"], 0)         # the made-up California is cleaner then: added, and the sign is kept
        self.assertAlmostEqual(n["ercot_mwh_charged_per_mw"], 361 * (4 + C5), places=2)
        self.assertAlmostEqual(n["ercot_mwh_discharged_per_mw"], 361 * (3 + D4), places=2)
        self.assertAlmostEqual(n["ercot_t_left_per_mw"], 0.0, places=3)      # each made-up day ends empty
        self.assertAlmostEqual(n["t_apart_per_mw"], n["ercot_t_avoided_per_mw"] - n["caiso_t_avoided_per_mw"], places=3)
        self.assertEqual((n["highest_t_grid"], n["lowest_t_grid"]), ("ERCOT", "CAISO"))
        # the words: modeled, the sign as it falls, the rate attached; never a bare saving
        sub = card["subtitle"]
        self.assertIn("A modeled 4-hour battery", sub)
        self.assertIn("from January 2030 to December 2030", sub)
        self.assertIn(f"in ERCOT it earned USD {n['ercot_usd_per_mw']:,.0f} and its modeled dispatch avoided {n['ercot_t_avoided_per_mw']:,.1f} t of CO2 "
                      "at the grid's average rate", sub)
        self.assertIn(f"in CAISO it earned USD {n['caiso_usd_per_mw']:,.0f} and its modeled dispatch added {-n['caiso_t_avoided_per_mw']:,.1f} t of CO2 "
                      "at the grid's average rate", sub)
        why = card["why"]
        for word in ("Modeled, not measured", "upper bound", "round trip 86 percent", "one full cycle a day", "The months of the dollars and of the tons are the same twelve",
                     "October 2030 is held for 30 of its 31 days", "the tons run over 361 of the 364 solved days", "2030-03-10, 2030-07-04, 2030-07-05",
                     "An average rate is not what a battery changes on the grid", "EIA-930", "CAISO's own last twelve months on the battery tab are February 2030 to January 2031",
                     "review table that is not public"):
            self.assertIn(word, why)
        for word in (" saves ", "savings", "cleaner", "better", "should", "marginal"):
            self.assertNotIn(word, (sub + " " + why).lower(), word)
        self.assertIn("February 2030 to January 2031", card["answers"])
        # the rows are the grids asked and nothing else; each names its table and its own read day
        self.assertEqual({r["grid"] for r in card["rows"]}, {"ERCOT", "CAISO"})
        self.assertEqual({r["measure"] for r in card["rows"]}, {"usd", "co2_average"})
        self.assertEqual(card["rows_count"], 48)
        self.assertNotIn("777777", card["csv_text"])
        self.assertNotIn("88888", card["csv_text"])
        read = {x["table"]: x["read"] for x in card["table_lines"]}
        self.assertEqual(read["battery_stack_monthly"], "2031-02-01")
        self.assertEqual(read["carbon_intensity_hourly"], "2031-02-05")      # the newest read of the rates behind a month, not the header's day
        self.assertNotIn(rm.TABLE, read)
        # the Python file reprints every number
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertEqual({x["key"] for x in card["reproduced"]["python"]}, set(n))
        self.assertIn("destring", card["do_file"])
        self.assertNotIn("///", card["do_file"])
        # numbers() from the rows alone gives the card's numbers
        self.assertEqual(mod.numbers(card["rows"]), n)

    def test_one_grid_at_both_rates_the_marginal_path_whole(self):
        with tempfile.TemporaryDirectory() as out:
            card = engine.answer(THIRTY[2], in_dir=self.with_epa, out_dir=out, checks=True, log=lambda *_: None)
        self.assertEqual(card["id"], "battery_dollars_tons", card.get("refusal"))
        n = card["numbers"]
        # asked alone, CAISO is read over its own last twelve months, February 2030 to January 2031
        self.assertEqual((n["grids"], n["first_month"], n["last_month"]), (1, "2030-02", "2031-01"))
        months = MONTHS["caiso"][1:]
        self.assertAlmostEqual(n["caiso_usd_per_mw"], expected_usd("caiso", months), places=3)
        self.assertAlmostEqual(n["caiso_t_avoided_per_mw"], 365 * daily_kg(AVERAGE["caiso"]) / 1000, places=3)
        by_hand = sum(days_of(m, "caiso") * daily_kg(lambda h, k=int(m[5:7]): MARGINAL["caiso"](k, h)) for m in months) / 1000
        self.assertAlmostEqual(n["caiso_t_avoided_marginal_per_mw"], by_hand, places=3)
        self.assertLess(n["caiso_t_avoided_per_mw"], 0)
        self.assertGreater(n["caiso_t_avoided_marginal_per_mw"], 0)      # the sign changes between the made-up rates, and each is said as it falls
        self.assertAlmostEqual(n["caiso_t_marginal_less_average_per_mw"], n["caiso_t_avoided_marginal_per_mw"] - n["caiso_t_avoided_per_mw"], places=3)
        sub = card["subtitle"]
        self.assertNotIn("USD", sub)      # the question asked for no dollars: the sentence gives none
        self.assertIn(f"in CAISO its modeled dispatch added {-n['caiso_t_avoided_per_mw']:,.1f} t of CO2 at the grid's average rate and avoided "
                      f"{n['caiso_t_avoided_marginal_per_mw']:,.1f} t of CO2 at EPA AVERT's marginal rate", sub)
        self.assertIn(rm.CAVEAT, card["why"])
        self.assertIn("An average rate is not what a battery changes on the grid", card["why"])
        self.assertEqual({r["measure"] for r in card["rows"]}, {"usd", "co2_average", "co2_marginal"})
        read = {x["table"]: x["read"] for x in card["table_lines"]}
        self.assertEqual(read[rm.TABLE], "2031-02-04")
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertEqual({x["key"] for x in card["reproduced"]["python"]}, set(n))

    def test_the_marginal_rate_alone_and_both_rates_with_days_left_out(self):
        # the form of the thirty's fb02 (the marginal rate alone, one grid), at the 4 hours the made-up table holds
        q = "At the marginal rate, how many tons of CO2 did a 4-hour battery in CAISO avoid per MW over the last twelve months?"
        with tempfile.TemporaryDirectory() as out:
            card = engine.answer(q, in_dir=self.with_epa, out_dir=out, checks=True, log=lambda *_: None)
        self.assertEqual(card["id"], "battery_dollars_tons", card.get("refusal"))
        n = card["numbers"]
        months = MONTHS["caiso"][1:]
        by_hand = sum(days_of(m, "caiso") * daily_kg(lambda h, k=int(m[5:7]): MARGINAL["caiso"](k, h)) for m in months) / 1000
        self.assertAlmostEqual(n["caiso_t_avoided_marginal_per_mw"], by_hand, places=3)
        self.assertNotIn("caiso_t_avoided_per_mw", n)      # the average rate was not asked for: no figure of it
        self.assertNotIn("caiso_t_marginal_less_average_per_mw", n)
        self.assertEqual((n["caiso_days_carbon"], n["caiso_days_solved"]), (365, 365))
        sub = card["subtitle"]
        self.assertIn(f"in CAISO its modeled dispatch avoided {n['caiso_t_avoided_marginal_per_mw']:,.1f} t of CO2 at EPA AVERT's marginal rate", sub)
        self.assertNotIn("average rate", sub)
        self.assertNotIn("USD", sub)
        self.assertIn(rm.CAVEAT, card["why"])
        self.assertEqual({r["measure"] for r in card["rows"]}, {"usd", "co2_marginal"})
        read = {x["table"] for x in card["table_lines"]}
        self.assertIn(rm.TABLE, read)
        self.assertIn("carbon_intensity_hourly", read)      # the days are the average table's days at either rate, so it is named as read
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        # the form of fb03 (one grid, both rates), on the grid with three days left out and a month one day short
        with tempfile.TemporaryDirectory() as out:
            card = engine.answer(THIRTY[1], in_dir=self.with_epa, out_dir=out, checks=True, log=lambda *_: None)
        self.assertEqual(card["id"], "battery_dollars_tons", card.get("refusal"))
        n = card["numbers"]
        kept = {m: days_of(m, "ercot") - sum(1 for d in RATE_GAPS if d[:7] == m) for m in MONTHS["ercot"]}
        self.assertEqual((n["ercot_days_carbon"], n["ercot_days_solved"], sum(kept.values())), (361, 364, 361))
        by_hand = sum(kept[m] * daily_kg(lambda h, k=int(m[5:7]): MARGINAL["ercot"](k, h)) for m in MONTHS["ercot"]) / 1000
        self.assertAlmostEqual(n["ercot_t_avoided_marginal_per_mw"], by_hand, places=3)      # the same days as the average figure, no other
        self.assertAlmostEqual(n["ercot_t_avoided_per_mw"], 361 * daily_kg(AVERAGE["ercot"]) / 1000, places=3)
        self.assertAlmostEqual(n["ercot_t_marginal_less_average_per_mw"], n["ercot_t_avoided_marginal_per_mw"] - n["ercot_t_avoided_per_mw"], places=3)
        self.assertIn(f"in ERCOT its modeled dispatch avoided {n['ercot_t_avoided_per_mw']:,.1f} t of CO2 at the grid's average rate and avoided "
                      f"{n['ercot_t_avoided_marginal_per_mw']:,.1f} t of CO2 at EPA AVERT's marginal rate", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_the_marginal_rate_without_its_table_is_refused_by_name(self):
        for q in THIRTY:
            q = q.replace("2-hour", "4-hour")      # the made-up monthly table holds 4 hours
            with self.assertRaises(NoData) as e:
                mod.compute(self.world, question=q)
            self.assertIn(rm.TABLE, str(e.exception), q)
            self.assertIn("not on this machine", str(e.exception), q)
            self.assertIn("average rate can be asked for without it", str(e.exception), q)
        card = engine.answer(THIRTY[1], in_dir=self.world, out_dir=None, checks=False, log=lambda *_: None)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn(rm.TABLE, card["refusal"])

    def test_a_period_refusal_names_the_months_that_are_held(self):
        with self.assertRaises(NoData) as e:
            mod.compute(self.world, question="How many tons of CO2 did a modeled 4-hour battery in ERCOT avoid at the average rate in 2024?")
        self.assertIn("(2024)", str(e.exception))
        self.assertIn("January 2030 to December 2030 for ERCOT", str(e.exception))
        with self.assertRaises(NoData) as e:
            mod.compute(self.world, question="How many tons of CO2 did a modeled 4-hour battery in California avoid at the average rate over the last 36 months?")
        self.assertIn("February 2030 to January 2031 for CAISO", str(e.exception))

    def test_a_duration_or_a_strategy_the_tables_do_not_hold_is_refused(self):
        with self.assertRaises(NoData) as e:      # the made-up monthly table holds 4 hours only
            mod.compute(self.world, question="How many tons of CO2 did a modeled 2-hour battery in ERCOT avoid at the average rate over the last twelve months?")
        self.assertIn("no rows of the battery revenue model", str(e.exception))
        with self.assertRaises(NoData) as e:      # and no day-ahead rows
            mod.compute(self.world, question="How many tons of CO2 did a modeled 4-hour battery in ERCOT avoid on the day-ahead schedule at the average rate?")
        self.assertIn("no rows of the battery revenue model", str(e.exception))

    def test_a_dispatch_that_is_not_the_tables_gives_no_tons_and_the_model_is_left_as_it_was(self):
        bc = mod._derived()
        before = (list(bc.bs.DURATIONS), list(bc.st.RTE_STEPS), list(bc.st.CYCLE_STEPS), bc.ip.OUT_DIR)
        with tempfile.TemporaryDirectory() as d:
            for name in os.listdir(self.world):
                if name != "battery_stack_monthly.csv":
                    shutil.copy(os.path.join(self.world, name), os.path.join(d, name))
            write_monthly(d, wrong=("ercot", "2030-05"))      # one month's revenue is USD 25 off what the model gives
            with self.assertRaises(NoData) as e:
                mod.compute(d, question="How many tons of CO2 did a modeled 4-hour battery in ERCOT avoid at the average rate over the last twelve months?")
        self.assertIn("does not reproduce battery_stack_monthly month by month", str(e.exception))
        self.assertIn("2030-05", str(e.exception))
        # the lists the builder reads were narrowed to one cell for the call and are put back, on a failure too
        self.assertEqual((list(bc.bs.DURATIONS), list(bc.st.RTE_STEPS), list(bc.st.CYCLE_STEPS), bc.ip.OUT_DIR), before)
        self.assertEqual((bc.bs.DURATIONS, bc.st.CYCLE_STEPS), ([2, 4, 8], [0.5, 1.0, 1.5, 2.0]))


class TheFiles(General):
    def test_no_em_dash_and_no_bare_saving(self):
        for p in (mod.SOURCE_PATH, os.path.abspath(__file__)):
            with open(p, encoding="utf-8") as f:
                text = f.read()
            self.assertNotIn(chr(0x2014), text, p)
        self.assertNotIn(chr(0x2014), mod.PY + mod.stata(9))

    def test_the_module_declares_what_the_engine_reads(self):
        for name in ("NAME", "TITLE", "ASKS", "EXAMPLE", "MATCH", "AVOID", "PLACES", "COVERS", "TABLES", "READS", "CSV_NAME", "SOURCE_PATH", "TAKES_QUESTION"):
            self.assertTrue(hasattr(mod, name), name)
        self.assertIn("q_battery_dollars_tons", engine.MODULES)
        self.assertEqual(mod.TABLES[0], "battery_stack_monthly")
        for t in mod.TABLES:      # every table it reads may be read: public, or the public grids' rows of a mixed table
            ok, _why = engine.common.may_read(t, mod.READS.get(t, []))
            self.assertTrue(ok, t)


if __name__ == "__main__":
    unittest.main()
