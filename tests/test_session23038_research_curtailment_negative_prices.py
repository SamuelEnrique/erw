"""Chain 910 (session 23038): the hours with a day-ahead price below zero, with curtailment (the fourth thirty's fd06).

The Research answer curtailment_hours_price_co2 (warehouse/analysis/research/q_curtailment_hours_price_co2.py) now counts,
over the hours it compares, the hours with a day-ahead price below zero, how many of them were curtailment hours, and the
share of the curtailment hours that had a price below zero. Pinned here without the warehouse's tables: the pick (fd06 as
typed and its wordings go to it; a plain count of curtailment hours stays the curtailment-hours answer's, a plain count of
hours below zero stays the hub price answers'; the curtailment-hours answer's own wording stays with it), the refusals by
name, and, on tables MADE UP here and written into a temporary folder (every curtailment, price and rate below is invented:
a pattern, not data), the numbers against arithmetic done in this file, a price of exactly zero counted apart, the hours
that hold a price and no rate counted apart, and the Python file reprinting every figure. No table of the warehouse, no
network and no model is used: RESEARCH_GENERAL is set to off for each test and put back after it.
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
import q_curtailment_hours_price_co2 as mod  # noqa: E402

NAME = "curtailment_hours_price_co2"
FD06 = "How many hours of 2025 had a negative day-ahead price at CAISO's SP15, and in how many of them was CAISO curtailing solar?"
WORDINGS = [FD06,
            "How many hours of 2025 had a day-ahead price below zero at SP15, and how many of those were hours in which CAISO curtailed solar?",
            "Of the hours in 2025 with a negative day-ahead price at SP15, how many were hours in which CAISO curtailed solar?"]
NO_HUB = "How many hours of 2025 had a day-ahead price below zero while CAISO was curtailing wind or solar?"
WIND = "How many hours of 2025 had a negative day-ahead price at SP15, and in how many of them was CAISO curtailing wind?"
THRESHOLD = "How many hours of 2025 had a negative day-ahead price at SP15, and in how many of them was CAISO curtailing more than 15 MWh of solar?"
NP15 = "How many hours of 2025 had a negative day-ahead price at NP15, and in how many of them was CAISO curtailing solar?"
LAST12 = "How many hours of the last twelve months had a negative day-ahead price in CAISO, and in how many of them was CAISO curtailing solar?"
OLD = "In the hours CAISO curtailed solar or wind in 2025, what was the day-ahead price and the grid's CO2 rate, against the other hours?"
PARTS = ("solar hours", "sunlight hours", "daylight hours", "daytime hours", "evening hours", "morning hours", "afternoon hours", "nighttime hours",
         "midday hours")
READ = "2022-02-02T02:02:02Z"
SERIES = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")


def utc(pst):
    return (pst + dt.timedelta(hours=8)).strftime("%Y-%m-%dT%H:%M:%SZ")


def write(folder, table, head, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910, session 23038): {head}\n# Retrieved: 20220202T020202Z (UTC) by a test\n")
        f.write(",".join(SERIES) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def series(entity, variable, ts, value, unit, freq, market="", node=""):
    r = dict.fromkeys(SERIES, "")
    r.update({"entity": entity, "variable": variable, "ts_utc": ts, "value": value, "unit": unit, "freq": freq, "market": market, "node": node,
              "source": "made-up", "retrieved_at": READ})
    return [r[c] for c in SERIES]


def sp15(h):
    """A made-up SP15 price: below zero in the hour from 12:00 every day, in the hour from 03:00 on the first of a month and in the hour from
    02:00 on the first three days of a month; exactly zero in the hour from 13:00 on the first five days of a month; 10 or 50 otherwise."""
    if h.hour == 12:
        return -5
    if h.hour == 13:
        return 0 if h.day <= 5 else 10
    if h.hour == 3 and h.day == 1:
        return -2
    if h.hour == 2 and h.day <= 3:
        return -1
    return 50


def np15(h):
    """A made-up NP15 price, never below zero: 3 in the hour from 12:00 (the mean with SP15 is then -1), 0 where SP15 is 0, 20 otherwise."""
    if h.hour == 12:
        return 3
    if h.hour == 13 and h.day <= 5:
        return 0
    return 20


def tables(folder, first=dt.datetime(2021, 1, 1), rate_lacks=100):
    """Every figure is made up. Pacific standard time, from `first` to the end of 2021:
    curtailment  each day 20 MWh of solar in the hour from 12:00 and 10 MWh in the hour from 13:00 (one five-minute row of 240 MW and one of
                 120 MW); on the first ten days of each month 1 MWh of wind in the hour from 02:00 (one row of 12 MW)
    prices       sp15() and np15() above, every hour
    rate         100 kg per MWh in the hours from 12:00 and 13:00, 300 in every other hour; the last `rate_lacks` hours of 2021 are missing
                 (the last 100: 27 December 20:00 to 31 December 23:00, which holds the two solar hours of 28, 29, 30 and 31 December)"""
    end = dt.datetime(2022, 1, 1)
    hours = [first + dt.timedelta(hours=i) for i in range(int((end - first).total_seconds() // 3600))]
    year = [h for h in hours if h.year == 2021]
    no_rate = set(year[len(year) - rate_lacks:] if rate_lacks else [])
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
    rows = [series("caiso:TH_SP15_GEN-APND", "lmp_dam", utc(h), sp15(h), "USD/MWh", "PT1H", "caiso_dam", "TH_SP15_GEN-APND") for h in hours]
    rows += [series("caiso:TH_NP15_GEN-APND", "lmp_dam", utc(h), np15(h), "USD/MWh", "PT1H", "caiso_dam", "TH_NP15_GEN-APND") for h in hours]
    rows += [series("caiso:TH_SP15_GEN-APND", "lmp_rtm_15m_mean", utc(h), -999, "USD/MWh", "PT15M", "caiso_rtm", "TH_SP15_GEN-APND") for h in hours[:48]]
    rows += [series("nyiso:A HELD HUB", "lmp_dam", utc(h), -777, "USD/MWh", "PT1H", "nyiso_dam", "A HELD HUB") for h in hours[:24]]      # never read
    write(folder, "iso_hub_prices_history", "hub prices, USD/MWh", rows)
    write(folder, "iso_dam_hub_prices", "daily hub prices, USD/MWh",
          [series("caiso:TH_SP15_GEN-APND", "lmp_dam", utc(h), -555, "USD/MWh", "PT1H", "caiso_dam", "TH_SP15_GEN-APND") for h in hours[:24]])      # the history holds these
    rows = [series("eia930:CISO", "intensity_demand", utc(h), 100 if h.hour in (12, 13) else 300, "kgCO2/MWh", "PT1H") for h in hours if h not in no_rate]
    write(folder, "carbon_intensity_hourly", "carbon intensity, kgCO2/MWh", rows)


def in_2021(q):
    return q.replace("2025", "2021")


# the arithmetic of the made-up year 2021, done here. 8,760 hours; every hour holds a price; the rate lacks the last 100, so 8,660 are compared
COMPARED = 8760 - 100
SOLAR = 365 * 2 - 4 * 2      # solar curtailment hours compared: two a day, less the two of each of the four days without a rate
WIND_HOURS = 12 * 10      # wind curtailment hours: the hour from 02:00 on ten days of each month, all compared
# SP15 below zero: the hour from 12:00 every day (365, four of them not compared), 03:00 on the first of each month (12), 02:00 on three days (36)
BELOW_ALL = 365 + 12 + 36
BELOW = BELOW_ALL - 4      # 409 of the hours compared
BELOW_SOLAR = 365 - 4      # of them with solar curtailment: the hours from 12:00
ZERO = 12 * 5      # exactly zero: the hour from 13:00 on five days of each month, each a solar curtailment hour


class General(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def name(self, q):
        m, why = engine.pick(q)
        return m.NAME if m else "none (" + why[0] + ")"


class ThePick(General):
    def test_fd06_and_its_wordings_go_to_it(self):
        for q in WORDINGS + [NO_HUB, WIND, THRESHOLD, NP15, LAST12, FD06.replace("2025", "2024"),
                             "How many hours of 2025 had a day-ahead price under zero at NP15 while CAISO was curtailing wind?"]:
            self.assertEqual(self.name(q), NAME, q)

    def test_a_plain_count_stays_where_it_went(self):
        for q, name in (("In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours?", "caiso_curtailment_hours"),
                        ("In how many hours of 2025 was CAISO curtailing solar?", "caiso_curtailment_hours"),
                        ("How many hours did CAISO curtail wind in 2024?", "caiso_curtailment_hours"),
                        ("How many hours of 2025 had solar curtailment in CAISO?", "caiso_curtailment_hours"),
                        ("In how many hours of 2025 did CAISO curtail more than 1,000 MWh of solar?", "caiso_curtailment_hours"),
                        ("How much solar and wind did CAISO curtail in 2025, and in how many hours?", "caiso_curtailment_hours"),
                        # a count of hours below zero with no curtailment word: the hub price answers'
                        ("How many hours of 2025 had a negative day-ahead price at CAISO's SP15?", "hub_price_year"),
                        ("In how many hours of 2025 was the day-ahead price at CAISO's SP15 hub negative?", "hub_price_year"),
                        ("In how many hours of 2025 was the day-ahead price at SPP's South hub below zero?", "spp_hub_year"),
                        ("In how many hours of 2025 was the real-time price at ERCOT's West hub below zero?", "ercot_hub_price")):
            self.assertEqual(self.name(q), name, q)

    def test_the_curtailment_hours_answer_s_own_wording_stays_with_it(self):
        # "in how many hours", "how many hours did", "how many hours was" and "how many hours were" count the curtailment: with a price beside
        # them the curtailment-hours answer is picked and refuses the price, as before this session; with tons of CO2 or a part of the day it
        # keeps the question, as before
        for q in ("In how many hours of 2025 was CAISO curtailing solar while prices were negative?",
                  "In how many hours of 2025 was the day-ahead price at SP15 below zero, and in how many of those hours was CAISO curtailing solar?",
                  "In how many hours of 2025 was CAISO curtailing solar, and what was the day-ahead price in those hours?",
                  "What share of the hours CAISO curtailed wind or solar in 2025 had a day-ahead price below zero?"):
            self.assertEqual(self.name(q), "none (measure)", q)
        for q in ("In how many hours of 2025 was CAISO curtailing solar, and how many tons of CO2 did the grid emit in those hours?",
                  "How many hours did CAISO curtail wind at night in 2025?",
                  "How many hours were there in 2025 in which CAISO curtailed solar, and how many tons of CO2 was that?"):
            self.assertEqual(self.name(q), "caiso_curtailment_hours", q)

    def test_the_words_of_avoid(self):
        for k in PARTS + ("in how many hours", "how many hours did", "how many hours was", "how many hours were", "number of hours", "share of the hours"):
            self.assertIn(k, mod.AVOID, k)
        for k in ("how many hours", "in how many"):      # the two that kept fd06 away
            self.assertNotIn(k, mod.AVOID, k)
        w = engine.words(FD06)
        self.assertFalse([k for k in mod.AVOID if k in w])
        for q in ("In the solar hours of 2025, what was the day-ahead price when CAISO curtailed?",
                  "What was the day-ahead price in the evening hours when CAISO curtailed wind in 2025?",
                  "In the daytime hours of 2025 in which CAISO curtailed solar, what was the grid's CO2 rate?"):
            self.assertNotEqual(self.name(q), NAME, q)
            self.assertTrue([k for k in PARTS if k in engine.words(q)], q)

    def test_a_held_grid_and_a_month_are_refused_before_any_table(self):
        for place in ("New York", "MISO", "New England"):
            q = f"How many hours of 2025 had a negative day-ahead price in {place}, and in how many of them was {place} curtailing wind?"
            self.assertEqual(self.name(q), "none (held)", q)
        self.assertEqual(self.name(FD06.replace("of 2025", "of June 2025")), "none (period)")


class TheQuestion(General):
    def test_it_is_read(self):
        r = mod.read_question(FD06)
        self.assertEqual((r["below_zero"], r["hub"], r["fuels"], r["period"], r["threshold"], r["asked"], r["mw"], r["by_hour"], r["marginal"]),
                         (True, ("TH_SP15_GEN-APND", "SP15"), ["solar"], ("year", 2025), "", ["price"], None, False, False))
        for q in WORDINGS[1:]:
            r2 = mod.read_question(q)
            self.assertEqual((r2["below_zero"], r2["hub"], r2["fuels"], r2["period"]), (True, r["hub"], ["solar"], ("year", 2025)), q)
        r = mod.read_question(NO_HUB)
        self.assertEqual((r["below_zero"], r["hub"], r["fuels"]), (True, None, ["solar", "wind"]))
        r = mod.read_question(THRESHOLD)
        self.assertEqual((r["below_zero"], r["threshold"]), (True, "more than 15 mwh"))
        r = mod.read_question(LAST12)
        self.assertEqual((r["below_zero"], r["period"], r["hub"]), (True, ("last12", None), None))
        for words in ("under zero", "less than zero", "below $0", "below USD 0", "below 0 dollars", "under 0"):      # zero written as a figure
            q = f"How many hours of 2025 had a day-ahead price {words} at SP15 while CAISO was curtailing solar?"
            self.assertTrue(mod.read_question(q)["below_zero"], q)
        self.assertFalse(mod.read_question(OLD)["below_zero"])      # the answer's own question is read as before

    def test_what_it_does_not_give_is_refused_by_name(self):
        load = "What would a 50 MW load have paid in the hours CAISO curtailed solar in 2025 while prices were negative?"
        # session 23053: the first line pinned "reads no real-time price"; the real-time price is read since then, and a count of hours
        # with a real-time price below zero is refused in its own words
        for q, word in ((FD06.replace("day-ahead", "real-time"), "counts hours by their price only at the day-ahead price"),
                        ("How many hours of 2025 had a negative day-ahead price at SPP's South hub, and in how many of them was SPP curtailing wind?",
                         "spp_curtailment_daily) is daily"),
                        ("How many hours of 2025 had a negative day-ahead price at ERCOT's West hub, and in how many of them was ERCOT curtailing wind?",
                         "no curtailment table is held for it"),
                        ("Why were day-ahead prices negative in the hours CAISO curtailed solar in 2025?", "asks why prices were below zero"),
                        ("How many hours of 2025 had a negative day-ahead price while CAISO curtailed solar, and what caused them?", "gives no cause"),
                        ("How many hours of 2025 had a day-ahead price below USD 10 per MWh while CAISO was curtailing solar?",
                         "a price level other than zero (below usd 10)"),
                        ("How many hours of 2025 had a day-ahead price under $5 while CAISO was curtailing solar?", "a price level other than zero"),
                        ("How many hours of 2025 had a day-ahead price below 0.5 dollars while CAISO was curtailing solar?",
                         "a price level other than zero (below 0.5 dollars)"),
                        ("How many hours of 2025 had a negative day-ahead price at SP15, or one below 5 dollars, while CAISO was curtailing solar?",
                         "a price level other than zero (below 5 dollars)"),
                        ("How many hours of 2025 had a day-ahead price above 50 dollars per MWh while CAISO was curtailing solar?",
                         "a price level other than zero (above 50 dollars)"),
                        ("How many hours of 2025 had a day-ahead price at or below zero at SP15 while CAISO was curtailing solar?",
                         "prices at or below zero"),
                        ("How many hours of 2025 had a day-ahead price of zero or less at SP15 while CAISO was curtailing solar?", "exactly zero"),
                        (FD06.replace("SP15", "SP15 against NP15"), "one figure for its whole system"),
                        ("How negative was the day-ahead price at SP15 in the hours CAISO curtailed solar in 2025?", "how far below zero"),
                        ("How many hours of 2025 had a negative day-ahead price while CAISO curtailed solar, and at which hours of the day?",
                         "at which hours of the day prices were below zero"),
                        (load, "names a load of 50 MW in the hours with a price below zero"),
                        ("How many hours of 2025 had a negative day-ahead price while CAISO curtailed solar, and what was the grid's CO2 rate in them?",
                         "CO2 in the hours with a price below zero"),
                        ("How many hours of 2025 were negative while CAISO was curtailing solar, in dollars?", "names no price"),
                        ("In the hours CAISO curtailed solar in 2025, how often was the day-ahead price negative?", "does not ask how many hours"),
                        ("In the hours CAISO curtailed solar in 2025, was the day-ahead price ever negative?", "prices below zero"),
                        ("How many hours of 2024 and 2025 had a negative day-ahead price at SP15 while CAISO was curtailing solar?", "more than one year"),
                        ("How many hours of the last six months had a negative day-ahead price at SP15 while CAISO was curtailing solar?",
                         "the last six months"),
                        ("How many hours of 2025 had a negative day-ahead price at SP15 while CAISO was curtailing less than 100 MWh of solar?",
                         "below a threshold"),
                        # a count that reaches this answer and names no price below zero
                        ("How many hours of 2025 was CAISO curtailing solar, and how many tons of CO2 did the grid emit in those hours?",
                         "names no price below zero"),
                        ("How many hours of 2025 had solar curtailment in CAISO, and what was the day-ahead price in them?", "curtailment-hours answer's"),
                        ("How many hours of 2025 had solar curtailment in CAISO overnight?", "by the time of day (overnight)"),
                        ("How many hours of 2025 had solar curtailment in CAISO at 5 pm, and what was the price?", "by the time of day (5 pm)")):
            with self.assertRaises(mod.NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)

    def test_a_day_ahead_price_is_not_hours_a_day(self):
        # "had a day-ahead price" holds the words " a day ", which the curtailment-hours answer's list reads as hours a day
        self.assertTrue(mod.read_question("How many hours of 2025 had a day-ahead price below zero at SP15 while CAISO was curtailing solar?")["below_zero"])
        with self.assertRaises(mod.NoData) as e:
            mod.read_question("How many hours a day had a negative day-ahead price at SP15 while CAISO was curtailing solar in 2025?")
        self.assertIn("a run of hours or for hours a day", str(e.exception))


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
            self.assertEqual((n["hours_period"], n["hours_with_price"], n["hours_with_rate"], n["hours_compared"]), (8760, 8760, COMPARED, COMPARED))
            self.assertEqual((n["curtailment_hours"], n["other_hours"], n["curtailment_hours_not_compared"]), (SOLAR, COMPARED - SOLAR, 8))
            self.assertEqual((n["price_below_zero_hours"], n["price_below_zero_curtailment_hours"], n["price_below_zero_other_hours"]),
                             (BELOW, BELOW_SOLAR, BELOW - BELOW_SOLAR))
            self.assertEqual((BELOW, BELOW_SOLAR, BELOW - BELOW_SOLAR), (409, 361, 48))
            self.assertAlmostEqual(n["price_below_zero_share_pct"], 409 / 8660 * 100, places=6)
            self.assertAlmostEqual(n["curtailment_share_of_price_below_zero_pct"], 361 / 409 * 100, places=6)
            self.assertAlmostEqual(n["price_below_zero_share_of_curtailment_hours_pct"], 361 / 722 * 100, places=6)      # 50 percent
            self.assertAlmostEqual(n["price_below_zero_share_of_other_hours_pct"], 48 / 7938 * 100, places=6)
            # a price of exactly zero is not below zero: counted apart, in none of the counts above
            self.assertEqual((n["price_zero_hours"], n["price_zero_curtailment_hours"]), (ZERO, ZERO))
            # the 100 hours with a price and no rate are not compared: four of them are below zero, in curtailment hours
            self.assertEqual((n["hours_with_price_not_compared"], n["price_below_zero_hours_not_compared"],
                              n["price_below_zero_curtailment_hours_not_compared"]), (100, 4, 4))
            self.assertEqual((n["price_below_zero_hours_with_price"], n["price_below_zero_curtailment_hours_with_price"]), (BELOW_ALL, 365))
            sub, why = card["subtitle"], card["why"]
            self.assertEqual(sub, "In 2021 CAISO's day-ahead price at SP15 was below zero in 409 of the hours compared (Pacific standard time), and CAISO "
                                  "was curtailing solar in 361 of them (88.3%)")
            self.assertLessEqual(len(re.findall(r"\d[\d,.]*", sub.replace("2021", "").replace("SP15", ""))), 3)      # three numbers and the year
            self.assertIn("A price below zero: 409 of the 8,660 hours compared (4.7%) had a day-ahead price below zero at the SP15 hub.", why)
            self.assertIn("CAISO was curtailing solar in 361 of them (88.3%) and in 48 it was not.", why)
            self.assertIn("of the 722 curtailment hours compared, 361 had a price below zero (50.0%); of the 7,938 other hours, 48 (0.6%)", why)
            self.assertIn("A price of exactly zero is not below zero: 60 of the hours compared were at exactly zero (60 of them curtailment hours)", why)
            self.assertIn("100 hours of the period hold a price and no CO2 rate and are not compared: 4 of them had a price below zero, 4 of those in "
                          "curtailment hours, so that over every hour of the period with a price (8,760) 413 were below zero and 365 of those were "
                          "curtailment hours.", why)
            self.assertIn("no cause is shown", why)
            self.assertIn("8,660 of the period's 8,760 hours", why)
            self.assertIn("UTC-8", why)
            self.assertIn("A price of exactly zero is not below zero.", card["answers"])
            self.assertIn("the SP15 hub (TH_SP15_GEN-APND)", card["answers"])
            for word in (r"\bfree\b", "savings", "avoided", "should", chr(0x2014)):
                self.assertIsNone(re.search(word, sub + why + card["answers"]), word)
            # the file: 24 rows, the counts by hour of the day
            self.assertEqual(len(card["rows"]), 24)
            rows = {r["hour_of_day_pst"]: r for r in card["rows"]}
            self.assertEqual((rows[12]["price_below_zero_hours"], rows[12]["price_below_zero_curtailment_hours"],
                              rows[12]["price_below_zero_hours_not_compared"], rows[12]["price_below_zero_curtailment_hours_not_compared"]), (361, 361, 4, 4))
            self.assertEqual((rows[3]["price_below_zero_hours"], rows[3]["price_below_zero_curtailment_hours"]), (12, 0))
            self.assertEqual((rows[2]["price_below_zero_hours"], rows[2]["price_below_zero_curtailment_hours"]), (36, 0))      # wind was not asked
            self.assertEqual((rows[13]["price_below_zero_hours"], rows[13]["price_zero_hours"], rows[13]["price_zero_curtailment_hours"]), (0, 60, 60))
            self.assertEqual(sum(r["price_below_zero_hours"] for r in card["rows"]), 409)
            chart = card["chart"]
            self.assertEqual((chart["kind"], len(chart["x"]), len(chart["series"])), ("bars_free", 24, 2))
            self.assertEqual((sum(chart["series"][0]["values"]), sum(chart["series"][1]["values"])), (361, 48))
            self.assertEqual(card["callouts"][0]["before"]["text"], "409")
            self.assertEqual(card["callouts"][0]["after"]["text"], "361")
            self.assertEqual((card["callouts"][1]["before"]["text"], card["callouts"][1]["after"]["text"]), ("50.0%", "0.6%"))
            lines = {x["table"]: x for x in card["table_lines"]}
            self.assertEqual(sorted(lines), ["caiso_curtailment_intervals", "carbon_intensity_hourly", "iso_hub_prices_history"])
            self.assertEqual(lines["iso_hub_prices_history"]["publisher"], "CAISO")      # a held grid's rows are in the table and are not read

    def test_no_hub_wind_and_a_threshold(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            # no hub named: the plain mean of SP15 and NP15, below zero only in the hour from 12:00 ((-5 + 3) / 2); zero where both are zero
            rows, meta = mod.compute(d, in_2021(NO_HUB))
            n = mod.numbers(rows)
            self.assertEqual((n["curtailment_hours"], n["price_below_zero_hours"], n["price_below_zero_curtailment_hours"], n["price_zero_hours"]),
                             (SOLAR + WIND_HOURS, 361, 361, ZERO))
            self.assertEqual((n["price_below_zero_hours_with_price"], n["price_below_zero_curtailment_hours_with_price"]), (365, 365))
            c = mod.card(rows, meta, n)
            self.assertEqual(c["subtitle"], "In 2021 CAISO's day-ahead price, the mean of SP15 and NP15, was below zero in 361 of the hours compared "
                                            "(Pacific standard time), and CAISO was curtailing wind or solar in 361 of them (100.0%)")
            self.assertIn("on the plain mean of the SP15 and NP15 hubs (an hour in which one hub alone was below zero is counted only if the mean was)",
                          c["why"])
            # wind alone, at SP15: the wind hours are the hour from 02:00 on ten days of a month; SP15 is below zero in it on three
            rows, meta = mod.compute(d, in_2021(WIND))
            n = mod.numbers(rows)
            self.assertEqual((n["curtailment_hours"], n["price_below_zero_hours"], n["price_below_zero_curtailment_hours"], n["price_zero_curtailment_hours"]),
                             (WIND_HOURS, BELOW, 36, 0))
            self.assertAlmostEqual(n["price_below_zero_share_of_curtailment_hours_pct"], 30.0, places=6)
            self.assertIn("CAISO was curtailing wind in 36 of them (8.8%)", mod.card(rows, meta, n)["subtitle"])
            # a threshold on the curtailment: only the hour from 12:00 holds more than 15 MWh
            rows, meta = mod.compute(d, in_2021(THRESHOLD))
            n = mod.numbers(rows)
            self.assertEqual((n["threshold_mwh"], n["curtailment_hours"], n["price_below_zero_hours"], n["price_below_zero_curtailment_hours"],
                              n["price_zero_curtailment_hours"]), (15.0, 361, BELOW, 361, 0))
            self.assertIn("CAISO was curtailing more than 15 MWh of solar in 361 of them", mod.card(rows, meta, n)["subtitle"])

    def test_no_hour_below_zero(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            card = self.answer(d, in_2021(NP15))      # the made-up NP15 price is never below zero, and exactly zero in 60 hours
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            n = card["numbers"]
            self.assertEqual((n["price_below_zero_hours"], n["price_below_zero_curtailment_hours"], n["price_zero_hours"],
                              n["price_below_zero_hours_with_price"]), (0, 0, ZERO, 0))
            self.assertNotIn("curtailment_share_of_price_below_zero_pct", n)      # no share of no hours
            self.reprinted(card)
            self.assertEqual(card["subtitle"], "In 2021 CAISO's day-ahead price at NP15 was below zero in none of the 8,660 hours compared (Pacific "
                                               "standard time); CAISO was curtailing solar in 722 of those hours")

    def test_the_answer_s_own_question_is_as_it_was(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            card = self.answer(d, in_2021(OLD))
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            self.assertFalse([k for k in card["numbers"] if "zero" in k or k == "hours_with_price_not_compared"])
            self.assertFalse([k for k in card["rows"][0] if "zero" in k])      # the columns are in the file only when the question asks
            self.assertNotIn("below zero", card["subtitle"] + card["why"] + card["answers"])
            self.reprinted(card)
            self.assertEqual(card["numbers"]["curtailment_hours"], SOLAR + WIND_HOURS)

    def test_a_period_is_whole_or_it_is_not_answered(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d, rate_lacks=500)      # a rate in 94.3 percent of the hours: the same floor as the answer's other figures
            with self.assertRaises(mod.NoData) as e:
                mod.compute(d, in_2021(FD06))
            self.assertIn("8,260 of the 8,760 hours of 2021, under 95 percent", str(e.exception))
        with tempfile.TemporaryDirectory() as d:
            tables(d, rate_lacks=0)      # every hour holds all three: every hour with a price is compared, and the card says so
            for year in (2020, 2022):
                with self.assertRaises(mod.NoData) as e:
                    mod.compute(d, FD06.replace("2025", str(year)))
                self.assertIn(f"not held for every day of {year}", str(e.exception))
            rows, meta = mod.compute(d, in_2021(FD06))
            n = mod.numbers(rows)
            self.assertEqual((n["hours_compared"], n["price_below_zero_hours"], n["price_below_zero_curtailment_hours"], n["hours_with_price_not_compared"],
                              n["price_below_zero_hours_not_compared"]), (8760, BELOW_ALL, 365, 0, 0))
            why = mod.card(rows, meta, n)["why"]
            self.assertIn("Every hour of the period that holds a price is compared.", why)
            self.assertNotIn("95 percent floor", why)

    def test_the_last_twelve_whole_months(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d, first=dt.datetime(2020, 12, 1))      # thirteen months; the rate's last hour is 27 December 2021: November is the last whole month
            card = self.answer(d, LAST12)
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            n = card["numbers"]
            self.assertEqual((n["hours_period"], n["hours_compared"], n["price_below_zero_hours"], n["price_below_zero_curtailment_hours"]),
                             (8760, 8760, 365, 365))      # the mean of the two hubs is below zero in the hour from 12:00 of each of the 365 days
            self.reprinted(card)
            self.assertIn("In the twelve months from December 2020 to November 2021 CAISO's day-ahead price, the mean of SP15 and NP15, was below zero "
                          "in 365 of the hours compared", card["subtitle"])
            self.assertIn("no year was named", card["answers"])

    def test_the_do_file_keeps_the_owner_s_rules(self):
        text = mod.stata(9)
        self.assertNotIn("///", text)
        self.assertIn("capture confirm variable price_below_zero_hours", text)
        self.assertIn("destring price_below_zero_hours price_below_zero_curtailment_hours price_zero_hours price_zero_curtailment_hours, replace force", text)
        self.assertIn('display "price_below_zero_curtailment_hours=" nbc', text)
        self.assertIn("varnames(10) rowrange(11)", text)


if __name__ == "__main__":
    unittest.main()
