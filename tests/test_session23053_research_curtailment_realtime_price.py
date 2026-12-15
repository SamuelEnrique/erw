"""Chain 910 (session 23053): the real-time price in the hours CAISO curtailed wind or solar.

The Research answer curtailment_hours_price_co2 (warehouse/analysis/research/q_curtailment_hours_price_co2.py) refused every
question that asked for a real-time price. It now sets the curtailment hours beside CAISO's real-time price when the question
says real-time: the history table's rows of market caiso_rtm, variable lmp_rtm_15m_mean (the warehouse's 15-minute means of
CAISO's 5-minute dispatch prices), an hour being the plain mean of its four 15-minute values and counted only when it holds
all four at each hub read. Pinned here without the warehouse's tables: the pick, what is read from the question, the refusals
by name (a five-minute price, a 15-minute market price, a spot price, both markets at once, a count of hours with a real-time
price below zero), and, on tables MADE UP here and written into a temporary folder (every curtailment, price and rate below is
invented: a pattern, not data), the real-time means against arithmetic done in this file, an hour with three of its four
15-minute values left out, one hub read alone, a load's dollars, the last twelve whole months ending where the 15-minute rows
end, and a day-ahead question's card being the same whether or not the table holds a real-time row. No table of the warehouse,
no network and no model is used: RESEARCH_GENERAL is set to off for each test and put back after it.
"""
import datetime as dt
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_curtailment_hours_price_co2 as mod  # noqa: E402

NAME = "curtailment_hours_price_co2"
ASKED = "What was the average real-time price at NP15 during the hours CAISO curtailed solar in 2025?"      # the decision question that showed the gap
NP15 = ASKED.replace("2025", "2021")
SP15 = "In the hours CAISO curtailed wind or solar in 2021, what was the average real-time price at SP15?"
NO_HUB = "In the hours CAISO curtailed wind or solar in 2021, what was the real-time price, against the other hours?"
LOAD = "What would a 50 MW load have paid at real-time prices at NP15 in the hours CAISO curtailed solar in 2021?"
LAST12 = "What was the average real-time price at NP15 during the hours CAISO curtailed solar over the last twelve months?"
DAY_AHEAD = NP15.replace("real-time", "day-ahead")
READ = "2022-02-02T02:02:02Z"
SERIES = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
SP, NP = "TH_SP15_GEN-APND", "TH_NP15_GEN-APND"
# the made-up real-time pattern: the four 15-minute values of an hour, by the kind of hour (see kind() below)
RT = {SP: {"h12": (0, 4, 8, 12), "h13": (2, 2, 2, 6), "wind": (30, 30, 30, 50), "rest": (40, 44, 48, 52)},      # hourly means 6, 3, 35, 46
      NP: {"h12": (-4, 0, 4, 8), "h13": (10, 10, 10, 30), "wind": (20, 20, 20, 40), "rest": (60, 64, 68, 72)}}      # hourly means 2, 15, 25, 66
# NP15 lacks the last of the four values in three hours of 2021: a solar curtailment hour, a wind curtailment hour and one with neither
NP15_THREE = (dt.datetime(2021, 1, 5, 12), dt.datetime(2021, 1, 3, 2), dt.datetime(2021, 1, 5, 3))
SP15_NONE = dt.datetime(2021, 2, 1, 5)      # SP15 holds no value at all in this hour (no curtailment in it)


def utc(pst):
    return (pst + dt.timedelta(hours=8)).strftime("%Y-%m-%dT%H:%M:%SZ")


def write(folder, table, head, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910, session 23053): {head}\n# Retrieved: 20220202T020202Z (UTC) by a test\n")
        f.write(",".join(SERIES) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def series(entity, variable, ts, value, unit, freq, market="", node=""):
    r = dict.fromkeys(SERIES, "")
    r.update({"entity": entity, "variable": variable, "ts_utc": ts, "value": value, "unit": unit, "freq": freq, "market": market, "node": node,
              "source": "made-up", "retrieved_at": READ})
    return [r[c] for c in SERIES]


def kind(h):
    if h.hour == 12:
        return "h12"
    if h.hour == 13:
        return "h13"
    if h.hour == 2 and h.day <= 10:
        return "wind"
    return "rest"


def tables(folder, first=dt.datetime(2021, 1, 1), realtime=True, np15_stops_early=False):
    """Every figure is made up. Pacific standard time, from `first` to the end of 2021:
    curtailment  each day 20 MWh of solar in the hour from 12:00 and 10 MWh in the hour from 13:00 (one five-minute row of 240 MW and one of
                 120 MW); on the first ten days of each month 1 MWh of wind in the hour from 02:00 (one row of 12 MW)
    day-ahead    SP15 10 and NP15 20 in the hours from 12:00 and 13:00, 50 and 70 in every other hour; every hour held
    real-time    (when `realtime`) four 15-minute values an hour at each hub, RT above; NP15 lacks the last value of three hours (NP15_THREE)
                 and SP15 every value of one (SP15_NONE); with `np15_stops_early`, NP15 lacks the last 15 minutes of 2021 too. Rows that are
                 never read stand beside them: another node, another variable, a stamp off the quarter hour, a quarter hour listed twice
    rate         100 kg per MWh in the hours from 12:00 and 13:00, 300 in every other hour; every hour held"""
    end = dt.datetime(2022, 1, 1)
    hours = [first + dt.timedelta(hours=i) for i in range(int((end - first).total_seconds() // 3600))]
    rows = []
    for d in sorted({h.date() for h in hours}):
        for fuel in ("solar", "wind"):
            rows.append(series("caiso:ISO", f"curtailed_{fuel}_day_mwh", d.isoformat() + "T00:00:00Z", "0", "MWh", "P1D"))
    for h in hours:
        if h.hour == 12:
            rows.append(series("caiso:ISO", "curtailed_solar_local_mw", utc(h), "240", "MW", "PT5M"))
        if h.hour == 13:
            rows.append(series("caiso:ISO", "curtailed_solar_system_mw", utc(h), "120", "MW", "PT5M"))
        if h.hour == 2 and h.day <= 10:
            rows.append(series("caiso:ISO", "curtailed_wind_system_mw", utc(h), "12", "MW", "PT5M"))
    write(folder, "caiso_curtailment_intervals", "CAISO curtailment, Entity caiso:ISO, freq PT5M (MW) and P1D (MWh)", rows)
    midday = (12, 13)
    rows = [series(f"caiso:{SP}", "lmp_dam", utc(h), 10 if h.hour in midday else 50, "USD/MWh", "PT1H", "caiso_dam", SP) for h in hours]
    rows += [series(f"caiso:{NP}", "lmp_dam", utc(h), 20 if h.hour in midday else 70, "USD/MWh", "PT1H", "caiso_dam", NP) for h in hours]
    if realtime:
        for node in (SP, NP):
            for h in hours:
                if node == SP and h == SP15_NONE:
                    continue
                for i, v in enumerate(RT[node][kind(h)]):
                    if node == NP and i == 3 and (h in NP15_THREE or (np15_stops_early and h == hours[-1])):
                        continue
                    rows.append(series(f"caiso:{node}", "lmp_rtm_15m_mean", utc(h + dt.timedelta(minutes=15 * i)), v, "USD/MWh", "PT15M", "caiso_rtm", node))
        # never read: another node, another variable at the same hub and market, a stamp off the quarter hour, and a quarter hour listed twice
        # (the first row of a quarter hour is the one read)
        for h in hours[:24]:
            for i in range(4):
                rows.append(series("caiso:TH_ZP26_GEN-APND", "lmp_rtm_15m_mean", utc(h + dt.timedelta(minutes=15 * i)), 999, "USD/MWh", "PT15M",
                                   "caiso_rtm", "TH_ZP26_GEN-APND"))
            rows.append(series(f"caiso:{NP}", "lmp_rtm", utc(h), 888, "USD/MWh", "PT1H", "caiso_rtm", NP))
            rows.append(series(f"caiso:{NP}", "lmp_rtm_15m_mean", utc(h + dt.timedelta(minutes=5)), 777, "USD/MWh", "PT15M", "caiso_rtm", NP))
        rows.append(series(f"caiso:{NP}", "lmp_rtm_15m_mean", utc(hours[0]), 555, "USD/MWh", "PT15M", "caiso_rtm", NP))
    rows += [series("nyiso:A HELD HUB", "lmp_rtm_15m_mean", utc(h), 444, "USD/MWh", "PT15M", "nyiso_rtm", "A HELD HUB") for h in hours[:24]]      # never read
    write(folder, "iso_hub_prices_history", "hub prices, USD/MWh", rows)
    write(folder, "iso_dam_hub_prices", "daily hub prices, USD/MWh",
          [series(f"caiso:{SP}", "lmp_dam", utc(h), 555, "USD/MWh", "PT1H", "caiso_dam", SP) for h in hours[:24]])      # the history holds these
    rows = [series("eia930:CISO", "intensity_demand", utc(h), 100 if h.hour in midday else 300, "kgCO2/MWh", "PT1H") for h in hours]
    write(folder, "carbon_intensity_hourly", "carbon intensity, kgCO2/MWh", rows)


# The arithmetic of the made-up year 2021, done here. 8,760 hours: 365 from 12:00, 365 from 13:00, 120 wind hours (02:00 on ten days of each
# month) and 7,910 others. Every hour holds a rate, so the hours compared are the hours with a real-time price.
REST = 8760 - 365 - 365 - 120
# NP15 alone, solar: NP15 lacks one value in one hour of each kind but the 13:00 kind, so 364 + 365 solar hours and 119 wind hours are counted
NP_HELD = 8760 - 3
NP_SOLAR = 364 + 365
NP_SOLAR_SUM = 364 * 2 + 365 * 15      # the hours' means: 2 from 12:00, 15 from 13:00
NP_OTHER = NP_HELD - NP_SOLAR
NP_OTHER_SUM = 119 * 25 + (REST - 1) * 66      # the wind hours are other hours of a solar question
# SP15 alone, wind or solar: SP15 lacks one whole hour, with no curtailment in it
SP_HELD = 8760 - 1
SP_CURT, SP_CURT_SUM = 365 + 365 + 120, 365 * 6 + 365 * 3 + 120 * 35
SP_OTHER, SP_OTHER_SUM = REST - 1, (REST - 1) * 46
# no hub named, wind or solar: the plain mean of the two hubs, an hour kept when both hold all four values
BOTH_HELD = 8760 - 4
BOTH_CURT, BOTH_CURT_SUM = 364 + 365 + 119, 364 * 4 + 365 * 9 + 119 * 30      # (6 + 2) / 2, (3 + 15) / 2, (35 + 25) / 2
BOTH_OTHER, BOTH_OTHER_SUM = REST - 2, (REST - 2) * 56      # (46 + 66) / 2


class General(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)


class ThePick(General):
    def test_the_real_time_wordings_go_to_it(self):
        for q in (ASKED, NP15, SP15, NO_HUB, LOAD, LAST12, ASKED.replace("solar", "wind"), ASKED.replace("2025", "2024"),
                  "What was the average RTM price at SP15 in the hours when CAISO curtailed solar in 2025?"):
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, NAME, q)


class TheQuestion(General):
    def test_the_market_is_read(self):
        r = mod.read_question(ASKED)
        self.assertEqual((r["market"], r["hub"], r["fuels"], r["period"], r["asked"], r["mw"], r["below_zero"]),
                         ("rt", (NP, "NP15"), ["solar"], ("year", 2025), ["price"], None, False))
        for q in (SP15, NO_HUB, LOAD, LAST12, "What was the realtime price in the hours CAISO curtailed wind in 2025?",
                  "What was the RTM price at SP15 in the hours when CAISO curtailed solar in 2025?"):
            self.assertEqual(mod.read_question(q)["market"], "rt", q)
        self.assertEqual(mod.read_question(LOAD)["mw"], 50.0)
        self.assertEqual(mod.read_question(NO_HUB)["hub"], None)
        for q in (DAY_AHEAD, "In the hours CAISO curtailed solar or wind in 2025, what was the price and the grid's CO2 rate?",
                  "At which hours of the day did CAISO curtail the most solar in 2025?"):
            self.assertEqual(mod.read_question(q)["market"], "da", q)      # no real-time word: the day-ahead price, as before

    def test_what_is_not_built_is_refused_by_name(self):
        for q, words in ((ASKED.replace("real-time", "5-minute"), ("five-minute prices (5 minute)", "gives no five-minute figure", "15-minute means")),
                         (ASKED.replace("real-time", "five-minute"), ("five-minute prices (five minute)", "lmp_rtm_15m_mean")),
                         (ASKED.replace("real-time", "real-time 5 minute"), ("gives no five-minute figure",)),
                         (ASKED.replace("real-time", "RTD"), ("five-minute prices (rtd)",)),
                         (ASKED.replace("real-time", "15-minute market"), ("CAISO's fifteen-minute market price is not held", "15-minute means")),
                         (ASKED.replace("real-time", "FMM"), ("CAISO's fifteen-minute market price is not held",)),
                         (ASKED.replace("real-time", "spot"), ("names neither of CAISO's markets",)),
                         (ASKED.replace("real-time price", "day-ahead and real-time prices"),
                          ("both the day-ahead and the real-time price", "one market's price at a time")),
                         ("How much higher was the real-time price than the day-ahead price in the hours CAISO curtailed solar in 2025?",
                          ("both the day-ahead and the real-time price",)),
                         ("How many hours of 2025 had a negative real-time price at NP15, and in how many of them was CAISO curtailing solar?",
                          ("a real-time price below zero", "only at the day-ahead price")),
                         ("Was the real-time price at or below zero in the hours CAISO curtailed solar in 2025?", ("a real-time price below zero",)),
                         ("What was the highest real-time price in the hours CAISO curtailed solar in 2025?", ("a highest figure",)),
                         ("What was the median real-time price in the hours CAISO curtailed solar in 2025?", ("a median figure",)),
                         # refusals that stood before this session stand for a real-time question too
                         (ASKED.replace("NP15", "SP15 against NP15"), ("one figure for its whole system",)),
                         (ASKED.replace("in 2025", "in June 2025"), ("names a month",)),
                         (ASKED.replace("CAISO", "ERCOT"), ("no curtailment table is held for it",))):
            with self.assertRaises(mod.NoData) as e:
                mod.read_question(q)
            for word in words:
                self.assertIn(word, str(e.exception), q)
            self.assertNotIn(chr(0x2014), str(e.exception))


class OnMadeUpTables(General):
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.mkdtemp(prefix="erw_test_23053_")
        tables(cls.folder)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.folder, ignore_errors=True)

    def answer(self, q, name, folder=None):
        d = folder or self.folder
        return engine.answer(q, in_dir=d, out_dir=os.path.join(d, name), checks=True, log=lambda *_: None)

    def reprinted(self, card):
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        printed = {x["key"] for x in card["reproduced"]["python"]}
        self.assertFalse({k for k, v in card["numbers"].items() if isinstance(v, (int, float))} - printed)

    def test_one_hub_named_the_means_and_an_hour_with_three_values(self):
        card = self.answer(NP15, "np15")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["hours_period"], n["hours_with_price"], n["hours_with_rate"], n["hours_compared"]), (8760, NP_HELD, 8760, NP_HELD))
        # the solar hour of 5 January holds three of its four values: it is not counted, on either side, and its 20 MWh are said apart
        self.assertEqual((n["curtailment_hours"], n["other_hours"], n["curtailment_hours_not_compared"]), (NP_SOLAR, NP_OTHER, 1))
        self.assertAlmostEqual(n["curtailed_mwh_not_compared"], 20.0, places=6)
        self.assertEqual((n["hours_price_incomplete"], n["hours_price_not_counted"]), (3, 3))
        self.assertAlmostEqual(n["price_curtailment_usd_mwh"], NP_SOLAR_SUM / NP_SOLAR, places=4)      # 6,203 / 729
        self.assertAlmostEqual(n["price_other_usd_mwh"], NP_OTHER_SUM / NP_OTHER, places=4)      # 524,969 / 8,028
        self.assertAlmostEqual(n["price_all_usd_mwh"], (NP_SOLAR_SUM + NP_OTHER_SUM) / NP_HELD, places=4)
        # had the three values of that hour been averaged (0) and counted, the mean would be 6,203 / 730
        self.assertNotAlmostEqual(n["price_curtailment_usd_mwh"], NP_SOLAR_SUM / (NP_SOLAR + 1), places=3)
        self.assertAlmostEqual(n["rate_curtailment_kg_mwh"], 100.0, places=4)
        self.assertAlmostEqual(n["rate_other_kg_mwh"], 300.0, places=4)
        self.reprinted(card)
        sub, why = card["subtitle"], card["why"]
        self.assertEqual(sub, f"In the {NP_SOLAR} hours of 2021 in which CAISO curtailed solar (Pacific standard time), the real-time price at NP15 "
                              "averaged USD 8.51 per MWh, against USD 65.39 in the other hours")
        self.assertEqual(card["title"], mod.TITLE_RT)
        for word in ("CAISO's real-time price for the hour, the NP15 hub (TH_NP15_GEN-APND) (iso_hub_prices_history, market caiso_rtm, variable "
                     "lmp_rtm_15m_mean; CAISO's rows only)",
                     "CAISO's 5-minute real-time dispatch price as the warehouse holds it, in 15-minute means",
                     "they are not CAISO's fifteen-minute market price",
                     "An hour's price is the plain mean of its four 15-minute values; an hour that does not hold all four at the hub is not counted",
                     "a real-time price with all four 15-minute values at the hub is held in 8,757 of the period's 8,760 hours (hours not counted: 3, "
                     "of which 3 hold some of the 15-minute values they need and not all; none is filled) and a rate in 8,760. ",
                     "8,757 of the period's 8,760 hours (100.0%)",
                     "Real-time price: USD 8.51 per MWh in the curtailment hours and USD 65.39 in the others",
                     "The price is real-time energy only, at the NP15 hub",
                     "no day-ahead price, no fifteen-minute market price, and no transmission, capacity, delivery or ancillary charge",
                     "is not shown to use the energy that was curtailed"):
            self.assertIn(word, why)
        # the main session took out the sentence on what CAISO's settlement charged a load: no table holds it
        for word in ("day-ahead hourly price", "Day-ahead price:", "no real-time price", "settlement", chr(0x2014)):
            self.assertNotIn(word, sub + why, word)
        self.assertIn("mean real-time price (the NP15 hub (TH_NP15_GEN-APND); each hour the plain mean of its four 15-minute values", card["answers"])
        self.assertEqual([s["name"] for s in card["chart"]["series"]], ["Real-time price, curtailment hours", "Real-time price, other hours"])
        self.assertEqual(card["callouts"][0], mod.callout("Real-time price, NP15", "curtailment hours", "USD 8.51", "other hours", "USD 65.39", "per MWh"))
        row = card["rows"][12]
        self.assertEqual((row["price_market"], row["hours_price_incomplete"], row["price_at"], row["price_table"]),
                         (mod.RT_COLUMN, 3, "NP15", "iso_hub_prices_history"))
        self.assertEqual((row["curtailment_hours"], row["price_mean_curtailment"]), (364, 2.0))      # the hour from 12:00: -4, 0, 4, 8
        self.assertEqual(card["rows"][13]["price_mean_curtailment"], 15.0)      # the hour from 13:00: 10, 10, 10, 30
        self.assertEqual(sorted(x["table"] for x in card["table_lines"]),
                         ["caiso_curtailment_intervals", "carbon_intensity_hourly", "iso_hub_prices_history"])      # the daily price table is not read

    def test_the_other_hub_alone_and_no_hub_named(self):
        rows, meta = mod.compute(self.folder, SP15)
        n = mod.numbers(rows)
        self.assertEqual((n["hours_with_price"], n["curtailment_hours"], n["other_hours"]), (SP_HELD, SP_CURT, SP_OTHER))
        self.assertEqual((n["hours_price_incomplete"], n["hours_price_not_counted"], n["curtailment_hours_not_compared"]), (0, 1, 0))
        self.assertAlmostEqual(n["price_curtailment_usd_mwh"], SP_CURT_SUM / SP_CURT, places=4)      # 7,485 / 850: NP15's values are not in it
        self.assertAlmostEqual(n["price_other_usd_mwh"], 46.0, places=4)
        c = mod.card(rows, meta, n)
        self.assertIn("the real-time price at SP15 averaged USD 8.81 per MWh, against USD 46.00 in the other hours", c["subtitle"])
        self.assertIn("is held in 8,759 of the period's 8,760 hours (hours not counted: 1, of which 0 hold some", c["why"])
        rows, meta = mod.compute(self.folder, NO_HUB)
        n = mod.numbers(rows)
        self.assertEqual((n["hours_with_price"], n["curtailment_hours"], n["other_hours"]), (BOTH_HELD, BOTH_CURT, BOTH_OTHER))
        self.assertEqual((n["hours_price_incomplete"], n["hours_price_not_counted"], n["curtailment_hours_not_compared"]), (4, 4, 2))
        self.assertAlmostEqual(n["curtailed_mwh_not_compared"], 21.0, places=6)
        self.assertAlmostEqual(n["price_curtailment_usd_mwh"], BOTH_CURT_SUM / BOTH_CURT, places=4)      # 8,311 / 848
        self.assertAlmostEqual(n["price_other_usd_mwh"], 56.0, places=4)
        c = mod.card(rows, meta, n)
        self.assertIn("the real-time price averaged USD 9.80 per MWh, against USD 56.00 in the other hours", c["subtitle"])
        self.assertIn("CAISO's real-time price for the hour, the plain mean of the SP15 and NP15 hubs (iso_hub_prices_history", c["why"])
        self.assertIn("an hour that does not hold all four at each of the two hubs is not counted", c["why"])
        self.assertIn("The price is real-time energy only, at the mean of the two hubs", c["why"])
        self.assertEqual(rows[0]["price_at"], "mean of SP15 and NP15")

    def test_a_load_at_the_real_time_price(self):
        card = self.answer(LOAD, "load")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual(n["mw"], 50.0)
        self.assertAlmostEqual(n["load_curtailment_mwh"], 50 * NP_SOLAR, places=3)
        self.assertAlmostEqual(n["load_curtailment_usd"], 50 * NP_SOLAR_SUM, places=2)      # 310,150
        self.assertAlmostEqual(n["load_all_usd"], 50 * (NP_SOLAR_SUM + NP_OTHER_SUM), places=2)      # 26,558,600
        self.reprinted(card)
        self.assertEqual(card["subtitle"], "A 50 MW load taken only in the hours CAISO curtailed solar in 2021, at real-time prices at NP15: USD 310,150; "
                                           "the same 50 MW in every hour compared: USD 26.56 million")
        self.assertIn("USD 310,150 of energy at that real-time price", card["why"])
        self.assertIn("comes to at that real-time price", card["answers"])
        self.assertEqual(card["callouts"][3]["label"], "A 50 MW load, real-time energy")

    def test_the_period_is_whole_or_it_is_not_answered(self):
        with mock.patch.object(mod, "PRICE_FLOOR", 0.9999):      # 8,757 of 8,760 is 99.97 percent: under a floor set higher for this test
            with self.assertRaises(mod.NoData) as e:
                mod.compute(self.folder, NP15)
        self.assertIn("CAISO's real-time price at the NP15 hub is held with all four 15-minute values for 8,757 of the 8,760 hours of 2021",
                      str(e.exception))
        self.assertIn("3 more hours hold some of the four and are not counted", str(e.exception))
        self.assertIn("no hour is filled", str(e.exception))
        with self.assertRaises(mod.NoData) as e:      # a year the tables do not hold
            mod.compute(self.folder, ASKED)
        self.assertIn("not held for every day of 2025", str(e.exception))

    def test_five_minute_is_refused_by_name_through_the_engine(self):
        card = self.answer(NP15.replace("real-time", "5-minute"), "five")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("the question asks for five-minute prices (5 minute)", card["refusal"])
        self.assertIn("this answer gives no five-minute figure", card["refusal"])
        self.assertEqual(card["numbers"], {})

    def test_a_day_ahead_card_is_the_same_with_or_without_a_real_time_row(self):
        card = self.answer(DAY_AHEAD, "da")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["hours_with_price"], n["hours_compared"], n["curtailment_hours"], n["other_hours"]), (8760, 8760, 730, 8030))
        self.assertAlmostEqual(n["price_curtailment_usd_mwh"], 20.0, places=4)      # NP15's day-ahead rows, not a real-time value
        self.assertAlmostEqual(n["price_other_usd_mwh"], 70.0, places=4)
        self.assertEqual(card["subtitle"], "In the 730 hours of 2021 in which CAISO curtailed solar (Pacific standard time), the day-ahead price at NP15 "
                                           "averaged USD 20.00 per MWh, against USD 70.00 in the other hours")
        self.assertEqual(card["title"], mod.TITLE)
        self.assertIn("Each hour is set beside CAISO's day-ahead hourly price, the NP15 hub (TH_NP15_GEN-APND) (iso_hub_prices_history; CAISO's rows "
                      "only), and the grid's average CO2 rate in the hour", card["why"])
        self.assertIn("(100.0%); a price at the hub is held in 8,760 and a rate in 8,760. ", card["why"])
        self.assertIn("The price is day-ahead energy at the NP15 hub, not a node's and not a delivered price: no real-time price, and no transmission, "
                      "capacity, delivery or ancillary charge. ", card["why"])
        self.assertIn("Day-ahead price: USD 20.00 per MWh in the curtailment hours and USD 70.00 in the others", card["why"])
        for word in ("15-minute", "dispatch", "fifteen-minute"):
            self.assertNotIn(word, card["subtitle"] + card["why"] + card["answers"], word)
        self.assertFalse({"hours_price_incomplete", "hours_price_not_counted"} & set(n))
        self.assertFalse({"price_market", "hours_price_incomplete"} & set(card["rows"][0]))
        self.assertEqual([s["name"] for s in card["chart"]["series"]], ["Day-ahead price, curtailment hours", "Day-ahead price, other hours"])
        self.reprinted(card)
        with tempfile.TemporaryDirectory() as d:      # the same made-up tables with no real-time row of CAISO's in them
            tables(d, realtime=False)
            other = self.answer(DAY_AHEAD, "da", folder=d)
            for key in ("id", "title", "subtitle", "why", "answers", "numbers", "rows", "chart", "callouts", "table_lines", "csv_header"):
                if key == "csv_header":      # its third line holds the second the card was computed in
                    self.assertEqual(card[key][:2] + card[key][3:], other[key][:2] + other[key][3:])
                else:
                    self.assertEqual(card[key], other[key], key)
            with self.assertRaises(mod.NoData) as e:      # and a real-time question there is refused: no value is borrowed from the day-ahead rows
                mod.compute(d, NP15)
            self.assertIn("is held with all four 15-minute values for 0 of the 8,760 hours of 2021", str(e.exception))

    def test_the_last_twelve_whole_months_end_where_the_quarter_hours_end(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d, first=dt.datetime(2020, 12, 1), np15_stops_early=True)      # thirteen months; NP15 lacks the last 15 minutes of December 2021
            card = self.answer(LAST12, "last12", folder=d)
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            n = card["numbers"]
            self.assertIn("the twelve months from December 2020 to November 2021", card["subtitle"])      # December 2021 is not whole at NP15
            self.assertEqual((n["hours_period"], n["hours_with_price"], n["curtailment_hours"]), (8760, NP_HELD, NP_SOLAR))
            self.assertAlmostEqual(n["price_curtailment_usd_mwh"], NP_SOLAR_SUM / NP_SOLAR, places=4)
            self.assertAlmostEqual(n["price_other_usd_mwh"], NP_OTHER_SUM / NP_OTHER, places=4)
            self.assertIn("no year was named", card["answers"])
            self.reprinted(card)
            rows, meta = mod.compute(d, LAST12.replace("NP15", "SP15"))      # SP15 holds every quarter hour of December 2021
            self.assertEqual(meta["label"], "the twelve months from January 2021 to December 2021")

    def test_the_two_files_print_the_real_time_counts_only_when_the_file_holds_them(self):
        self.assertIn('if "hours_price_incomplete" in d.columns:', mod.PY)
        self.assertIn('print("hours_price_not_counted=%d" % (period - d["hours_with_price"].iloc[0]))', mod.PY)
        text = mod.stata(9)
        self.assertNotIn("///", text)
        self.assertIn("capture confirm variable hours_price_incomplete", text)
        self.assertIn('display "hours_price_not_counted=" hours_in_period[1] - hours_with_price[1]', text)
        self.assertIn("varnames(10) rowrange(11)", text)


if __name__ == "__main__":
    unittest.main()
