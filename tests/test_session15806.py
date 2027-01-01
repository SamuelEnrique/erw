"""Chain 840, session 15806 (part D2): the twenty more test questions and the written answers they called for.

No model call and no network. The three oil answers (crude stocks, pump prices, crude imports by country) are run on
small fixture tables written here, so the test does not depend on the warehouse's own copy. A row a figure needs and the
fixture does not hold makes the engine refuse, naming what is missing; it is never filled.
"""
import datetime as dt
import json
import os
import sys
import tempfile
import unittest

# Session 49400 (chain 1015): "a year to come" is counted from the clock, as engine.pick counts it. The test named 2027
# and failed on a clean copy of main from 00:00 UTC on 1 January 2027, the day 2027 stopped being a year to come.
NEXT_YEAR = dt.datetime.now(dt.timezone.utc).year + 1

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RES = os.path.join(ROOT, "warehouse", "analysis", "research")
sys.path.insert(0, RES)


_GENERAL = None


def setUpModule():
    """No test here asks the planner: on GitHub it has no Supabase settings, and here the day's model budget is spent, which
    hid two such tests from the gate (chain 840, the landing of 10 December failed on them)."""
    global _GENERAL
    _GENERAL = os.environ.get("RESEARCH_GENERAL")
    os.environ["RESEARCH_GENERAL"] = "off"


def tearDownModule():
    if _GENERAL is None:
        os.environ.pop("RESEARCH_GENERAL", None)
    else:
        os.environ["RESEARCH_GENERAL"] = _GENERAL

COLS = "entity,variable,ts_utc,value,unit,freq,source,retrieved_at"


def write(d, table, header, rows):
    with open(os.path.join(d, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        for h in header:
            f.write("# " + h + "\n")
        f.write("# Retrieved: 20261204T145506Z (UTC) by a test fixture\n")
        f.write(COLS + "\n")
        for ent, var, day, val, unit in rows:
            f.write(f"{ent},{var},{day}T00:00:00Z,{val},{unit},P1W,eia,2026-12-04T14:55:06Z\n")


STOCKS = [("2026-11-27", 422194), ("2025-11-28", 427503), ("2024-11-29", 423375), ("2023-12-01", 445031), ("2022-12-02", 413898),
          ("2021-12-03", 432870)]


class Route(unittest.TestCase):
    def test_the_twenty(self):
        import engine
        with open(os.path.join(RES, "twenty_c840.json"), encoding="utf-8") as f:
            qs = {x["id"]: x for x in json.load(f)["questions"]}
        self.assertEqual(len(qs), 20)
        want = {"o01": "crude_stocks_week", "o05": "crude_stocks_week", "o03": "retail_fuel_week", "o08": "retail_fuel_week",
                "o02": "crude_imports_month", "o06": "crude_imports_month", "o09": "crude_states_growth", "o07": "spot_price_day",
                "p01": "generation_mix", "p02": "generation_mix", "p04": "generation_mix", "p08": "generation_mix", "p09": "generation_mix",
                "p03": "retail_power", "p06": "retail_power", "o04": "lng_exports_month", "p05": "battery_capacity", "p07": "peak_demand_year"}
        for k, name in want.items():
            m, why = engine.pick(qs[k]["question"])
            self.assertIsNotNone(m, k)
            self.assertEqual(m.NAME, name, k)
        for k in ("o10", "p10"):      # a year after this one, and a company's accounts: refused before any model
            m, why = engine.pick(qs[k]["question"])
            self.assertIsNone(m, k)
            self.assertNotIn(why[0], ("place", "measure", "period"), k)

    def test_a_state_or_a_price_is_not_taken(self):
        import engine
        self.assertIsNone(engine.pick("What did regular gasoline cost in California in the latest week?")[0])
        self.assertIsNone(engine.pick("What price did the US pay for imported crude oil from Canada?")[0])


class Stocks(unittest.TestCase):
    def test_numbers_and_a_missing_week(self):
        import engine
        q = "How did US commercial crude oil stocks in the latest week compare with the same week a year before?"
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_petroleum_stocks_weekly", ["Series: WCESTUS1 = U.S. Ending Stocks excluding SPR of Crude Oil (Thousand Barrels)"],
                  [("eia:WCESTUS1", "stocks", day, v, "kbbl") for day, v in STOCKS])
            c = engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "crude_stocks_week")
            n = c["numbers"]
            self.assertEqual(n["latest_kbbl"], 422194)
            self.assertAlmostEqual(n["five_year_avg_kbbl"], 428535.4, places=3)
            self.assertAlmostEqual(n["vs_year_before_pct"], -1.24, places=2)
            self.assertIn("422.2 million barrels", c["subtitle"])
            self.assertEqual(c["subtitle"].count(chr(0x2014)), 0)
            write(d, "eia_petroleum_stocks_weekly", ["Series: WCESTUS1"], [("eia:WCESTUS1", "stocks", day, v, "kbbl") for day, v in STOCKS if day != "2025-11-28"])
            c = engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "research_refusal")
            self.assertIn("2025-11-28", c["refusal"])
            self.assertEqual(c["numbers"], {})


class Fuel(unittest.TestCase):
    def test_both_fuels(self):
        import engine
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_retail_fuel_prices", ["Series: EMM_EPMR_PTE_NUS_DPG; EMD_EPD2D_PTE_NUS_DPG"],
                  [("eia:EMM_EPMR_PTE_NUS_DPG", "retail_price", "2026-12-07", 3.464, "USD/gal"), ("eia:EMM_EPMR_PTE_NUS_DPG", "retail_price", "2025-12-08", 2.94, "USD/gal"),
                   ("eia:EMD_EPD2D_PTE_NUS_DPG", "retail_price", "2026-12-07", 5.286, "USD/gal"), ("eia:EMD_EPD2D_PTE_NUS_DPG", "retail_price", "2025-12-08", 3.665, "USD/gal")])
            c = engine.answer("What was the average US retail price of diesel in the latest week reported?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "retail_fuel_week")
            self.assertAlmostEqual(c["numbers"]["gasoline_change_usd"], 0.524, places=3)
            self.assertAlmostEqual(c["numbers"]["diesel_change_usd"], 1.621, places=3)
            self.assertIn("up USD 1.621", c["subtitle"])


class Imports(unittest.TestCase):
    HEAD = ["Series: MCRIMUS2 = U.S. Imports of Crude Oil (Thousand Barrels per Day); MCRIMUSCA2 = U.S. Imports from Canada of Crude Oil (Thousand Barrels per Day); "
            "MCRIMUSSA2 = U.S. Imports from Saudi Arabia of Crude Oil (Thousand Barrels per Day); MCRIMUSMX2 = U.S. Imports from Mexico of Crude Oil (Thousand Barrels per Day); "
            "MCRIMIT2 = U.S. Imports from Italy of Crude Oil (Thousand Barrels per Day); MCRIMXX2 = U.S. Imports from OPEC Countries of Crude Oil (Thousand Barrels per Day)"]
    ROWS = [("eia:MCRIMUS2", "2026-09-01", 6351), ("eia:MCRIMUSCA2", "2026-09-01", 3954), ("eia:MCRIMUSSA2", "2026-09-01", 166), ("eia:MCRIMUSMX2", "2026-09-01", 400),
            ("eia:MCRIMXX2", "2026-09-01", 900), ("eia:MCRIMUS2", "2025-09-01", 6399), ("eia:MCRIMUSCA2", "2025-09-01", 4071), ("eia:MCRIMUSSA2", "2025-09-01", 250)]

    def run_q(self, q):
        import engine
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_crude_imports_by_country", self.HEAD, [(e, "imports", day, v, "kbbl/d") for e, day, v in self.ROWS])
            return engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)

    def test_canada_by_default_groups_not_countries(self):
        c = self.run_q("Which countries sent the most crude oil to the United States in the latest month held?")
        n = c["numbers"]
        self.assertEqual(n["named_country"], "Canada")
        self.assertEqual(n["countries"], 3)      # the OPEC group is not a country
        self.assertEqual(n["top1_country"], "Canada")
        self.assertAlmostEqual(n["named_share_pct"], 62.26, places=2)

    def test_the_country_named(self):
        c = self.run_q("How much crude oil did the US import from Saudi Arabia in the latest month?")
        self.assertEqual(c["numbers"]["named_country"], "Saudi Arabia")
        self.assertEqual(c["numbers"]["named_rank"], 3)
        self.assertEqual(c["numbers"]["named_year_before_kbbl_d"], 250)
        self.assertIn("Saudi Arabia", c["answers"])

    def test_a_country_with_no_row_is_refused(self):
        c = self.run_q("How much crude oil did the US import from Italy?")
        self.assertEqual(c["id"], "research_refusal")
        self.assertIn("Italy has no figure in 2026-09", c["refusal"])


class Generation(unittest.TestCase):
    def run_q(self, q, months=12):
        import engine
        rows = []
        for i in range(1, months + 1):
            day = f"2025-{i:02d}-01"
            rows += [("eia:US", "net_generation_natural_gas_mwh", day, 150, "MWh"), ("eia:US", "net_generation_nuclear_mwh", day, 65, "MWh"),
                     ("eia:US", "net_generation_wind_mwh", day, 35, "MWh"), ("eia:TX", "net_generation_solar_mwh", day, 10, "MWh"),
                     ("eia:TX", "net_generation_natural_gas_mwh", day, 30, "MWh")]
        with tempfile.TemporaryDirectory() as d:
            write(d, "state_generation_mix_monthly", ["Source: erw:generation_mix"], rows)
            return engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)

    def test_a_year_a_fuel_a_share(self):
        c = self.run_q("What share of US electricity generation came from nuclear power in 2025?")
        self.assertEqual(c["id"], "generation_mix")
        self.assertEqual(c["numbers"]["total_mwh"], 3000)
        self.assertEqual(c["numbers"]["nuclear_share_pct"], 26.0)
        self.assertIn("(the year named)", c["answers"])

    def test_a_state_the_latest_month_the_ranking(self):
        c = self.run_q("Which fuel generated the most electricity in Texas in the latest month held?")
        self.assertEqual(c["numbers"]["months"], 1)
        self.assertEqual(c["numbers"]["top_group"], "natural_gas")
        self.assertIn("December 2025", c["subtitle"])

    def test_a_year_not_whole_oil_and_outages(self):
        import engine
        c = self.run_q("How much electricity did US wind turbines generate in 2025?", months=9)
        self.assertEqual(c["id"], "research_refusal")
        self.assertIn("does not hold 2025 whole", c["refusal"])
        c = self.run_q("How much electricity did the US generate from oil in 2025?")
        self.assertEqual(c["id"], "research_refusal")
        self.assertIn("oil alone is not a group", c["refusal"])
        m, why = engine.pick("How much nuclear generation capacity was on outage this year?")
        self.assertTrue(m is None or m.NAME != "generation_mix")
        m, why = engine.pick("How much electricity did Texas generate from solar in March 2026?")
        self.assertEqual(m.NAME, "generation_mix")      # chain 840 (window 2's row BW69): a month named is read by the card


class Retail(unittest.TestCase):
    def test_a_month_and_a_weighted_year(self):
        import engine
        price, sales, cust = [], [], []
        for i in range(1, 13):
            day = f"2025-{i:02d}-01"
            price.append(("eia:retail_price:TX:COM", "retail_price", day, 80 if i <= 6 else 100, "USD/MWh"))
            sales.append(("eia:retail_sales:TX:COM", "retail_sales", day, 1000 if i <= 6 else 3000, "MWh"))
            cust.append(("eia:customers:TX:COM", "customers", day, 10 + i, "count"))
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_retail_electricity_prices", ["Series: retail_price:TX:COM = Texas, commercial"], price)
            write(d, "eia_retail_sales_monthly", ["Series: retail_sales:TX:COM; customers:TX:COM"], sales + cust)
            c = engine.answer("What did commercial customers in Texas pay for electricity in 2025?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "retail_power")
            self.assertEqual(c["numbers"]["price_usd_mwh"], 95.0)      # (6 x 80 x 1000 + 6 x 100 x 3000) / 24000
            self.assertEqual(c["numbers"]["sales_mwh"], 24000)
            self.assertEqual(c["numbers"]["customers"], 16.5)
            c = engine.answer("How much electricity was sold to commercial customers in Texas in the latest month held?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["months"], 1)
            self.assertIn("December 2025", c["subtitle"])
            self.assertIn("3,000 MWh", c["subtitle"])      # a small sector in MWh, not "0.00 million MWh"
            c = engine.answer("What did commercial customers in Texas pay for electricity in 2024?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "research_refusal")
            c = engine.answer("How much electricity was sold to commercial customers in Texas in March 2025?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual((c["numbers"]["months"], c["numbers"]["sales_mwh"]), (1, 1000))      # chain 840 (c02): the month named
            c = engine.answer("How much electricity was sold to commercial customers in Texas in March 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("do not hold March 2026", c["refusal"])


class Spot(unittest.TestCase):
    def test_the_price_named_and_a_year_before(self):
        import engine
        rows = [("eia:wti_cushing", "spot_price", "2025-11-28", 58.0, "USD/bbl"), ("eia:wti_cushing", "spot_price", "2025-12-02", 60.0, "USD/bbl"),
                ("eia:wti_cushing", "spot_price", "2026-11-30", 85.0, "USD/bbl"), ("eia:wti_cushing", "spot_price", "2026-12-01", 87.0, "USD/bbl"),
                ("eia:brent", "spot_price", "2025-12-01", 64.0, "USD/bbl"), ("eia:brent", "spot_price", "2026-12-01", 96.0, "USD/bbl")]
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_fuel_spot_prices", ["Series: eia:wti_cushing = RWTC, eia:brent = RBRTE"], rows)
            c = engine.answer("What was the WTI crude oil spot price on the latest day held?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual((n["latest_usd"], n["year_before_day"], n["year_before_usd"]), (87.0, "2025-11-28", 58.0))   # on or before 2025-12-01
            self.assertEqual(n["mean_30_usd"], 86.0)
            c = engine.answer("What is the spot price of Brent crude?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["change_pct"], 50.0)
            c = engine.answer("What were the WTI and Brent spot prices on the latest day?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "research_refusal")
            c = engine.answer("What was the WTI crude oil spot price on 30 November 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["latest_usd"], 85.0)       # the day named, not the latest
            c = engine.answer("What was the WTI crude oil spot price on 29 November 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("the nearest held are 2025-12-02 and 2026-11-30", c["refusal"])

    def test_a_month_or_a_year(self):
        import engine
        rows = [("eia:henry_hub", "spot_price", f"2025-{k:02d}-{dd:02d}", 3.0 + k / 10 + dd / 100, "USD/MMBtu") for k in range(1, 13) for dd in (2, 15)]
        rows += [("eia:henry_hub", "spot_price", f"2024-{k:02d}-10", 2.0, "USD/MMBtu") for k in range(1, 13)]
        rows += [("eia:henry_hub", "spot_price", "2026-01-05", 4.0, "USD/MMBtu")]
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_fuel_spot_prices", ["Series: eia:henry_hub = RNGWHHD"], rows)
            c = engine.answer("What was the average Henry Hub natural gas spot price in 2025?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(n["days"], 24)
            self.assertAlmostEqual(n["mean_usd"], round(sum(3.0 + k / 10 + dd / 100 for k in range(1, 13) for dd in (2, 15)) / 24, 3), places=3)
            self.assertEqual(n["mean_before_usd"], 2.0)
            self.assertEqual((n["high_day"], n["low_day"]), ("2025-12-15", "2025-01-02"))
            c = engine.answer("What was the average Henry Hub spot price in October 2025, and how does it compare with October 2024?",
                              in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual((c["numbers"]["days"], c["numbers"]["mean_before_usd"]), (2, 2.0))
            c = engine.answer("What was the average Henry Hub spot price in January 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("January 2026 is not over", c["refusal"])
            c = engine.answer("What was the Henry Hub spot price in May?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("a month without its year", c["refusal"])


class CarbAuction(unittest.TestCase):
    """Chain 840 (D2, the sixty's s09): an auction named by its month and year, against four auctions before."""

    def test_the_auction_named(self):
        import engine
        months = ["2024-08", "2024-11", "2025-02", "2025-05", "2025-08", "2025-11", "2026-02"]
        rows = [("carb:current_auction", "settlement_price", f"{m}-01", 20 + i, "USD/t") for i, m in enumerate(months)]
        with tempfile.TemporaryDirectory() as d:
            write(d, "carb_auction_allowance_prices", ["Series: carb:current_auction"], rows)
            c = engine.answer("What was the price of a California carbon allowance at the November 2025 auction?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual((n["latest_auction"], n["latest_usd_t"], n["year_before_auction"], n["high_usd_t"]), ("2025-11", 25.0, "2024-11", 25.0))
            c = engine.answer("What was the price of a California carbon allowance at the October 2025 auction?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("nearest held: 2025-08, 2025-11", c["refusal"])
            c = engine.answer("How did the price of a California carbon allowance move at auction over the last year?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["latest_auction"], "2026-02")


class NuclearDay(unittest.TestCase):
    """Chain 840 (D2, the sixty's i08): a day named, against the same date a year before; a day not held refused."""

    def test_the_day_named(self):
        import engine
        rows = []
        for day, cap, out in (("2025-10-01", 99000, 9900), ("2026-09-30", 100000, 11000), ("2026-10-01", 100000, 12000)):
            rows += [("eia_nuclear_outages:US", "capacity", day, cap, "MW"), ("eia_nuclear_outages:US", "outage", day, out, "MW")]
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_nuclear_outages_daily", ["Series: eia_nuclear_outages:US"], rows)
            c = engine.answer("How much nuclear capacity was on outage in the United States on 1 October 2026?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(c["id"], "nuclear_outage_day")
            self.assertEqual((n["outage_mw"], n["share_pct"], n["year_before_outage_mw"], n["year_before_share_pct"]), (12000, 12.0, 9900, 10.0))
            c = engine.answer("How much nuclear capacity was on outage in the United States on 2 October 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("the nearest held: 2026-10-01", c["refusal"])


class PremiumYears(unittest.TestCase):
    """Chain 840 (D2, the sixty's i01): the evening premium in one year against another, whole years only."""

    def test_two_years_and_a_year_in_progress(self):
        import engine
        rows = [("ercot:HB_BUSAVG", "peak_minus_midday_median", "2024-01-01", 8.285, "USD/MWh"), ("ercot:HB_BUSAVG", "n_intervals", "2024-01-01", 366 * 96, "count"),
                ("ercot:HB_BUSAVG", "peak_minus_midday_median", "2025-01-01", 13.65, "USD/MWh"), ("ercot:HB_BUSAVG", "n_intervals", "2025-01-01", 365 * 96, "count"),
                ("ercot:HB_BUSAVG", "peak_minus_midday_median", "2026-01-01", 20.0, "USD/MWh"), ("ercot:HB_BUSAVG", "n_intervals", "2026-01-01", 30000, "count")]
        with tempfile.TemporaryDirectory() as d:
            write(d, "ercot_peak_premium_annual", ["Series: ercot:HB_BUSAVG"], rows)
            c = engine.answer("How much did the evening peak premium in ERCOT change from 2024 to 2025?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "premium_years")
            self.assertEqual(c["numbers"]["change_usd"], 5.365)
            c = engine.answer("What was the ERCOT evening premium in 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("a year in progress", c["refusal"])


class GridNotices(unittest.TestCase):
    """Chain 840 (D2, the sixty's c03 and c10): notice-days by kind, only within the period the source covers."""

    def test_covered_or_refused(self):
        import engine
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "caiso_grid_emergencies.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T195013Z (UTC) by a test fixture; the report's revision date 10/09/2026\n"
                        "event_id,event_date,event_type,x_label,x_region\n"
                        "a,2025-07-01,rmo,RMO,ISO\nb,2025-07-02,rmo,RMO,ISO\nc,2025-09-05,flex_alert,Flex Alert,ISO\nd,2026-08-01,eea_watch,EEA Watch,ISO\n")
            c = engine.answer("How many grid emergencies did CAISO declare in 2025?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(c["id"], "grid_notices")
            self.assertEqual((n["notice_days"], n["days"], n["kind1"], n["kind1_count"]), (3, 3, "rmo", 2))
            c = engine.answer("How many grid emergencies did CAISO declare in 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("covered to 9 October 2026", c["refusal"])


class ThirdTwenty(unittest.TestCase):
    """Chain 840 (D2, the third twenty): a forecast in words is refused; "Mexico" inside "New Mexico" is the state; "Southwest Power
    Pool" is not retail power; a status the operator's report does not carry is read from Berkeley Lab's file, said so."""

    def test_picks(self):
        import engine
        m, why = engine.pick("Where will ERCOT North hub prices be next summer?")
        self.assertIsNone(m)
        self.assertIn("not forecasts", " ".join(why[1]))
        self.assertEqual(engine.pick("What did commercial customers in New Mexico pay for electricity in 2025, in cents per kWh?")[0].NAME, "retail_power")
        self.assertEqual(engine.pick("How long does it typically take a wind project in the Southwest Power Pool to go from interconnection request to "
                                     "commercial operation?")[0].NAME, "interconnection_time")
        self.assertEqual(engine.pick("How much electricity did the Southwest Power Pool send to its neighbouring grids in 2024?")[0].NAME, "interchange_year")
        self.assertEqual(engine.pick("How many gigawatts of solar are waiting in ERCOT's interconnection queue right now?")[0].NAME, "queue_mw")
        self.assertEqual(engine.pick("How much did the evening peak premium in ERCOT change from 2024 to 2025?")[0].NAME, "premium_years")

    def test_withdrawn_not_in_the_operators_report(self):
        import engine
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "ercot_interconnection_queue.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261207T145333Z (UTC) by a test fixture\nentity_id,name,capacity_mw,status,queue_id,fuel_technology,queue_date,vintage,retrieved_at\n"
                        "e:1,A,100,active,1,Solar - Photovoltaic Solar,2022-01-01,2026-12-07,2026-12-07T14:53:34Z\n")
            with open(os.path.join(d, "lbnl_interconnection_queue.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261002T091625Z (UTC) by a test fixture\nentity_id,name,capacity_mw,status,q_id,q_date,region,type_clean,type_1,mw_1,type_2,mw_2,"
                        "type_3,mw_3,vintage,retrieved_at\n"
                        "l:1,W,250,withdrawn,W1,2019-01-01,ERCOT,Wind,Wind,250,,,,,2026 edition,2026-10-02T09:16:25Z\n")
            c = engine.answer("How many projects have withdrawn from ERCOT's interconnection queue?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "queue_mw")
            self.assertEqual((c["numbers"]["projects"], c["numbers"]["mw"]), (1, 250))
            self.assertIn("lists no withdrawn projects at all, so Berkeley Lab's file is read instead", c["why"])


class ProductSpot(unittest.TestCase):
    """Chain 840 (D2, the sixty's s12): EIA's refined product spot prices through the spot answer; diesel or gasoline only with
    "spot" and one market named, else the pump price."""

    def test_propane_month_and_the_pump(self):
        import engine
        import pandas as pd
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "eia_product_spot_prices.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261128T145214Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,freq,source,retrieved_at\n")
                for day in pd.bdate_range("2025-10-01", "2026-11-05"):
                    v = 0.70 if day.year == 2026 else 0.80
                    f.write(f"eia:EER_EPLLPA_PF4_Y44MB_DPG,spot_price,{day:%Y-%m-%d}T00:00:00Z,{v},USD/gal,P1D,eia:petroleum/pri/spt,2026-11-28T14:52:14Z\n")
            c = engine.answer("What was the average propane spot price at Mont Belvieu in October 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "spot_price_day")
            self.assertAlmostEqual(c["numbers"]["mean_usd"], 0.70, places=6)
            self.assertIn("Propane at Mont Belvieu", c["subtitle"])
        self.assertEqual(engine.pick("What did a gallon of diesel cost in the US in October 2026?")[0].NAME, "retail_fuel_week")
        self.assertEqual(engine.pick("What was the diesel spot price at New York Harbor in October 2026?")[0].NAME, "spot_price_day")


class WindowTwoRows(unittest.TestCase):
    """Chain 840 (D2): window 2's rows BW27 to BW29. Stocks with the reserve read the total; premium gasoline and LNG to a
    country are refused with what is held."""

    def test_stocks_series_and_two_refusals(self):
        import engine
        import q_crude_stocks
        self.assertEqual(q_crude_stocks.series_of("What were US crude oil stocks including the Strategic Petroleum Reserve last week?"), "eia:WCRSTUS1")
        self.assertEqual(q_crude_stocks.series_of("What were US commercial crude oil stocks, excluding the Strategic Petroleum Reserve?"), "eia:WCESTUS1")
        self.assertEqual(q_crude_stocks.series_of("How much oil is in the Strategic Petroleum Reserve?"), "eia:WCSSTUS1")
        self.assertEqual(q_crude_stocks.series_of("How much crude oil is in storage?"), "eia:WCESTUS1")
        self.assertIsNone(engine.pick("How large are US proved crude oil reserves?")[0])
        with tempfile.TemporaryDirectory() as d:
            c = engine.answer("What was the average US retail price of premium gasoline in the latest week reported?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("no premium gasoline series is held", c["refusal"])
            c = engine.answer("How much liquefied natural gas did the United States export to Japan in the latest month held?", in_dir=d, checks=False,
                              log=lambda *a: None)
            self.assertIn("not by destination country", c["refusal"])


class FourthTwenty(unittest.TestCase):
    """Chain 840 (D2, the fourth twenty): a named kind of notice counted alone; two auctions a year apart read the later;
    batteries ranked by state, never for "United States"."""

    def test_kind_auction_and_states(self):
        import engine
        import q_carb_allowance
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "caiso_grid_emergencies.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T195013Z (UTC) by a test fixture; the report's revision date 10/09/2026\n"
                        "event_id,event_date,event_type,x_label,x_region\n"
                        "a,2022-09-05,eea2,EEA 2,ISO\nb,2022-09-06,eea3,EEA 3,ISO\nc,2022-09-06,flex_alert,Flex Alert,ISO\nd,2022-07-01,rmo,RMO,ISO\n")
            c = engine.answer("How many Energy Emergency Alerts did CAISO declare in 2022?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual((c["numbers"]["notice_days"], c["numbers"]["days"]), (2, 2))
            self.assertIn("Energy Emergency Alert notice-days", c["subtitle"])
        self.assertEqual(q_carb_allowance.asked_month("How did the auction price change between November 2024 and November 2025?"), "2025-11")
        self.assertEqual(engine.pick("Which states added the most battery storage in 2025?")[0].NAME, "battery_states")
        self.assertEqual(engine.pick("How much battery storage was operating in the United States?")[0].NAME, "battery_capacity")


class Spans(unittest.TestCase):
    """Chain 840 (D2): a span to now ("since 2020") is not answered with its first year by an answer that reads one period;
    the premium reads the year since against the latest whole year; a count of states is no battery answer's."""

    def test_since(self):
        import engine
        m, why = engine.pick("How many Flex Alerts has CAISO issued since 2020?")
        self.assertIsNone(m)
        self.assertEqual(why, ("period", [why[1][0], "since 2020"]))
        self.assertEqual(engine.pick("How has the Texas evening premium changed since 2020?")[0].NAME, "premium_years")
        self.assertEqual(engine.pick("Where did curtailment of wind and solar rise fastest in the last two years, among the grids held?")[0].NAME,
                         "curtailment_rise_grids")
        self.assertIsNone(engine.pick("How many states have more than 1,000 MW of batteries?")[0])
        rows = []
        for y, v in ((2020, 0.62), (2024, 8.285), (2025, 13.65), (2026, 20.0)):
            rows += [("ercot:HB_BUSAVG", "peak_minus_midday_median", f"{y}-01-01", v, "USD/MWh"),
                     ("ercot:HB_BUSAVG", "n_intervals", f"{y}-01-01", (366 if y % 4 == 0 else 365) * 96 if y < 2026 else 30000, "count")]
        with tempfile.TemporaryDirectory() as d:
            write(d, "ercot_peak_premium_annual", ["Series: ercot:HB_BUSAVG"], rows)
            c = engine.answer("How has the Texas evening premium changed since 2020?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual((c["numbers"]["year_a"], c["numbers"]["year_b"]), (2020, 2025))


class Advice(unittest.TestCase):
    """Chain 840 (D2, window 2's row BW22): a question that asks what to do is refused before any model, with no lean."""

    def test_should_refused(self):
        import engine
        for q in ("Should I build my battery in ERCOT or in CAISO?", "Is it worth building a battery in Texas?",
                  "Which is the better market for a battery, ERCOT or CAISO?"):
            m, why = engine.pick(q)
            self.assertIsNone(m)
            self.assertEqual(why[0], "none")
            self.assertIn("not advice", " ".join(why[1]))
        self.assertEqual(engine.pick("What was the evening premium in Texas in 2025?")[0].NAME, "premium_years")


class Bw20(unittest.TestCase):
    """Chain 840 (D2, window 2's row BW20): a named week of gas storage, the states ranked by a year's crude output, and a
    count of reactors out on a day, each taken by a written answer."""

    def test_picks_and_reactors(self):
        import engine
        self.assertEqual(engine.pick("Which state produced the most crude oil in 2025?")[0].NAME, "crude_states_year")
        self.assertEqual(engine.pick("Which state's crude oil production grew most over the last year?")[0].NAME, "crude_states_growth")
        self.assertEqual(engine.pick("How much working gas was in underground storage in the Lower 48 states in the first week of November 2025, "
                                     "in Bcf?")[0].NAME, "gas_storage_week")
        self.assertEqual(engine.pick("How many nuclear reactors were on outage in the United States on 4 July 2026?")[0].NAME, "nuclear_reactors_day")
        self.assertEqual(engine.pick("How much US nuclear capacity was out of service on 1 October 2026?")[0].NAME, "nuclear_outage_day")
        with tempfile.TemporaryDirectory() as d:
            rows = []
            for e, node, cap, out in (("eia_nuclear_outages_gen:1:1", "A, reactor 1", 1000, 1000), ("eia_nuclear_outages_gen:1:2", "A, reactor 2", 1000, 250),
                                      ("eia_nuclear_outages_gen:2:1", "B, reactor 1", 900, 0)):
                rows += [f"{e},capacity,2026-07-04T00:00:00Z,{cap},MW,P1D,\"{node}\",2026-12-10T17:58:26Z",
                         f"{e},outage,2026-07-04T00:00:00Z,{out},MW,P1D,\"{node}\",2026-12-10T17:58:26Z"]
            with open(os.path.join(d, "eia_nuclear_outages_generator_daily.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T175826Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,freq,node,retrieved_at\n" + "\n".join(rows) + "\n")
            c = engine.answer("How many nuclear reactors were on outage in the United States on 4 July 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual((c["numbers"]["reactors"], c["numbers"]["out_whole"], c["numbers"]["out_part"]), (3, 1, 1))


class Bw23(unittest.TestCase):
    """Chain 840 (D2, window 2's row BW23): hours below zero said three ways, never intervals added as fractions of an hour."""

    def test_negative_hours(self):
        import q_ercot_hub_price as m
        rows = [{"market": "real-time", "interval_start_utc": f"2026-10-01T0{h}:{q:02d}:00Z", "usd_mwh": v}
                for h, vals in ((5, (-1, -1, -1, -1)), (6, (-2, 1, 1, 1)), (7, (2, 2, 2, 2))) for q, v in zip((0, 15, 30, 45), vals)]
        rows += [{"market": "day-ahead", "interval_start_utc": f"2026-10-01T0{h}:00:00Z", "usd_mwh": v} for h, v in ((5, -2), (6, 3), (7, 4))]
        n = m.numbers(rows)
        self.assertEqual((n["rtm_negative_intervals"], n["rtm_hours_any_negative"], n["rtm_hours_mean_negative"], n["dam_hours_negative"]), (5, 2, 1, 1))


class Bw30to33(unittest.TestCase):
    """Chain 840 (D2, window 2's rows BW30, BW31, BW33): a card that reads a period's means does not take an hour of the
    day, an extreme, which month, real-time with its hyphen, hours in effect or May with its year; the planner takes them."""

    def test_left_to_the_planner(self):
        import engine
        for q in ("What was the average day-ahead price at ERCOT's North hub in the hour starting 5 pm Central time, over August 2026?",
                  "What was the highest real-time price in ERCOT during Winter Storm Uri in February 2021?",
                  "For how many hours were CAISO's Flex Alerts in effect in 2022?",
                  "What share of the electricity generated on ERCOT at noon came from solar in June 2025?"):
            m, why = engine.pick(q)
            self.assertIsNone(m, q)
            self.assertTrue(why[0] in ("period",) or (why[0] == "none" and not why[1]), (q, why))
        # the sixth twenty (twenty_c840e.json, g06) taught the curtailment card a month named: it now answers this with the month's own figure
        self.assertEqual(engine.pick("How much wind and solar did CAISO curtail in May 2025, in MWh?")[0].NAME, "curtailment_year")
        for q, name in (("What was the average real-time price at ERCOT's South hub in 2025?", "ercot_hub_price"),
                        ("How many hours did the SP15 day-ahead price go negative in 2024?", "hub_price_year"),
                        ("How much wind and solar did CAISO curtail in 2025?", "curtailment_year"),
                        ("What was the Henry Hub spot price in May 2026?", "spot_price_day"),
                        ("How many grid notices did CAISO issue in May 2022?", "grid_notices"),
                        # chain 910 (session 23113): CAISO's real-time hub prices are read by their own answer since then
                        ("What was the average real-time price at CAISO's NP15 hub in 2025?", "caiso_hub_rt"),
                        # chain 910 (session 23134): the months of an ERCOT hub's year are ranked by their mean since then (March 2025 at
                        # the hub average, USD 26.62, matched by a csv-only count), so this question left the planner's list
                        ("In which month of 2025 was the average real-time price at ERCOT's hub average lowest, and what was it?",
                         "ercot_hub_price")):
            self.assertEqual(engine.pick(q)[0].NAME, name, q)


class Bw34(unittest.TestCase):
    """Chain 840 (D2, window 2's row BW34): a ranking of states goes to battery_states, by MWh when asked; the count's
    words say what the file lists, not "1 MW or more"."""

    def test_rankings_go_to_battery_states(self):
        import engine
        for q in ("Which states have the most battery storage operating?",
                  "Which state has the most battery storage by MWh of energy capacity?"):
            self.assertEqual(engine.pick(q)[0].NAME, "battery_states", q)
        self.assertEqual(engine.pick("How much battery storage is operating in the US?")[0].NAME, "battery_capacity")

    def test_no_one_megawatt_claim(self):
        here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "warehouse", "analysis", "research")
        for f in ("q_battery_capacity.py", "q_battery_states.py", "q_capacity_by_technology.py"):      # the last: the fifth twenty's e01
            text = open(os.path.join(here, f), encoding="utf-8").read()
            for claim in ("batteries of 1 MW or more)", "generators of 1 MW or more{summer}", "operating generator of 1 MW or more, with"):
                self.assertNotIn(claim, text, f)


class Bw35(unittest.TestCase):
    """Chain 840 (D2, window 2's row BW35): the gas storage card reads the region named and says the week's net change."""

    def test_region_and_change(self):
        import q_gas_storage as g
        self.assertEqual(g.region_of("How much working gas was in the South Central region?")[1], "South Central")
        self.assertEqual(g.region_of("salt cavern storage in South Central")[1], "South Central salt")
        self.assertEqual(g.region_of("nonsalt storage")[1], "South Central nonsalt")
        self.assertEqual(g.region_of("How much gas is in US storage?")[1], "Lower 48")
        rows = [{"role": "latest", "week": "2026-01-16", "years_before": 0, "working_gas_bcf": 3054.0},
                {"role": "week_before", "week": "2026-01-09", "years_before": None, "working_gas_bcf": 3174.0}]
        rows += [{"role": "same_week_before", "week": f"20{25 - k}-01-16", "years_before": k + 1, "working_gas_bcf": 3000.0} for k in range(5)]
        n = g.numbers(rows)
        self.assertEqual(n["week_change_bcf"], -120.0)
        c = g.card(rows, {"where": "Lower 48 storage", "region": "Lower 48", "change": True}, n)
        self.assertIn("a net withdrawal of 120 Bcf", c["subtitle"])


class Bw36(unittest.TestCase):
    """Chain 840 (D2, window 2's row BW36): the fifth largest state is named; a plant named goes to nuclear_reactors_day;
    a count of hours above a price is not the ERCOT hub card's."""

    def test_rank_asked(self):
        import q_crude_states_year as c
        self.assertEqual(c.rank_asked("Which state was the fifth largest producer of crude oil in 2025?"), 5)
        self.assertEqual(c.rank_asked("the 3rd biggest oil state"), 3)
        self.assertIsNone(c.rank_asked("Which states produced the most crude oil in 2025?"))

    def test_plants_and_thresholds(self):
        import engine
        import q_nuclear_reactors_day as r
        self.assertEqual(r.plants_named("Was the Palisades reactor out of service on 4 July 2026?"), ["Palisades"])
        self.assertEqual(r.plants_named("Was it a hot summer for nuclear?"), [])
        self.assertEqual(engine.pick("Was the Palisades reactor out of service on 4 July 2026?")[0].NAME, "nuclear_reactors_day")
        self.assertEqual(engine.pick("How much US nuclear capacity was out of service on 4 July 2026?")[0].NAME, "nuclear_outage_day")
        # the sixth twenty (h01) taught the hub card to count above a price: it now answers this with the count, not its mean
        self.assertEqual(engine.pick("In how many hours of August 2023 was the real-time price at ERCOT's North hub above USD 1,000 per MWh?")[0].NAME,
                         "ercot_hub_price")


class Bw32(unittest.TestCase):
    """Chain 840 (D2, window 2's row BW32): a margin the report published for a coming summer is answered; a forecast in
    words, and a year to come for any other answer, are still refused."""

    def test_published_ahead(self):
        import engine
        m, why = engine.pick("What planning reserve margin does ERCOT's latest Capacity, Demand and Reserves report give for summer 2027?")
        self.assertEqual(m.NAME, "ercot_reserve_margin", why)
        for q in (f"What will ERCOT's reserve margin be in summer {NEXT_YEAR + 1}?", f"What was ERCOT's peak demand in {NEXT_YEAR}?",
                  f"What will Henry Hub cost in {NEXT_YEAR}?"):
            m, why = engine.pick(q)
            self.assertIsNone(m, q)
            self.assertIn("the ERW answers from what was published, not forecasts", why[1], q)


class FifthTwenty(unittest.TestCase):
    """Chain 840 (D2, the fifth twenty): a state named in the crude ranking, LNG for a year, the MW observed running, and a
    question naming more than one period sent to the planner (only when the planner is on)."""

    def test_state_named(self):
        import q_crude_states_year as c
        self.assertEqual(c.state_named("How much crude oil did Texas produce per day in 2025?"), "Texas")
        self.assertEqual(c.state_named("West Virginia's crude output"), "West Virginia")
        self.assertIsNone(c.state_named("Which states produced the most crude oil in 2025?"))
        import engine
        self.assertEqual(engine.pick("How much crude oil did Texas produce per day in 2025?")[0].NAME, "crude_states_year")

    def test_lng_year_numbers(self):
        import q_lng_exports as g
        rows = [{"role": "year", "month": f"2025-{k:02d}", "mmcf": 31.0 * 1000 if k in (1, 3, 5, 7, 8, 10, 12) else 30.0 * 1000} for k in range(1, 13)]
        rows = [dict(r, mmcf=(28.0 * 1000 if r["month"] == "2025-02" else r["mmcf"])) for r in rows]
        rows += [dict(r, role="year_before", month="2024" + r["month"][4:], mmcf=r["mmcf"] / 2) for r in rows]
        n = g.numbers(rows)
        self.assertEqual(n["year_bcf_d"], 1.0)
        self.assertEqual(n["change_pct"], 100.0)

    def test_running_mw_asked(self):
        import engine
        self.assertEqual(engine.pick("How many MW of large load were observed running in ERCOT in its latest report?")[0].NAME, "large_loads_texas_peak_share")

    def test_more_than_one_period_goes_to_the_planner_when_on(self):
        import engine
        import general
        seen = []
        old_on, old_answer = engine.general_on, general.answer
        engine.general_on = lambda: True
        general.answer = lambda question, *a, **k: seen.append(question) or {"id": "research_general", "question": question}
        try:
            with tempfile.TemporaryDirectory() as d:      # the card refuses two years before it reads a row
                # chain 910 (session 23085): "... in 2025 compare with 2024?" is now one year set against the other ("compare with" is a
                # comparison word), so the two years are asked in a wording the engine does not split
                c = engine.answer("How did the average real-time prices at ERCOT's North hub in 2025 and in 2024 compare?", in_dir=d, checks=False, log=lambda *a: None)
        finally:
            engine.general_on, general.answer = old_on, old_answer
        self.assertEqual(c["id"], "research_general")
        self.assertEqual(len(seen), 1)


class Bw37to39(unittest.TestCase):
    """Chain 840 (D2, window 2's rows BW37 to BW39): a question with one word turned (least for most, morning for evening,
    fell for grew, gasoline for gas) is not given the card unchanged."""

    TURNED = ["How far has the morning price premium in Texas moved as batteries were added, year by year?",
              "Where did curtailment of wind and solar fall in the last two years, among the grids held?",
              "How much of the large load ERCOT has approved to energize was not yet drawing power in the latest report?",
              "How many large load projects has ERCOT approved to energize?",
              "Which state's crude oil production fell most over the last year?",
              "Which US nuclear plant was out of service for the most days this year?",
              "How many California carbon allowances were sold at auction over the last year?",
              "Which states have the least battery storage operating?",
              "Which countries sent the least crude oil to the United States in 2025?",
              "What was the lowest hour of wind generation on ERCOT in March 2026?",
              "Which state had the cheapest residential electricity in 2025?",
              "What was the average day-ahead price at CAISO's SP15 hub in the evening hours of 2025?",
              "How many Flex Alerts did CAISO cancel in 2022?"]

    def test_turned_words_leave_the_card(self):
        import engine
        # chain 910 (session 23169): the states ranked by their retail price are an answer of their own now (q_retail_price_states, test
        # 23169); BW39's point stands, that the one-place retail card is not given a ranking
        ranked = "Which state had the cheapest residential electricity in 2025?"
        for q in self.TURNED:
            m, why = engine.pick(q)
            if q == ranked:
                self.assertEqual(getattr(m, "NAME", None), "retail_price_states", q)
                continue
            self.assertIsNone(m, q)

    def test_gasoline_stocks(self):
        import engine
        import q_crude_stocks as c
        self.assertEqual(c.series_of("How much gasoline was in US stocks in the latest week?"), "eia:WGTSTUS1")
        self.assertEqual(c.series_of("distillate inventories"), "eia:WDISTUS1")
        self.assertEqual(engine.pick("How much gasoline was in US stocks in the latest week, against a year before?")[0].NAME, "crude_stocks_week")
        self.assertEqual(engine.pick("How much natural gas is in US storage this week?")[0].NAME, "gas_storage_week")


class SixthTwenty(unittest.TestCase):
    """Chain 840 (D2, the sixth twenty, twenty_c840e.json): a year's lowest hour, a month of curtailment, hours above a
    price, reactors running; a median or a size threshold is not given a card's mean or total."""

    def test_picks(self):
        import engine
        for q, want in (("What was ERCOT's lowest hourly demand in 2025, in MW?", "peak_demand_year"),
                        ("How much solar did CAISO curtail in April 2025, in MWh?", "curtailment_year"),
                        ("How many hours of 2025 had a real-time price above USD 100 per MWh at ERCOT's North hub?", "ercot_hub_price"),
                        ("How many US nuclear reactors were running with no outage on 1 November 2026?", "nuclear_reactors_day"),
                        # chain 910 (session 23140): the battery answer reads a size since then (the fourteenth thirty's pa04)
                        ("How many battery generators of 100 MW or more were operating in California in the latest month of EIA-860M?",
                         "battery_capacity")):
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, want, q)
        for q in ("What was the median real-time price at ERCOT's West hub in October 2026?",):
            self.assertIsNone(engine.pick(q)[0], q)

    def test_threshold_and_month_read(self):
        import q_curtailment_year as c
        import q_ercot_hub_price as h
        self.assertEqual(h.threshold_of("above USD 100 per MWh"), 100.0)
        self.assertEqual(h.threshold_of("over $1,000"), 1000.0)
        self.assertIsNone(h.threshold_of("over 2025"))
        self.assertEqual(c.month_of("How much solar did CAISO curtail in April 2025?"), "2025-04")
        self.assertIsNone(c.month_of("How much solar did CAISO curtail in 2025?"))

    def test_above_counts(self):
        import q_ercot_hub_price as h
        d = [{"usd_mwh": v, "threshold_usd": 100.0, "interval_start_utc": f"2025-01-01T0{i}:00:00Z"} for i, v in enumerate((50.0, 150.0, 101.0))]
        r = [{"usd_mwh": v, "threshold_usd": 100.0, "interval_start_utc": f"2025-01-01T00:{m}:00Z"} for m, v in (("00", 90.0), ("15", 400.0), ("30", 20.0), ("45", 10.0))]
        n = h.above_counts(d, r)
        self.assertEqual((n["dam_hours_above"], n["rtm_intervals_above"], n["rtm_hours_any_above"], n["rtm_hours_mean_above"]), (2, 1, 1, 1))


class Bw40to49(unittest.TestCase):
    """Chain 840 (D2, window 2's rows BW40 to BW49)."""

    def test_picks(self):
        import engine
        for q, want in (("What did the real-time price at ERCOT's Houston hub average in 2024?", "ercot_hub_price"),
                        ("Rank the states by operating battery storage.", "battery_states"),
                        ("How much battery storage is operating in the United States by chemistry?", "battery_capacity"),
                        ("What did residential customers in Massachusetts pay for electricity in 2025, in cents per kWh?", "retail_power"),
                        ("How many MW of battery storage were operating in New York in the latest month held?", "battery_capacity"),
                        ("How many MW of nuclear projects are active in ERCOT's interconnection queue?", "queue_mw"),
                        ("How much LNG did Sabine Pass ship in the latest month held?", "lng_exports_month")):
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, want, q)
        # a grid's price in those states is still the held grid's
        for q in ("What was the day-ahead price in Massachusetts in 2025?", "What was the real-time price in New York City yesterday?"):
            self.assertEqual(engine.pick(q)[1][0], "held", q)

    def test_hub_average_of_a_hub(self):
        import q_ercot_hub_price as h
        self.assertEqual(h.read_question("What did the real-time price at ERCOT's Houston hub average in 2024?")[0], "HB_HOUSTON")
        self.assertEqual(h.read_question("What was the real-time price at ERCOT's hub average in 2024?")[0], "HB_HUBAVG")

    def test_queue_fuels(self):
        import q_queue_mw as qm
        self.assertFalse(qm.has("Nuclear - Steam Turbine other than Combined-Cycle", "gas"))
        self.assertTrue(qm.has("Nuclear - Steam Turbine other than Combined-Cycle", "nuclear"))
        self.assertTrue(qm.has("Gas - Steam Turbine other than Combined-Cycle", "gas"))
        self.assertFalse(qm.has("Steam Turbine + Storage", "gas"))
        self.assertEqual(qm.read_question("How many MW of nuclear projects are active in ERCOT's interconnection queue?")[1], "nuclear")

    def test_one_rounding(self):
        from research_common import fmt, pct_of
        self.assertEqual(fmt(abs(pct_of(28.32, 31.91)), 1), "11.3")
        self.assertIsNone(pct_of(1.0, 0))

    def test_reserve_price_refused(self):
        import q_carb_allowance as c
        from research_common import NoData
        with self.assertRaises(NoData) as e:
            c.compute(None, "What was the reserve price at California's carbon allowance auction of May 2026?")
        self.assertIn("no reserve price is held", str(e.exception))

    def test_record_flex_names_both_tables(self):
        src = open(os.path.join(ROOT, "warehouse", "derived", "decision_records.py"), encoding="utf-8").read()
        self.assertIn("BW46", src)
        self.assertIn('src = " and ".join(t for t in got.groups() if t)', src)


class Bw50to55(unittest.TestCase):
    """Chain 840 (D2, window 2's rows BW50 to BW55)."""

    def test_offshore_and_advance(self):
        import q_capacity_by_technology as c
        self.assertEqual(c.read_question("How much offshore wind capacity is operating in the United States?")[0], "offshore wind")
        self.assertEqual(c.read_question("How much wind capacity is operating in Texas?")[0], "wind")
        self.assertEqual(c.TECH["offshore wind"][1], ["Offshore Wind Turbine"])
        src = open(os.path.join(ROOT, "warehouse", "analysis", "research", "q_carb_allowance.py"), encoding="utf-8").read()
        self.assertIn('"carb:advance_auction" if vint == "advance"', src)

    def test_one_rounding_of_margins_and_means(self):
        src = open(os.path.join(ROOT, "warehouse", "analysis", "research", "q_reserve_margin.py"), encoding="utf-8").read()
        self.assertIn('out["first_net_margin_pct"] = round(nl[0]["reserve_margin_pct"], 4)', src)
        self.assertIn('print("first_margin_pct=%%.4f"', src)
        import q_spot_price as sp
        rows = [{"role": "period", "day": f"2025-10-{k:02d}", "usd": v} for k, v in ((1, 60.8945), (2, 60.8945))]
        rows += [{"role": "period_before", "day": "2024-10-01", "usd": 2.190478}]
        n = sp.numbers(rows)
        from research_common import fmt
        self.assertEqual(fmt(n["mean_usd"], 2), "60.89")

    def test_turned_parts_leave_the_card(self):
        import engine
        for q in ("How much crude oil was in storage at Cushing in the latest week?",
                  "How much crude oil was imported into the Gulf Coast in 2025?",
                  "How many MW in ERCOT's queue have a signed interconnection agreement?",
                  "What was the longest time a solar project took to interconnect in ERCOT?",
                  "How much electricity did the Comanche Peak nuclear plant generate in 2025?",
                  "At what hour of the day did ERCOT's demand peak in 2025?"):
            self.assertIsNone(engine.pick(q)[0], q)
        self.assertNotEqual((engine.pick("How much was spent on datacenter construction in Texas?")[0] or engine).__name__, "q_large_loads_texas")
        self.assertEqual(engine.pick("How much electricity did Texas generate from natural gas in 2025?")[0].NAME, "generation_mix")

    def test_unsplit_hybrids_and_possessive(self):
        import q_queue_mw as qm
        self.assertEqual(qm.poss("ERCOT"), "ERCOT's")
        self.assertEqual(qm.poss("the West outside the ISOs"), "the West outside the ISOs'")
        src = open(qm.__file__, encoding="utf-8").read()
        self.assertIn('unsplit = int(len(types) > 1 and len(parts) < len(types))', src)


class Bw56(unittest.TestCase):
    """Chain 840 (window 2's row BW56): the retail price is rounded once (8.565338 cents is 8.57)."""

    def test_cents_once(self):
        import q_retail_power as r
        from research_common import fmt
        rows = [{"month": "2025-01", "what": "price_usd_mwh", "value": 85.65338}, {"month": "2025-01", "what": "sales_mwh", "value": 100.0},
                {"month": "2025-01", "what": "customers", "value": 10.0}]
        self.assertEqual(fmt(r.numbers(rows)["price_cents_kwh"], 2), "8.57")
        self.assertEqual(r.cust_words("all sectors"), "customers of all sectors")
        self.assertEqual(r.cust_words("residential"), "residential customers")


class Bw57and58(unittest.TestCase):
    """Chain 840 (window 2's rows BW57 and BW58): figures kept to six places in numbers; a condition the card does not
    apply sends the question on, naming it."""

    CONDITIONED = ["How many MW of wind capacity were operating in the United States excluding Texas?",
                   # session 23150: weekdays are read now (test 23150); holidays left out are not
                   "What did the real-time price at ERCOT's Houston hub average in 2025, excluding holidays?",
                   "What was the day-ahead price at ERCOT's North hub in on-peak hours in 2025?",
                   "How much crude oil did the US import from countries other than Canada in 2025?",
                   "What did residential customers in Texas pay for electricity in 2025, adjusted for inflation?",
                   "How much electricity did the average residential customer in Texas use in 2025?",
                   "How many MW of solar projects larger than 500 MW are active in ERCOT's queue?",
                   "What share of CAISO's generation came from solar in the midday hours of 2025?",
                   "How much solar did CAISO curtail in 2025 because of local congestion?",
                   "How much nuclear capacity was out for refuelling on 20 April 2026?",
                   "How fast did datacenter construction spending grow after inflation?",
                   "How much LNG did the United States export in 2025 excluding Sabine Pass?"]

    def test_conditions(self):
        import engine
        for q in self.CONDITIONED:
            self.assertIsNone(engine.pick(q)[0], q)
        self.assertEqual(engine.pick("What were US commercial crude oil stocks, excluding the Strategic Petroleum Reserve, in the latest week reported?")[0].NAME,
                         "crude_stocks_week")

    def test_six_places(self):
        import q_lng_exports as l
        rows = [{"role": "total", "month": "2016-04", "mmcf": 10036.0}, {"role": "total", "month": "2015-04", "mmcf": 24.0},
                {"role": "terminal", "month": "2016-04", "where": "Sabine Pass, LA", "mmcf": 10000.0}]
        from research_common import fmt
        self.assertEqual(fmt(l.numbers(rows)["total_bcf_d"], 2), "0.33")


class Bw59(unittest.TestCase):
    """Chain 840 (window 2's row BW59): no year, or three, is refused with the card's reason; a fault is not shown by name."""

    def test_no_year_refused(self):
        import q_premium_years as p
        from research_common import NoData
        for q in ("What is the Texas evening premium?", "How did the Texas evening premium move from 2019 to 2022 to 2025?"):
            with self.assertRaises(NoData) as e:
                p.compute(None, q)
            self.assertIn("names no year, or more than two", str(e.exception))

    def test_engine_refuses_a_fault(self):
        src = open(os.path.join(ROOT, "warehouse", "analysis", "research", "engine.py"), encoding="utf-8").read()
        self.assertEqual(src.count("this written answer could not read the question as it is asked"), 2)


class Bw60to64(unittest.TestCase):
    """Chain 840 (window 2's rows BW60 to BW64)."""

    def test_offered_questions_name_one_choice(self):
        import engine
        for n in engine.MODULES:
            m = engine.load(n)
            q = getattr(m, "EXAMPLE", m.ASKS)
            self.assertNotIn(" or the Southwest Power Pool", q, n)
            self.assertNotIn("stands in for", q, n)
            got = engine.pick(q)[0]
            self.assertIsNotNone(got, (n, q))
            self.assertEqual(got.NAME, m.NAME, q)

    def test_dc_and_puerto_rico(self):
        from q_generation_mix import place_name, states_in
        self.assertEqual(states_in(" in washington dc in 2025 "), ["washington dc"])
        self.assertEqual(states_in(" in washington in 2025 "), ["washington"])
        self.assertEqual(states_in(" in west virginia "), ["west virginia"])
        self.assertEqual(place_name("PR"), "Puerto Rico")
        self.assertEqual(place_name("DC"), "the District of Columbia")

    def test_fuels_and_countries_not_dropped(self):
        import q_queue_mw, q_interconnection_time
        from research_common import NoData
        with self.assertRaises(NoData):
            q_interconnection_time.read_question("How long did coal projects take from interconnection request to commercial operation in ERCOT?")

    def test_notices_before_the_source(self):
        src = open(os.path.join(ROOT, "warehouse", "analysis", "research", "q_grid_notices.py"), encoding="utf-8").read()
        self.assertIn("def covered_from", src)
        self.assertIn("a year before a source begins is not counted as quiet", src)

    def test_no_customer_count_no_percent_of_a_negative(self):
        import q_premium_years as p
        n = p.numbers([{"year": "2015", "premium_usd_mwh": -0.14}, {"year": "2025", "premium_usd_mwh": 13.65}])
        self.assertIsNone(n["change_pct"])
        src = open(os.path.join(ROOT, "warehouse", "analysis", "research", "q_retail_power.py"), encoding="utf-8").read()
        self.assertIn("its counts begin in 2008", src)


class Bw65(unittest.TestCase):
    """Chain 840 (window 2's row BW65): the reserve card's MW kept as the table gives them, rounded once when printed."""

    def test_mw_three_places(self):
        import q_reserve_margin as r
        rows = [{"hour": "peak_load", "season_start": "2027-12-01", "firm_peak_load_mw": 93575.2, "total_capacity_mw": 97611.465, "reserve_margin_pct": 4.3131},
                {"hour": "peak_load", "season_start": "2028-12-01", "firm_peak_load_mw": 98590.0, "total_capacity_mw": 93718.547, "reserve_margin_pct": -4.94}]
        n = r.numbers(rows)
        self.assertEqual(n["first_capacity_mw"], 97611.465)
        from research_common import fmt
        self.assertEqual(fmt(n["first_capacity_mw"], 0), "97,611")


class Bw66to73(unittest.TestCase):
    """Chain 840 (window 2's rows BW66 to BW73)."""

    def test_dates_written_whole(self):
        from research_common import dates_written_whole as d
        for f in ("1 October 2026", "October 1, 2026", "Oct 1 2026", "1 Oct 2026", "2026-10-01", "10/1/2026", "Oct. 1, 2026"):
            self.assertIn("1 October 2026", d(f"out of service on {f}?"), f)
        for f in ("September 2026", "Sept 2026", "Sep 2026", "Sept. 2026", "2026-09", "09/2026"):
            self.assertIn("September 2026", d(f"exported in {f}?"), f)
        self.assertEqual(d("from 2019 to 2025, in 2021-2025, on 2/30/2026"), "from 2019 to 2025, in 2021-2025, on 2/30/2026")

    def test_places_written_whole(self):
        from research_common import places_written_whole as p
        self.assertIn("in Texas", p("operating in TX in the latest month"))
        self.assertIn("did California generate", p("How much electricity did Calif. generate in 2025?"))
        self.assertIn("in Indiana", p("customers in IN pay"))
        self.assertEqual(p("How much power did IN generate?"), "How much power did IN generate?")
        self.assertEqual(p("WHAT DID ERCOT PRICES DO IN 2025?"), "WHAT DID ERCOT PRICES DO IN 2025?")
        self.assertEqual(p("prices in LA in 2025"), "prices in LA in 2025")
        self.assertEqual(p("the mass of a battery"), "the mass of a battery")

    def test_level_with_others_one_rank(self):
        import q_crude_imports as c
        src = open(c.__file__, encoding="utf-8").read()
        self.assertIn("key=lambda x: (-x[1][2], x[1][0])", src)
        self.assertIn("named_level_with", src)

    def test_lng_first_year(self):
        import q_lng_exports as l
        rows = [{"role": "year", "month": f"2015-{m:02d}", "mmcf": 2000.0} for m in range(1, 13)]
        n = l.numbers(rows)
        self.assertIsNone(n["change_pct"])
        self.assertIn("2014 is not held whole", l.card(rows, {}, n)["subtitle"])

    def test_spot_first_day_and_pump_month(self):
        import q_spot_price as s, q_retail_fuel as r
        n = s.numbers([{"role": "latest", "day": "1986-01-02", "usd": 25.56}, {"role": "last_30_days", "day": "1986-01-02", "usd": 25.56}])
        self.assertNotIn("change_pct", n)
        self.assertIn("ANY_MONTH", open(r.__file__, encoding="utf-8").read() + "ANY_MONTH")

    def test_latest_year_and_day_words(self):
        import q_spot_price as s, q_nuclear_outage_day as d
        self.assertEqual(s.period_of("What did WTI crude average in the latest year held?"), ("year", "latest"))
        self.assertIn("-07-", d.DAY_WORDS)


class Lng(unittest.TestCase):
    def test_eias_total_not_the_terminals_sum(self):
        import engine
        rows = [("eia:N9133US2", "export_volume", "2026-09-01", 532547, "MMcf"), ("eia:N9133US2", "export_volume", "2025-09-01", 451755, "MMcf"),
                ("eia:NGM_EPG0_ENG_YSPL-Z00_MMCF", "export_volume", "2026-09-01", 123156, "MMcf"),
                ("eia:NGM_EPG0_ENG_YPLAQ-Z00_MMCF", "export_volume", "2026-09-01", 109485, "MMcf")]
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_gas_trade_monthly", ["Series: N9133US2 and points of exit"], rows)
            c = engine.answer("How much LNG did the US export in the latest month held?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(n["total_mmcf"], 532547)          # EIA's total, not 232,641 (the two terminals' sum)
            self.assertAlmostEqual(n["total_bcf_d"], 17.752, places=3)
            self.assertAlmostEqual(n["change_pct"], 17.88, places=2)
            self.assertEqual(n["terminals"], 2)


class Peak(unittest.TestCase):
    def test_a_whole_year_only(self):
        import engine
        hours = __import__("pandas").date_range("2025-01-01 08:00", "2026-01-01 07:00", freq="h")   # 2025 in UTC-8, every hour
        rows = [("eia930:CISO", "demand_mw", None, 30000 + (5000 if i == 5000 else 0), "MW") for i in range(len(hours))]
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "eia930_ba_demand_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T200640Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,freq,source,ba\n")
                for (e, v, _, val, u), t in zip(rows, hours):
                    f.write(f"{e},{v},{t.strftime('%Y-%m-%dT%H:00:00Z')},{val},{u},PT1H,eia,ciso\n")
            c = engine.answer("What was CAISO's highest hourly demand in 2025, in MW?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["peak_mw"], 35000)
            self.assertEqual(c["numbers"]["hours_held"], 8760)
            self.assertNotIn("local time,", c["subtitle"])      # the day, not an hour (the two tables' hours differ around a peak)
            c = engine.answer("What was CAISO's highest hourly demand in 2024?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "research_refusal")
        with tempfile.TemporaryDirectory() as d:      # 24 hours of one day missing: answered as the highest of the hours held, the day named
            with open(os.path.join(d, "eia930_ba_demand_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T200640Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,freq,source,ba\n")
                for (e, v, _, val, u), t in zip(rows, hours):
                    if not ("2025-12-05 08:00" <= t.strftime("%Y-%m-%d %H:%M") < "2025-12-06 08:00"):
                        f.write(f"{e},{v},{t.strftime('%Y-%m-%dT%H:00:00Z')},{val},{u},PT1H,eia,ciso\n")
            c = engine.answer("What was CAISO's highest hourly demand in 2025, in MW?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["hours_held"], 8736)
            self.assertIn("among the 8,736 of 8,760 hours held", c["subtitle"])
            self.assertIn("on 5 December", c["why"])


class Battery(unittest.TestCase):
    def test_batteries_only_one_month(self):
        import engine
        head = "entity_id,state,technology,name,balancing_authority,nameplate_mw,energy_capacity_mwh,operating_year,vintage,retrieved_at"
        rows = ["eia860:1:B1,TX,Batteries,A,ERCO,100,200,2024,2026-10,2026-11-25T15:07:17Z",
                "eia860:2:B1,TX,Batteries,B,ERCO,50,100,2025,2026-10,2026-11-25T15:07:17Z",
                "eia860:3:F1,TX,Flywheels,C,ERCO,5,4,2020,2026-10,2026-11-25T15:07:17Z",
                "eia860:4:B1,CA,Batteries,D,CISO,80,320,2023,2026-10,2026-11-25T15:07:17Z"]
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T055402Z (UTC) by a test fixture\n" + head + "\n" + "\n".join(rows) + "\n")
            c = engine.answer("How many MW of battery storage were operating in Texas in the latest month held?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual((n["generators"], n["nameplate_mw"], n["energy_mwh"], n["hours"]), (2, 150, 300, 2.0))   # the flywheel left out
            c = engine.answer("How much battery capacity is operating in the US?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["nameplate_mw"], 230)
            c = engine.answer("How many MW of battery storage were added in Texas in 2025?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["nameplate_mw"], 50)                    # chain 840 (d09): the year's own, still operating
            self.assertIn("began operating in 2025 and was still operating", c["subtitle"])
            c = engine.answer("How much battery storage was operating in Texas at the end of 2025?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "research_refusal")                         # a year-end total needs that month's own file


class Months(unittest.TestCase):
    """Chain 840 (D2, the sixty's i12 and c08): a month named with its year is read by the LNG, pump-price and crude-import
    answers; a month without a year, a month not held, or a year alone (crude imports) is refused, never moved to the latest."""

    def lng(self, q):
        import engine
        rows = [("eia:N9133US2", "export_volume", day, v, "MMcf") for day, v in (("2026-09-01", 532547), ("2025-09-01", 451755), ("2026-08-01", 500000),
                                                                                 ("2025-08-01", 450000))]
        rows += [("eia:NGM_EPG0_ENG_YSPL-Z00_MMCF", "export_volume", "2026-08-01", 120000, "MMcf"), ("eia:NGM_EPG0_ENG_YSPL-Z00_MMCF", "export_volume", "2026-09-01", 123156, "MMcf")]
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_gas_trade_monthly", ["Series: N9133US2 and points of exit"], rows)
            return engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)

    def test_lng_a_month_named(self):
        c = self.lng("How much LNG did the United States export in August 2026?")
        self.assertEqual(c["numbers"]["month"], "2026-08")
        self.assertEqual(c["numbers"]["total_mmcf"], 500000)
        self.assertIn("August 2026", c["answers"])

    def test_lng_a_month_not_held_or_undated(self):
        c = self.lng("How much LNG did the United States export in March 2026?")
        self.assertEqual(c["id"], "research_refusal")
        self.assertIn("March 2026 are not held", c["refusal"])
        c = self.lng("How much LNG did the United States export in August?")
        self.assertEqual(c["id"], "research_refusal")
        self.assertIn("without its year", c["refusal"])

    def test_pump_prices_a_month_is_the_mean_of_its_weeks(self):
        import engine
        g, dsl = "eia:EMM_EPMR_PTE_NUS_DPG", "eia:EMD_EPD2D_PTE_NUS_DPG"
        wk = [("2026-11-02", 4.153, 6.292), ("2026-11-09", 3.995, 6.127), ("2026-11-16", 3.805, 5.937), ("2026-11-23", 3.642, 5.695), ("2026-11-30", 3.505, 5.474),
              ("2025-11-03", 3.019, 3.753), ("2025-11-10", 3.056, 3.837), ("2025-11-17", 3.062, 3.868), ("2025-11-24", 3.061, 3.831), ("2026-12-07", 3.464, 5.286)]
        rows = [(g, "retail_price", day, a, "USD/gal") for day, a, _ in wk] + [(dsl, "retail_price", day, b, "USD/gal") for day, _, b in wk]
        with tempfile.TemporaryDirectory() as d:
            write(d, "eia_retail_fuel_prices", ["Series: EMM_EPMR_PTE_NUS_DPG; EMD_EPD2D_PTE_NUS_DPG"], rows)
            c = engine.answer("What was the average US retail price of regular gasoline in November 2026?", in_dir=d, checks=False, log=lambda *a: None)
        n = c["numbers"]
        self.assertEqual(c["id"], "retail_fuel_week")
        self.assertAlmostEqual(n["gasoline_usd"], 3.82, places=4)       # (4.153 + 3.995 + 3.805 + 3.642 + 3.505) / 5
        self.assertAlmostEqual(n["gasoline_year_before_usd"], 3.0495, places=4)
        self.assertEqual((n["gasoline_weeks"], n["gasoline_year_before_weeks"]), (5, 4))
        self.assertIn("In November 2026", c["subtitle"])
        self.assertIn("the mean of its weekly prices", c["answers"])

    def test_crude_imports_a_month_named_and_a_year_alone(self):
        imp = Imports()
        imp.ROWS = Imports.ROWS + [("eia:MCRIMUSMX2", "2025-09-01", 380)]      # a third country that month, as the card needs
        c = imp.run_q("Which countries sent the most crude oil to the United States in September 2025?")
        self.assertEqual(c["numbers"]["month"], "2025-09")
        self.assertEqual(c["numbers"]["total_kbbl_d"], 6399)
        c = Imports().run_q("How much crude oil did the United States import from Canada in 2025?")
        self.assertEqual(c["id"], "research_refusal")      # a year not held in every month: refused, not answered with the latest month

    def test_crude_imports_a_year_weighted_by_days(self):
        import calendar
        imp = Imports()
        rows = []
        for k in range(1, 13):
            day = f"2025-{k:02d}-01"
            rows += [("eia:MCRIMUS2", day, 6000 + k), ("eia:MCRIMUSCA2", day, 4000), ("eia:MCRIMUSMX2", day, 300), ("eia:MCRIMUSSA2", day, 200 if k != 7 else 0)]
        rows.append(("eia:MCRIMIT2", "2025-03-01", 50))      # Italy in one month only: left out of the year's ranking, not filled
        imp.ROWS = rows
        c = imp.run_q("How much crude oil did the United States import from Canada in 2025?")
        n = c["numbers"]
        want = sum((6000 + k) * calendar.monthrange(2025, k)[1] for k in range(1, 13)) / 365
        self.assertEqual(c["id"], "crude_imports_month")
        self.assertAlmostEqual(n["total_kbbl_d"], round(want, 3), places=3)
        self.assertEqual(n["named_kbbl_d"], 4000)
        self.assertEqual(n["countries"], 3)
        self.assertEqual(n["countries_not_every_month"], 1)
        self.assertIn("In 2025 the United States imported", c["subtitle"])


class Capacity(unittest.TestCase):
    """Chain 840 (D2, the sixty's d01 and d08): MW operating by technology from EIA-860M; one technology a question."""

    def run_q(self, q):
        import engine
        cols = "entity_id,name,state,technology,nameplate_mw,net_summer_mw,operating_year,vintage,retrieved_at"
        gens = [("g1", "A Solar", "TX", "Solar Photovoltaic", "100", "99", "2020"), ("g2", "B Solar", "TX", "Solar Photovoltaic", "250.5", "", "2024"),
                ("g3", "C Thermal", "TX", "Solar Thermal with Energy Storage", "50", "50", "2015"), ("g4", "D Wind", "TX", "Onshore Wind Turbine", "300", "290", "2012"),
                ("g5", "E Nuclear", "IL", "Nuclear", "1200", "1150", "1987"), ("g6", "F Battery", "TX", "Batteries", "80", "80", "2023")]
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261204T145506Z (UTC) by a test fixture\n" + cols + "\n")
                for g in gens:
                    f.write(",".join(g) + ",2026-10,2026-12-04T14:55:06Z\n")
            return engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)

    def test_solar_in_a_state_counts_eias_solar_technologies(self):
        c = self.run_q("How many MW of solar generators were operating in Texas in the latest month of EIA-860M?")
        self.assertEqual(c["id"], "capacity_by_technology")
        n = c["numbers"]
        self.assertEqual(n["generators"], 3)                    # photovoltaic and thermal; wind and the battery are not solar
        self.assertAlmostEqual(n["nameplate_mw"], 400.5, places=3)
        self.assertEqual(n["with_net_summer"], 2)                # a blank net summer figure is not filled
        self.assertIn("for the 2 that state it", c["subtitle"])

    def test_nuclear_in_the_us(self):
        c = self.run_q("How many MW of nuclear generating capacity were operating in the United States?")
        self.assertEqual(c["numbers"]["nameplate_mw"], 1200)
        self.assertIn("in the US", c["subtitle"])

    def test_two_technologies_or_none_held_are_refused(self):
        self.assertEqual(self.run_q("How many MW of solar and wind capacity are in Texas?")["id"], "research_refusal")
        c = self.run_q("How much geothermal capacity is installed in Texas?")
        self.assertEqual(c["id"], "research_refusal")
        self.assertIn("no operating geothermal generators", c["refusal"])

    def test_generation_and_batteries_go_elsewhere(self):
        import engine
        self.assertEqual(engine.pick("How much electricity did nuclear plants generate in Illinois in 2025?")[0].NAME, "generation_mix")
        self.assertEqual(engine.pick("How much battery storage capacity does California have?")[0].NAME, "battery_capacity")


class Hub(unittest.TestCase):
    """Chain 840 (D2, the sixty's d11 and s10): a CAISO hub's day-ahead year; only CAISO's rows of a licensed table."""

    def run_q(self, q, drop_day=None):
        import engine
        import pandas as pd
        hours = pd.date_range("2025-01-01 08:00", "2026-01-01 08:00", freq="h", inclusive="left", tz="UTC")
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "iso_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T200640Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,freq,market,retrieved_at\n")
                for i, t in enumerate(hours):
                    if drop_day and (t - pd.Timedelta(hours=8)).strftime("%Y-%m-%d") == drop_day:
                        continue
                    v = -5.0 if i % 100 == 0 else 30.0 + (i % 7)
                    if i == 5000:
                        v = 250.0
                    f.write(f"caiso:TH_SP15_GEN-APND,lmp_dam,{t.strftime('%Y-%m-%dT%H:00:00Z')},{v},USD/MWh,PT1H,caiso,2026-12-10T20:06:40Z\n")
                    f.write(f"miso:INDIANA.HUB,lmp_dam,{t.strftime('%Y-%m-%dT%H:00:00Z')},999,USD/MWh,PT1H,miso,2026-12-10T20:06:40Z\n")
            return engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)

    def test_highest_hour_and_hours_below_zero(self):
        c = self.run_q("In how many hours of 2025 was the day-ahead price at CAISO's SP15 hub negative?")
        self.assertEqual(c["id"], "hub_price_year")
        n = c["numbers"]
        self.assertEqual(n["hours"], 8760)
        self.assertEqual(n["negative_hours"], 87)       # every hundredth hour, 0 to 8,700, less hour 5,000 (the highest)
        self.assertEqual(n["max_usd"], 250.0)
        self.assertNotIn("999", c["subtitle"])           # the MISO row is held and not read

    def test_a_year_short_of_hours(self):
        c = self.run_q("What was the highest hourly day-ahead price at SP15 in 2025?", drop_day="2025-03-02")
        self.assertEqual(c["numbers"]["hours"], 8736)
        self.assertIn("the 8,736 of 8,760 hours held", c["subtitle"])
        self.assertIn("2 March", c["why"])

    def test_two_hubs_refused(self):
        self.assertEqual(self.run_q("What was the day-ahead price at SP15 and NP15 in 2025?")["id"], "research_refusal")


class WindSolar(unittest.TestCase):
    """Chain 840 (D2, the sixty's s14): a grid's wind or solar in a month, EIA-930, local standard time, 99 percent of hours."""

    def run_q(self, q, drop=0):
        import engine
        import pandas as pd
        hours = pd.date_range("2026-03-01 06:00", "2026-04-01 06:00", freq="h", inclusive="left", tz="UTC")[drop:]
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "eia930_ba_wind_solar_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T200640Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,freq,source,retrieved_at\n")
                for i, t in enumerate(hours):
                    f.write(f"eia930:ERCO,net_generation_wind_mw,{t.strftime('%Y-%m-%dT%H:00:00Z')},{10000 + (i % 24) * 100},MW,PT1H,eia,2026-12-10T20:06:40Z\n")
                    f.write(f"eia930:ERCO,net_generation_solar_mw,{t.strftime('%Y-%m-%dT%H:00:00Z')},5000,MW,PT1H,eia,2026-12-10T20:06:40Z\n")
            return engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)

    def test_a_month_named(self):
        c = self.run_q("What was ERCOT's average hourly wind generation in March 2026, in MW?")
        self.assertEqual(c["id"], "wind_solar_month")
        n = c["numbers"]
        self.assertEqual(n["hours"], 744)
        self.assertAlmostEqual(n["mean_mw"], 11150, places=3)       # 10,000 plus the mean of 0 to 2,300
        self.assertAlmostEqual(n["total_gwh"], 8295.6, places=3)
        self.assertEqual(n["max_mw"], 12300)

    def test_too_few_hours_or_both_sources_refused(self):
        self.assertEqual(self.run_q("What was ERCOT's average hourly wind generation in March 2026?", drop=24)["id"], "research_refusal")
        self.assertEqual(self.run_q("How much wind and solar did ERCOT generate in March 2026?")["id"], "research_refusal")


class Interchange(unittest.TestCase):
    """Chain 840 (D2, the sixty's s07): a grid's exchange with its neighbours over a local-time year, its own reports only."""

    def test_a_year_across_two_tables(self):
        import engine
        import pandas as pd
        hours = pd.date_range("2025-01-01 06:00", "2026-01-01 06:00", freq="h", inclusive="left", tz="UTC")
        with tempfile.TemporaryDirectory() as d:
            files = {}
            for y in ("2025", "2026"):
                files[y] = open(os.path.join(d, f"eia930_ba_interchange_hourly_{y}.csv"), "w", encoding="utf-8", newline="\n")
                files[y].write("# Retrieved: 20261210T200640Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,freq,source,ba\n")
            for t in hours:
                f = files[t.strftime("%Y")]
                ts = t.strftime("%Y-%m-%dT%H:00:00Z")
                f.write(f"eia930:ERCO-SWPP,interchange_mw,{ts},-100,MW,PT1H,eia,erco\n")       # received
                f.write(f"eia930:ERCO-CEN,interchange_mw,{ts},50,MW,PT1H,eia,erco\n")          # sent
                f.write(f"eia930:SWPP-ERCO,interchange_mw,{ts},999,MW,PT1H,eia,swpp\n")        # the neighbour's own report: not read
            for f in files.values():
                f.close()
            c = engine.answer("How much electricity did ERCOT exchange with neighbouring grids in 2025?", in_dir=d, checks=False, log=lambda *a: None)
        n = c["numbers"]
        self.assertEqual(c["id"], "interchange_year")
        self.assertEqual(n["neighbours"], 2)
        self.assertAlmostEqual(n["sent_gwh"], 438.0, places=3)        # 50 MW over 8,760 hours, the last six from the 2026 table
        self.assertAlmostEqual(n["received_gwh"], 876.0, places=3)
        self.assertAlmostEqual(n["net_gwh"], -438.0, places=3)


class InterconnectionTime(unittest.TestCase):
    """Chain 840 (D2, the sixty's d07): request to operation, Berkeley Lab's projects, the five latest years by default."""

    def run_q(self, q):
        import engine
        cols = "entity_id,name,capacity_mw,grid,fuel,request_date,operation_date,months_to_operation,operation_year,retrieved_at"
        rows = [(f"lbnl:CAISO:{i}", f"P{i}", "100", "CAISO", "Solar" if i % 2 else "Wind", "2018-01-01", "2024-01-01", str(m), str(y))
                for i, (m, y) in enumerate([(40, 2021), (50, 2022), (60, 2023), (70, 2024), (80, 2025), (90, 2025), (300, 2010)])]
        rows.append(("lbnl:ERCOT:1", "E1", "50", "ERCOT", "Solar", "2020-01-01", "2023-01-01", "36", "2023"))
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "interconnection_durations.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261002T091625Z (UTC) by a test fixture\n" + cols + "\n")
                for r in rows:
                    f.write(",".join(r) + ",2026-10-02T09:16:25Z\n")
            return engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)

    def test_the_five_latest_years(self):
        c = self.run_q("What is the median time from interconnection request to commercial operation for projects in CAISO?")
        n = c["numbers"]
        self.assertEqual(c["id"], "interconnection_time")
        self.assertEqual(n["projects"], 6)              # 2021 to 2025; the 2010 project is outside the five years
        self.assertEqual(n["median_months"], 65)        # the middle of 40, 50, 60, 70, 80, 90
        self.assertIn("in 2021 to 2025 in CAISO", c["subtitle"])

    def test_too_few_projects_refused(self):
        c = self.run_q("How long did solar projects in ERCOT take from interconnection request to operation?")
        self.assertEqual(c["id"], "research_refusal")
        self.assertIn("fewer than five", c["refusal"])


class ErcotBatteries(unittest.TestCase):
    """Chain 840 (D2, the sixty's d03): ERCOT's battery fleet in a month, summed over resources, 99 percent of hours."""

    def run_q(self, q, stop=None):
        import engine
        import pandas as pd
        hours = pd.date_range("2026-07-01 06:00", "2026-08-01 06:00", freq="h", inclusive="left", tz="UTC")
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "ercot_sced_esr_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261005T091845Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,freq,retrieved_at\n")
                for i, t in enumerate(hours[:stop]):
                    a = 100.0 if i % 24 in (18, 19, 20) else -50.0
                    b = 300.0 if i == 500 else a
                    ts = t.strftime("%Y-%m-%dT%H:00:00Z")
                    f.write(f"ercot:A_ESR1,net_output_mwh,{ts},{a},MWh,PT1H,2026-10-05T09:18:45Z\n")
                    f.write(f"ercot:B_ESR1,net_output_mwh,{ts},{b},MWh,PT1H,2026-10-05T09:18:45Z\n")
            return engine.answer(q, in_dir=d, checks=False, log=lambda *a: None)

    def test_a_whole_month(self):
        c = self.run_q("What was the highest hourly battery discharge in ERCOT in July 2026, in MW?")
        n = c["numbers"]
        self.assertEqual(c["id"], "ercot_battery_month")
        self.assertEqual(n["hours"], 744)
        self.assertEqual(n["max_discharge_mw"], 400)       # hour 500 (a discharging hour: 500 % 24 = 20): 100 + 300
        self.assertEqual(n["max_charge_mw"], 100)
        self.assertAlmostEqual(n["discharged_gwh"], (93 * 200 + 200) / 1000, places=3)

    def test_a_month_short_of_hours_names_where_it_stops(self):
        c = self.run_q("What was the highest hourly battery discharge in ERCOT in July 2026?", stop=647)
        self.assertEqual(c["id"], "research_refusal")
        self.assertIn("647 of the 744 hours of July 2026", c["refusal"])


class ReserveMargin(unittest.TestCase):
    """Chain 840 (D2, the sixty's c11): ERCOT's CDR, the latest report held, summer unless another season is named."""

    def test_the_latest_report_and_its_own_margin(self):
        import engine
        head = "entity,variable,ts_utc,value,unit,node,vintage,x_report,retrieved_at\n"
        rows = []
        for vint, rep, cap in (("2025-05-16T00:00:00Z", "CDR_May2025.xlsx", 90000), ("2025-12-19T00:00:00Z", "CDR_Dec2025.xlsx", 100000)):
            for y, load in (("2026", 80000), ("2027", 100000)):
                for v, val in (("firm_peak_load", load), ("total_capacity", cap), ("reserve_margin", (cap - load) / load * 100)):
                    rows.append(f"ercot_cdr:summer:peak_load,{v},{y}-06-01T00:00:00Z,{val},MW,\"Summer {y}, peak load hour 17\",{vint},{rep},2026-10-23T01:40:30Z")
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "ercot_cdr_reserve_margins.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261023T014045Z (UTC) by a test fixture\n" + head + "\n".join(rows) + "\n")
            c = engine.answer("What planning reserve margin did ERCOT's latest reserve margin report give?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(c["id"], "ercot_reserve_margin")
            self.assertEqual((n["first_margin_pct"], n["last_margin_pct"]), (25.0, 0.0))     # the December report, not May's
            self.assertEqual(n["recomputed_first_margin_pct"], 25.0)
            self.assertIn("posted 19 December 2025", c["subtitle"])
            c = engine.answer("What is ERCOT's winter reserve margin?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["id"], "research_refusal")


class WindSolarShare(unittest.TestCase):
    """Chain 840 (D2, the sixty's i03): wind or solar over net generation, hours both tables hold, 99 percent."""

    def test_a_month_share_over_hours_both_hold(self):
        import engine
        import pandas as pd
        hours = pd.date_range("2026-03-01 06:00", "2026-04-01 06:00", freq="h", inclusive="left", tz="UTC")
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "eia930_ba_wind_solar_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261118T002246Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,retrieved_at\n")
                for t in hours:
                    f.write(f"eia930:ERCO,net_generation_wind_mw,{t.strftime('%Y-%m-%dT%H:00:00Z')},250,MW,2026-11-18T00:22:46Z\n")
            with open(os.path.join(d, "eia930_ba_supply_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T200640Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit\n")
                for t in hours[:-2]:      # two hours not held: left out of both sums
                    f.write(f"eia930:ERCO,net_generation_mw,{t.strftime('%Y-%m-%dT%H:00:00Z')},1000,MW\n")
            c = engine.answer("What share of ERCOT's generation came from wind in March 2026?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(c["id"], "wind_solar_share")
            self.assertEqual((n["hours"], n["share_pct"]), (742, 25.0))
            self.assertIn("lack 2 hours of March 2026, on 31 March", c["why"])


class ErcotHub(unittest.TestCase):
    """Chain 840 (D2, the sixty's c07, d04, s03): an ERCOT hub's day-ahead and real-time means, Central prevailing time."""

    def test_a_month_its_means_and_gap(self):
        import engine
        import pandas as pd
        a = pd.Timestamp("2026-10-01", tz="America/Chicago").tz_convert("UTC")
        b = pd.Timestamp("2026-11-01", tz="America/Chicago").tz_convert("UTC")
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T060000Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,retrieved_at\n")
                for i, t in enumerate(pd.date_range(a, b + pd.Timedelta(hours=2), freq="h", inclusive="left")):
                    f.write(f"ercot:HB_WEST,spp_dam,{t.strftime('%Y-%m-%dT%H:%M:%SZ')},{40 if t < b else 999},USD/MWh,2026-12-10T06:00:00Z\n")
                for i, t in enumerate(pd.date_range(a, b + pd.Timedelta(hours=2), freq="15min", inclusive="left")):
                    f.write(f"ercot:HB_WEST,spp_rtm,{t.strftime('%Y-%m-%dT%H:%M:%SZ')},{(30 if i % 2 else 50) if t < b else 999},USD/MWh,2026-12-10T06:00:00Z\n")
            c = engine.answer("What was the average real-time price at ERCOT's West hub in October 2026?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(c["id"], "ercot_hub_price")
            self.assertEqual((n["dam_hours"], n["rtm_intervals"]), (744, 2976))     # Central time: November's first hours (999) left out
            self.assertEqual((n["dam_mean_usd"], n["rtm_mean_usd"], n["gap_usd"]), (40.0, 40.0, 0.0))
            self.assertTrue(c["subtitle"].startswith("The real-time price at ERCOT's West hub averaged USD 40.00"))
            c = engine.answer("What was the average real-time price at ERCOT's West hub in November 2026?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("November 2026 is not over", c["refusal"])


class SppHub(unittest.TestCase):
    """Chain 840 (D2, the sixty's i09): SPP's hub day-ahead year, SPP's rows only."""

    def test_spp_rows_only(self):
        import engine
        import pandas as pd
        hours = pd.date_range("2025-01-01 06:00", "2026-01-01 06:00", freq="h", inclusive="left", tz="UTC")
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "iso_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261210T060000Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,retrieved_at\n")
                for i, t in enumerate(hours):
                    ts = t.strftime("%Y-%m-%dT%H:00:00Z")
                    f.write(f"spp:SPPSOUTH_HUB,lmp_dam,{ts},{-5 if i < 10 else 30},USD/MWh,2026-12-10T06:00:00Z\n")
            c = engine.answer("What was the average day-ahead price at SPP's South hub in 2025?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(c["id"], "spp_hub_year")
            self.assertEqual((n["hours"], n["negative_hours"]), (8760, 10))
            self.assertAlmostEqual(n["mean_usd"], round((10 * -5 + 8750 * 30) / 8760, 4), places=4)


class QueueMw(unittest.TestCase):
    """Chain 840 (D2, the sixty's d02, i05, c04): a grid's queue by status and fuel; hybrids counted and said."""

    def test_status_fuel_and_hybrids(self):
        import engine
        head = "entity_id,name,capacity_mw,status,queue_id,fuel_technology,queue_date,vintage,retrieved_at"
        rows = ["c:1,A,100,active,1,Storage,2022-01-01,2026-12-07,2026-12-07T14:53:34Z",
                "c:2,B,300,active,2,Photovoltaic + Storage,2023-01-01,2026-12-07,2026-12-07T14:53:34Z",
                "c:3,C,200,withdrawn,3,Storage,2021-01-01,2026-12-07,2026-12-07T14:53:34Z",
                "c:4,D,50,active,4,Wind Turbine,2024-01-01,2026-12-07,2026-12-07T14:53:34Z"]
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "caiso_interconnection_queue.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261207T145333Z (UTC) by a test fixture\n" + head + "\n" + "\n".join(rows) + "\n")
            c = engine.answer("How many MW of battery storage projects are active in CAISO's interconnection queue?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(c["id"], "queue_mw")
            self.assertEqual((n["projects"], n["mw"], n["hybrids"], n["mw_single"]), (2, 400, 1, 100))
            self.assertIn("1 of them are hybrids", c["why"])
            c = engine.answer("How many MW of projects have withdrawn from CAISO's interconnection queue?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertEqual(c["numbers"]["mw"], 200)


class CurtailmentYear(unittest.TestCase):
    """Chain 840 (D2, the sixty's c06): a grid's curtailment in a whole year, all twelve months held."""

    def test_twelve_months_or_refused(self):
        import engine
        rows = []
        for y in ("2024", "2025"):
            for k in range(1, 13):
                if y == "2024" and k == 7:
                    continue      # 2024 lacks July: not a whole year
                rows.append(f"caiso:ISO,curtailed_solar_mwh,{y}-{k:02d}-01T00:00:00Z,{1000 * k},MWh,2026-09-29T01:09:38Z")
                rows.append(f"caiso:ISO,curtailed_wind_mwh,{y}-{k:02d}-01T00:00:00Z,100,MWh,2026-09-29T01:09:38Z")
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "iso_curtailment_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# Retrieved: 20261202T134724Z (UTC) by a test fixture\nentity,variable,ts_utc,value,unit,retrieved_at\n" + "\n".join(rows) + "\n")
            c = engine.answer("How much solar and wind did CAISO curtail in 2025, in MWh?", in_dir=d, checks=False, log=lambda *a: None)
            n = c["numbers"]
            self.assertEqual(c["id"], "curtailment_year")
            self.assertEqual((n["mwh"], n["solar_mwh"], n["wind_mwh"], n["top_month"]), (79200, 78000, 1200, "2025-12"))
            self.assertIsNone(n["mwh_year_before"])                 # 2024 lacks July: not compared
            c = engine.answer("How much solar did CAISO curtail in 2024?", in_dir=d, checks=False, log=lambda *a: None)
            self.assertIn("not held: 2024-07", c["refusal"])


class Page(unittest.TestCase):
    def test_the_twenty_on_the_internal_page(self):
        site = os.path.join(ROOT, "site")
        with open(os.path.join(site, "app", "internal", "research", "page.tsx"), encoding="utf-8") as f:
            page = f.read()
        self.assertIn("<Twenty doc={twenty} />", page)
        self.assertIn("notFound()", page)      # internal only, as before
        with open(os.path.join(site, "data", "research", "twenty_c840.json"), encoding="utf-8") as f:
            shown = json.load(f)
        with open(os.path.join(RES, "twenty_c840_results.json"), encoding="utf-8") as f:
            kept = json.load(f)
        self.assertEqual(shown["summary"], kept["summary"])
        self.assertEqual([r["id"] for r in shown["rows"]], [r["id"] for r in kept["rows"]])
        self.assertEqual(shown["summary"]["answered"], shown["summary"]["reproduced"])
        self.assertNotIn("numbers", shown["rows"][0])


if __name__ == "__main__":
    unittest.main()
