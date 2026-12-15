"""Chain 910 (session 23029): the Research answer curtailment_hours_price_co2.

The hours in which CAISO curtailed wind or solar, with the day-ahead price and the grid's CO2 rate of those hours beside
the other hours, what a load of a stated MW paid and carried in them, and the hours of the day they fall in
(warehouse/analysis/research/q_curtailment_hours_price_co2.py). Pinned here without the warehouse's tables: the pick (its
own wordings go to it; the three older curtailment answers and the flat-load answer keep theirs), the refusals by name,
and, on tables MADE UP here and written into a temporary folder (every curtailment, price and rate below is invented: a
pattern, not data), the numbers against arithmetic done in this file, the whole-period rule, the marginal rate on a
made-up AVERT table, and the Python file reprinting every figure. No table of the warehouse, no network and no model is
used: RESEARCH_GENERAL is set to off for each test and put back after it.
"""
import datetime as dt
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_caiso_curtailment_hours as hours_answer  # noqa: E402
import q_curtailment_hours_price_co2 as mod  # noqa: E402
import research_marginal  # noqa: E402

NAME = "curtailment_hours_price_co2"
Q1 = "In the hours CAISO curtailed solar or wind in 2025, what was the day-ahead price and the grid's CO2 rate, against the other hours?"
Q2 = ("What would a 50 MW load that ran only in the hours CAISO curtailed in 2025 have paid for day-ahead energy, and how many tons of CO2 would it "
      "have carried, against the same load in every hour?")
Q3 = "At which hours of the day did CAISO curtail the most wind and solar in 2025, and what was the day-ahead price in those hours?"
WORDINGS = [Q1,
            "When CAISO was curtailing wind or solar in 2025, what did day-ahead power cost and how much CO2 did the grid emit per MWh, compared with "
            "the rest of the hours?",
            "For California's grid operator CAISO in 2025: the average day-ahead price and the carbon intensity of the grid in the hours with solar or "
            "wind curtailment, against the hours without."]
READ = "2022-02-02T02:02:02Z"
SERIES = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")


def utc(pst):
    return (pst + dt.timedelta(hours=8)).strftime("%Y-%m-%dT%H:%M:%SZ")


def write(folder, table, head, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910, session 23029): {head}\n# Retrieved: 20220202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def series(entity, variable, ts, value, unit, freq, market="", node=""):
    r = dict.fromkeys(SERIES, "")
    r.update({"entity": entity, "variable": variable, "ts_utc": ts, "value": value, "unit": unit, "freq": freq, "market": market, "node": node,
              "source": "made-up", "retrieved_at": READ})
    return [r[c] for c in SERIES]


def tables(folder, first=dt.datetime(2021, 1, 1), np15_lacks=10, rate_lacks=100, marginal=False):
    """Every figure is made up. Pacific standard time, from `first` to the end of 2021:
    curtailment  each day 20 MWh of solar in the hour from 12:00 and 10 MWh in the hour from 13:00 (one five-minute row of 240 MW and one
                 of 120 MW); on the first ten days of each month 1 MWh of wind in the hour from 02:00 (one row of 12 MW)
    prices       SP15 10 and NP15 20 in the hours from 12:00 and 13:00, 50 and 70 in every other hour (their mean 15, or 60); NP15 lacks the
                 first `np15_lacks` hours of 2021
    rate         100 kg per MWh in the hours from 12:00 and 13:00, 300 in every other hour; the last `rate_lacks` hours of 2021 are missing
    marginal     (when asked) AVERT's California region over 2023: 400 in the local hours 12 and 13, 500 in every other hour"""
    end = dt.datetime(2022, 1, 1)
    hours = [first + dt.timedelta(hours=i) for i in range(int((end - first).total_seconds() // 3600))]
    year = [h for h in hours if h.year == 2021]
    no_np15, no_rate = set(year[:np15_lacks]), set(year[len(year) - rate_lacks:] if rate_lacks else [])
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
    write(folder, "caiso_curtailment_intervals", "CAISO curtailment, Entity caiso:ISO, freq PT5M (MW) and P1D (MWh)", SERIES, rows)
    midday = (12, 13)
    rows = [series("caiso:TH_SP15_GEN-APND", "lmp_dam", utc(h), 10 if h.hour in midday else 50, "USD/MWh", "PT1H", "caiso_dam", "TH_SP15_GEN-APND") for h in hours]
    rows += [series("caiso:TH_NP15_GEN-APND", "lmp_dam", utc(h), 20 if h.hour in midday else 70, "USD/MWh", "PT1H", "caiso_dam", "TH_NP15_GEN-APND")
             for h in hours if h not in no_np15]
    rows += [series("caiso:TH_SP15_GEN-APND", "lmp_rtm_15m_mean", utc(h), 999, "USD/MWh", "PT15M", "caiso_rtm", "TH_SP15_GEN-APND") for h in hours[:48]]
    rows += [series("nyiso:A HELD HUB", "lmp_dam", utc(h), 777, "USD/MWh", "PT1H", "nyiso_dam", "A HELD HUB") for h in hours[:24]]      # never read
    write(folder, "iso_hub_prices_history", "hub prices, USD/MWh", SERIES, rows)
    write(folder, "iso_dam_hub_prices", "daily hub prices, USD/MWh", SERIES,
          [series("caiso:TH_SP15_GEN-APND", "lmp_dam", utc(h), 555, "USD/MWh", "PT1H", "caiso_dam", "TH_SP15_GEN-APND") for h in hours[:24]])      # the history holds these
    rows = [series("eia930:CISO", "intensity_demand", utc(h), 100 if h.hour in midday else 300, "kgCO2/MWh", "PT1H") for h in hours if h not in no_rate]
    rows += [series("eia930:CISO", "intensity_generation", utc(h), 999, "kgCO2/MWh", "PT1H") for h in hours[:48]]
    rows += [series("eia930:ERCO", "intensity_demand", utc(h), 888, "kgCO2/MWh", "PT1H") for h in hours[:48]]
    write(folder, "carbon_intensity_hourly", "carbon intensity, kgCO2/MWh", SERIES, rows)
    if marginal:
        local = [dt.datetime(2023, 1, 1) + dt.timedelta(hours=i) for i in range(8760)]
        write(folder, research_marginal.TABLE, "EPA AVERT marginal CO2 rate, hourly, 2023", ["entity", "variable", "ts_utc", "value", "retrieved_at"],
              [("avert:california", "co2_rate_marginal", utc(h), 400 if h.hour in midday else 500, READ) for h in local]
              + [("avert:texas", "co2_rate_marginal", utc(h), 999, READ) for h in local[:48]])


def in_2021(q):
    return q.replace("2025", "2021")


# the arithmetic of the made-up year 2021, done here: 8,760 hours; NP15 lacks 10 (one of them a wind hour), the rate lacks the last 100
# (Dec 27 20:00 to Dec 31 23:00: the two solar hours of Dec 28, 29, 30 and 31)
JOINT = 8760 - 10 - 100
SOLAR, WIND = 365 * 2 - 8, 12 * 10 - 1
CURT, OTHER = SOLAR + WIND, JOINT - SOLAR - WIND
PRICE_CURT, RATE_CURT = SOLAR * 15 + WIND * 60, SOLAR * 100 + WIND * 300
MWH = (365 - 4) * 30 + WIND


class General(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)


class ThePick(General):
    def test_its_own_wordings_go_to_it(self):
        for q in WORDINGS + [Q2, Q3, "What was the day-ahead price in the hours when CAISO curtailed solar in 2025?",
                             "At which hours of the day did CAISO curtail the most solar in 2025?",
                             "In the hours CAISO curtailed more than 500 MWh of wind or solar in 2025, what was the day-ahead price?",
                             "In the hours CAISO curtailed wind or solar in 2025, what was the average day-ahead price at SP15?"]:
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, NAME, q)

    def test_the_older_answers_keep_their_questions(self):
        for q, name in (("In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours?", "caiso_curtailment_hours"),
                        ("In how many hours of 2025 did CAISO curtail more than 1,000 MWh of solar?", "caiso_curtailment_hours"),
                        ("How much wind and solar did CAISO curtail in 2025, in MWh, against the year before?", "curtailment_year"),
                        ("How many MWh of wind did the Southwest Power Pool curtail in 2024?", "curtailment_year"),
                        ("Where did curtailment of wind and solar rise fastest in the last two years, among the grids held?", "curtailment_rise_grids"),
                        ("What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 did it carry?",
                         "flat_load_dollars_tons")):
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, name, q)
        # a count of hours with a price beside it: not this answer's; the curtailment-hours answer refuses it for its price, as before
        m, why = engine.pick("In how many hours of 2025 was CAISO curtailing solar while prices were negative?")
        self.assertIsNone(m)
        self.assertEqual(why[0], "measure")

    def test_a_held_grid_pjm_a_month_and_a_neighbouring_measure_are_refused_before_any_table(self):
        for place in ("New York", "New England", "MISO"):
            m, why = engine.pick(Q1.replace("CAISO", place))
            self.assertIsNone(m, place)
            self.assertEqual(why[0], "held", place)
        m, why = engine.pick(Q1.replace("CAISO", "PJM"))
        self.assertIsNone(m)
        self.assertEqual(why[0], "none")
        self.assertIn("PJM", why[1][0])
        m, why = engine.pick("In the hours CAISO curtailed solar in June 2025, what was the day-ahead price?")
        self.assertIsNone(m)
        self.assertEqual(why[0], "period")
        m, why = engine.pick("What revenue would a 50 MW load have earned in the hours CAISO curtailed solar in 2025, at day-ahead prices?")
        self.assertIsNone(m)
        self.assertEqual(why[0], "measure")
        for q in ("What would a battery have paid to charge only in the hours CAISO curtailed solar in 2025?",      # a battery is not a load taken flat
                  "In the solar hours of 2025, what was the day-ahead price when CAISO curtailed?"):      # a condition the answer does not apply
            m, why = engine.pick(q)
            self.assertTrue(m is None or m.NAME != NAME, q)


class TheQuestion(General):
    def test_it_is_read(self):
        r = mod.read_question(Q1)
        self.assertEqual((r["fuels"], r["threshold"], r["period"], r["mw"], r["asked"], r["by_hour"], r["marginal"], r["hub"]),
                         (["solar", "wind"], "", ("year", 2025), None, ["price", "co2"], False, False, None))
        r = mod.read_question(Q2)
        self.assertEqual((r["mw"], r["asked"], r["period"]), (50.0, ["price", "co2"], ("year", 2025)))
        r = mod.read_question(Q3)
        self.assertEqual((r["by_hour"], r["asked"], r["fuels"]), (True, ["price"], ["solar", "wind"]))
        r = mod.read_question("At which hours of the day did CAISO curtail the most solar?")
        self.assertEqual((r["by_hour"], r["asked"], r["fuels"], r["period"]), (True, [], ["solar"], ("last12", None)))
        r = mod.read_question("In the hours CAISO curtailed more than 2,000 MWh of solar over the last twelve months, what did a 1.5 GW data center pay?")
        self.assertEqual((r["threshold"], r["mw"], r["period"], r["asked"]), ("more than 2000 mwh", 1500.0, ("last12", None), ["price"]))      # 2,000 is no year
        r = mod.read_question("In the hours CAISO curtailed solar in 2025, what was the marginal CO2 rate against the average?")
        self.assertEqual((r["marginal"], r["asked"]), (True, ["co2"]))
        r = mod.read_question("In the hours CAISO curtailed wind or solar in 2025, what was the average day-ahead price at SP15?")
        self.assertEqual((r["hub"], r["asked"]), (("TH_SP15_GEN-APND", "SP15"), ["price"]))

    def test_what_it_does_not_give_is_refused_by_name(self):
        for q, word in ((Q1.replace("CAISO", "ERCOT"), "no curtailment table is held for it"),
                        (Q1.replace("CAISO", "Texas"), "no curtailment table is held for it"),
                        (Q1 + " And against the hours ERCOT curtailed?", "names ERCOT"),
                        (Q1.replace("CAISO", "SPP"), "spp_curtailment_daily) is daily, by balancing authority area"),
                        (Q1.replace("CAISO", "the Southwest Power Pool"), "yearly curtailment answer"),
                        ("In the hours CAISO curtailed solar in Kern County in 2025, what was the day-ahead price?", "a place inside California (county)"),
                        ("In the hours CAISO curtailed solar in 2025, what was the day-ahead price at SP15 against NP15?", "one figure for its whole system"),
                        ("What was the day-ahead price at my node in the hours CAISO curtailed solar in 2025?", "a place inside California (node)"),
                        ("In the hours CAISO curtailed solar in the ZP26 zone in 2025, what was the day-ahead price?", "does not say where on the grid"),
                        ("What was the day-ahead price in the hours CAISO curtailed solar near Los Angeles in 2025?", "a place inside California"),
                        # session 23053: a real-time price is read since then (this line pinned "reads no real-time price"); a five-minute
                        # price is what stays refused by name
                        ("In the hours CAISO curtailed solar or wind in 2025, what was the five-minute price?", "gives no five-minute figure"),
                        ("In the hours CAISO curtailed solar in 2025, how often was the day-ahead price negative?", "prices below zero"),
                        ("What was the day-ahead price at 5 pm in the hours CAISO curtailed solar in 2025?", "names an hour of the day"),
                        ("In the hours CAISO curtailed solar for system oversupply in 2025, what was the day-ahead price?", "names a reason"),
                        ("In the hours CAISO curtailed less than 100 MWh of solar in 2025, what was the day-ahead price?", "below a threshold"),
                        ("In the hours CAISO curtailed solar in 2025, what was the median day-ahead price?", "a median figure"),
                        ("In the hours CAISO curtailed solar in 2024 and 2025, what was the day-ahead price?", "more than one year"),
                        ("In the hours CAISO curtailed solar over the last six months, what was the day-ahead price?", "the last six months"),
                        ("In the hours CAISO curtailed solar so far this year, what was the day-ahead price?", "a span this answer does not read"),
                        ("In the hours CAISO curtailed solar last summer, what was the day-ahead price?", "a span this answer does not read"),
                        ("In the hours CAISO curtailed 500 MW of solar in 2025, what was the day-ahead price?", "and no load"),
                        ("What did a 50 MW load pay against a 100 MW load in the hours CAISO curtailed solar in 2025?", "more than one size")):
            with self.assertRaises(mod.NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)

    def test_the_hours_answer_is_asked_in_its_own_words(self):
        rq = mod.read_question("In the hours CAISO curtailed at least 1.5 GW of solar in 2025, what was the day-ahead price?")
        fuels, thr, per = hours_answer.read_question(mod._hours_question("of 2025", rq))
        self.assertEqual((fuels, thr["mwh"], thr["at_least"], per), (["solar"], 1500.0, 1, ("year", 2025)))
        rq = mod.read_question(Q1)
        self.assertEqual(hours_answer.read_question(mod._hours_question("of 2025", rq)), (["solar", "wind"], None, ("year", 2025)))
        self.assertEqual(hours_answer.read_question(mod._hours_question("so far this year", rq))[2], ("ytd", None))
        self.assertEqual(hours_answer.read_question(mod._hours_question("", rq))[2], ("latest", None))
        self.assertEqual(hours_answer.read_question(mod._hours_question("of December 2020", rq))[2], ("month", "2020-12"))


class OnMadeUpTables(General):
    def answer(self, d, q, name="out"):
        return engine.answer(q, in_dir=d, out_dir=os.path.join(d, name), checks=True, log=lambda *_: None)

    def reprinted(self, card):
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        printed = {x["key"] for x in card["reproduced"]["python"]}
        self.assertFalse({k for k, v in card["numbers"].items() if isinstance(v, (int, float))} - printed)

    def test_the_numbers_three_wordings_and_the_python_file(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            cards = [self.answer(d, in_2021(q), f"w{i}") for i, q in enumerate(WORDINGS)]
            for c in cards:
                self.assertEqual(c["id"], NAME, c.get("refusal"))
                self.assertEqual(c["numbers"], cards[0]["numbers"])
                self.reprinted(c)
            card, n = cards[0], cards[0]["numbers"]
            self.assertEqual((n["hours_period"], n["hours_with_price"], n["hours_with_rate"], n["hours_compared"]), (8760, 8750, 8660, JOINT))
            self.assertEqual((n["curtailment_hours"], n["other_hours"], n["curtailment_hours_not_compared"]), (CURT, OTHER, 9))
            self.assertAlmostEqual(n["curtailed_mwh"], MWH, places=6)
            self.assertAlmostEqual(n["curtailed_mwh_not_compared"], 4 * 30 + 1, places=6)
            self.assertAlmostEqual(n["curtailed_mwh_all"], 365 * 30 + 120, places=6)
            self.assertAlmostEqual(n["price_curtailment_usd_mwh"], PRICE_CURT / CURT, places=4)
            self.assertAlmostEqual(n["price_other_usd_mwh"], 60.0, places=4)
            self.assertAlmostEqual(n["price_apart_usd_mwh"], PRICE_CURT / CURT - 60, places=4)
            self.assertAlmostEqual(n["price_all_usd_mwh"], (PRICE_CURT + OTHER * 60) / JOINT, places=4)
            self.assertAlmostEqual(n["rate_curtailment_kg_mwh"], RATE_CURT / CURT, places=4)
            self.assertAlmostEqual(n["rate_other_kg_mwh"], 300.0, places=4)
            self.assertAlmostEqual(n["rate_all_kg_mwh"], (RATE_CURT + OTHER * 300) / JOINT, places=4)
            self.assertEqual((n["top_hour_1"], n["top_hour_2"], n["top_hour_3"]), (12, 13, 2))
            self.assertAlmostEqual(n["top_hours_share_pct"], 100.0, places=6)
            self.assertNotIn("mw", n)
            self.assertNotIn("marginal_curtailment_kg_mwh", n)
            # one definition of a curtailment hour: the curtailment-hours answer's own count for the same year
            theirs = hours_answer.numbers(hours_answer.compute(d, "In how many hours of 2021 was CAISO curtailing wind or solar?")[0])
            self.assertEqual(theirs["hours"], n["curtailment_hours"] + n["curtailment_hours_not_compared"])
            self.assertAlmostEqual(theirs["mwh"], n["curtailed_mwh_all"], places=6)
            sub, why = card["subtitle"], card["why"]
            self.assertIn("In the hours of 2021 in which CAISO curtailed wind or solar (Pacific standard time)", sub)
            self.assertIn(f"USD {PRICE_CURT / CURT:.2f} per MWh, against USD 60.00 in the other hours", sub)
            self.assertIn(f"{RATE_CURT / CURT:.1f} kg per MWh, against 300.0", sub)
            self.assertIn("8,650 of the period's 8,760 hours", why)
            self.assertIn("95 percent floor the flat-load answer uses", why)      # the rate holds 98.9 percent of the hours
            self.assertIn("9 more curtailment hours (121 MWh) lack a price or a rate", why)
            self.assertIn("is not shown to use the energy that was curtailed", why)
            self.assertIn("at the grid's average rate in each hour (EIA-930, consumed)", why)
            self.assertIn("UTC-8", why)
            self.assertNotIn("marginal rate", sub)
            for word in (r"\bfree\b", "clean power", "savings", "avoided", "should", chr(0x2014)):
                self.assertIsNone(re.search(word, sub + why), word)
            self.assertEqual(len(card["rows"]), 24)
            self.assertEqual([r["hour_of_day_pst"] for r in card["rows"]], list(range(24)))
            noon = card["rows"][12]
            self.assertEqual((noon["curtailment_hours"], noon["other_hours"], noon["curtailed_mwh"]), (361, 0, 361 * 20.0))
            self.assertEqual((noon["price_mean_curtailment"], noon["rate_mean_curtailment"], noon["price_mean_other"]), (15.0, 100.0, None))
            self.assertEqual((card["chart"]["kind"], len(card["chart"]["x"]), len(card["chart"]["series"])), ("bars_free", 24, 2))
            lines = {x["table"]: x for x in card["table_lines"]}
            self.assertEqual(sorted(lines), ["caiso_curtailment_intervals", "carbon_intensity_hourly", "iso_hub_prices_history"])
            self.assertEqual(lines["iso_hub_prices_history"]["publisher"], "CAISO")      # a held grid's rows are in the table and are not read
            self.assertTrue(all(x["read"] == "2022-02-02" for x in lines.values()), lines)

    def test_a_load_in_the_curtailment_hours_beside_every_hour(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            card = self.answer(d, in_2021(Q2))
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            n = card["numbers"]
            self.assertEqual(n["mw"], 50.0)
            self.assertAlmostEqual(n["load_curtailment_mwh"], 50 * CURT, places=3)
            self.assertAlmostEqual(n["load_curtailment_usd"], 50 * PRICE_CURT, places=2)
            self.assertAlmostEqual(n["load_curtailment_t"], 50 * RATE_CURT / 1000, places=3)
            self.assertAlmostEqual(n["load_all_mwh"], 50 * JOINT, places=3)
            self.assertAlmostEqual(n["load_all_usd"], 50 * (PRICE_CURT + OTHER * 60), places=2)
            self.assertAlmostEqual(n["load_all_t"], 50 * (RATE_CURT + OTHER * 300) / 1000, places=3)
            self.reprinted(card)
            self.assertIn("A 50 MW load taken only in the hours CAISO curtailed wind or solar in 2021, at day-ahead prices and at the grid's average "
                          "CO2 rate: USD 898,500 and 5,395 t of CO2; the same 50 MW in every hour compared: USD 24.33 million and 122,530 t of CO2",
                          card["subtitle"])
            self.assertIn("These are the figures of the hours compared, not of the whole period", card["why"])

    def test_the_hours_of_the_day_lead_when_they_are_asked(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            card = self.answer(d, in_2021(Q3))
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            self.reprinted(card)
            self.assertTrue(card["subtitle"].startswith("In 2021 CAISO curtailed the most wind or solar in the hours of the day beginning 12:00, 13:00 "
                                                        "and 02:00 (Pacific standard time): 100.0% of the 11,070 MWh curtailed"), card["subtitle"])
            self.assertIn(f"the day-ahead price averaged USD {PRICE_CURT / CURT:.2f} per MWh", card["subtitle"])
            self.assertNotIn("CO2", card["subtitle"])      # the question asks for the price
            self.assertEqual(sum(card["chart"]["series"][0]["values"]), 11070)
            rows, meta = mod.compute(d, "At which hours of the day did CAISO curtail the most solar in 2021?")      # no price word: the hours alone
            sub = mod.card(rows, meta, mod.numbers(rows))["subtitle"]
            self.assertTrue(sub.endswith("100.0% of the 10,950 MWh curtailed"), sub)
            self.assertIn("beginning 12:00 and 13:00", sub)

    def test_a_threshold_one_fuel_and_one_hub(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            rows, meta = mod.compute(d, "In the hours CAISO curtailed more than 5 MWh of wind or solar in 2021, what was the day-ahead price?")
            n = mod.numbers(rows)
            self.assertEqual((n["curtailment_hours"], n["other_hours"], n["threshold_mwh"]), (SOLAR, JOINT - SOLAR, 5.0))
            self.assertAlmostEqual(n["curtailed_mwh_other_hours"], WIND, places=6)      # the wind hours hold 1 MWh each: under the threshold
            self.assertAlmostEqual(n["price_curtailment_usd_mwh"], 15.0, places=4)
            self.assertAlmostEqual(n["rate_curtailment_kg_mwh"], 100.0, places=4)
            c = mod.card(rows, meta, n)
            self.assertIn(f"In the {SOLAR} hours of 2021 in which CAISO curtailed more than 5 MWh of wind or solar", c["subtitle"])
            self.assertIn("USD 15.00 per MWh, against USD 60.00 in the other hours", c["subtitle"])
            self.assertIn("at or under the threshold, 119 MWh in all", c["why"])
            rows, meta = mod.compute(d, "What was the day-ahead price when CAISO was curtailing solar in 2021?")
            n = mod.numbers(rows)
            self.assertEqual((n["curtailment_hours"], n["curtailed_mwh_other_hours"], n["price_curtailment_usd_mwh"]), (SOLAR, 0.0, 15.0))
            self.assertIn("curtailed solar", mod.card(rows, meta, n)["subtitle"])
            rows, meta = mod.compute(d, "In the hours CAISO curtailed wind or solar in 2021, what was the average day-ahead price at SP15?")
            n = mod.numbers(rows)      # SP15 holds every hour: only the rate's 100 hours are not compared
            self.assertEqual((n["hours_with_price"], n["hours_compared"], n["curtailment_hours"]), (8760, 8660, SOLAR + 120))
            self.assertAlmostEqual(n["price_curtailment_usd_mwh"], (SOLAR * 10 + 120 * 50) / (SOLAR + 120), places=4)
            self.assertAlmostEqual(n["price_other_usd_mwh"], 50.0, places=4)
            c = mod.card(rows, meta, n)
            self.assertIn("the day-ahead price at SP15 averaged", c["subtitle"])
            self.assertIn("the SP15 hub (TH_SP15_GEN-APND)", c["why"])

    def test_the_marginal_rate_beside_the_average_on_a_made_up_table(self):
        q = "What would a 50 MW load that ran only in the hours CAISO curtailed in 2021 have paid, and how many tons of CO2 at the average and the marginal rate?"
        with tempfile.TemporaryDirectory() as d:
            tables(d, marginal=True)
            card = self.answer(d, q)
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            n = card["numbers"]
            marg = SOLAR * 400 + WIND * 500
            self.assertAlmostEqual(n["marginal_curtailment_kg_mwh"], marg / CURT, places=4)
            self.assertAlmostEqual(n["marginal_other_kg_mwh"], 500.0, places=4)
            self.assertAlmostEqual(n["marginal_all_kg_mwh"], (marg + OTHER * 500) / JOINT, places=4)
            self.assertAlmostEqual(n["load_curtailment_t_marginal"], 50 * marg / 1000, places=3)
            self.assertAlmostEqual(n["load_all_t_marginal"], 50 * (marg + OTHER * 500) / 1000, places=3)
            self.assertAlmostEqual(n["load_curtailment_t"], 50 * RATE_CURT / 1000, places=3)      # the average rate stays beside it
            self.reprinted(card)
            self.assertIn("5,395 t of CO2 (17,415 t at EPA AVERT's marginal rate)", card["subtitle"])
            self.assertIn(research_marginal.CAVEAT, card["why"])
            self.assertIn("the true marginal rate is near zero", card["why"])
            self.assertIn("the marginal tons of the curtailment hours are an upper reading", card["why"])
            self.assertIn(research_marginal.TABLE, [x["table"] for x in card["table_lines"]])
            self.assertIn("marginal_sum_curtailment", card["rows"][0])
            card = self.answer(d, in_2021(Q1), "plain")      # not asked: the table is not read and no marginal figure is on the card
            self.assertNotIn("marginal_curtailment_kg_mwh", card["numbers"])
            self.assertNotIn(research_marginal.TABLE, [x["table"] for x in card["table_lines"]])
            self.assertNotIn("marginal_sum_curtailment", card["rows"][0])
        with tempfile.TemporaryDirectory() as d:      # the table is not on the machine: refused, naming it, and nothing is borrowed
            tables(d)
            card = self.answer(d, q)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn(research_marginal.TABLE, card["refusal"])
            self.assertIn("not on this machine", card["refusal"])
            self.assertEqual(card["numbers"], {})

    def test_a_period_is_whole_or_it_is_not_answered(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d, np15_lacks=100)      # a price at both hubs in 98.9 percent of the hours
            with self.assertRaises(mod.NoData) as e:
                mod.compute(d, in_2021(Q1))
            self.assertIn("8,660 of the 8,760 hours of 2021, under 99 percent", str(e.exception))
            rows, _ = mod.compute(d, "In the hours CAISO curtailed wind or solar in 2021, what was the average day-ahead price at SP15?")      # SP15 is whole
            self.assertEqual(mod.numbers(rows)["hours_with_price"], 8760)
            for year, word in ((2022, "not held for every day of 2022"), (2020, "not held for every day of 2020")):
                with self.assertRaises(mod.NoData) as e:
                    mod.compute(d, Q1.replace("2025", str(year)))
                self.assertIn(word, str(e.exception))
                self.assertIn("this answer reads a calendar year held whole", str(e.exception))
                self.assertNotIn("so far\" is answered", str(e.exception))
        with tempfile.TemporaryDirectory() as d:
            tables(d, rate_lacks=500)      # a rate in 94.3 percent of the hours
            with self.assertRaises(mod.NoData) as e:
                mod.compute(d, in_2021(Q1))
            self.assertIn("8,260 of the 8,760 hours of 2021, under 95 percent", str(e.exception))
        with tempfile.TemporaryDirectory() as d:
            tables(d, np15_lacks=0, rate_lacks=0)      # every hour holds all three: the 99 percent rule, and no floor is spoken of
            rows, meta = mod.compute(d, in_2021(Q1))
            n = mod.numbers(rows)
            self.assertEqual((n["hours_compared"], n["curtailment_hours"], n["curtailment_hours_not_compared"]), (8760, 850, 0))
            self.assertNotIn("95 percent floor", mod.card(rows, meta, n)["why"])

    def test_the_last_twelve_whole_months(self):
        q = "In the hours CAISO curtailed wind or solar over the last twelve months, what was the day-ahead price and the grid's CO2 rate?"
        with tempfile.TemporaryDirectory() as d:
            tables(d, first=dt.datetime(2020, 12, 1))      # thirteen months; the rate's last hour is 27 December 2021: November is the last whole month
            card = self.answer(d, q)
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            n = card["numbers"]
            self.assertEqual((n["hours_period"], n["hours_with_price"], n["hours_with_rate"], n["hours_compared"]), (8760, 8750, 8760, 8750))
            self.assertEqual((n["curtailment_hours"], n["curtailment_hours_not_compared"]), (365 * 2 + 120 - 1, 1))
            self.reprinted(card)
            self.assertIn("the twelve months from December 2020 to November 2021", card["subtitle"])
            self.assertIn("no year was named", card["answers"])
            self.assertNotIn("95 percent floor", card["why"])
        with tempfile.TemporaryDirectory() as d:
            tables(d)      # 2021 alone: the twelve months to November 2021 begin in December 2020, which is not held
            with self.assertRaises(mod.NoData) as e:
                mod.compute(d, q)
            self.assertIn("December 2020", str(e.exception))

    def test_the_do_file_keeps_the_owner_s_rules(self):
        text = mod.stata(9)
        self.assertNotIn("///", text)
        self.assertIn("replace force", text)
        self.assertIn("varnames(10) rowrange(11)", text)
        self.assertIn(mod.CSV_NAME, text)


if __name__ == "__main__":
    unittest.main()
