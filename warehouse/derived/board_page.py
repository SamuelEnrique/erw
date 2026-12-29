#!/usr/bin/env python3
"""The price board and its markets workbench: the files the one page /board reads (session 132).

Energy Research Warehouse (ERW). One page holds what /board, /board/v3, the version 4 work and /markets showed, and
the series session 132 added. This builder reads tables already in warehouse/output (no request is made) and writes
the site's own files:

    site/data/board.json              every row of the board: latest value and its date, the move over a day, a week,
                                      a month and a year, the last 30 points, the one-year range, and the week's table
                                      and spikes the markets page showed
    site/public/board/s/<id>.json     one file a row: its whole history held, for the workbench
    site/public/board/h/<id>.json     one file a power hub or ancillary service: its hourly prices, for the workbench

    python warehouse/derived/board_page.py                 # the site's files
    python warehouse/derived/board_page.py --site-dir DIR  # a trial: the files under DIR

Method, sources, terms and gaps: docs/methods/price_board.md. In short:

A POWER PRICE is a hub's or zone's day-ahead or real-time price. The hourly value of a real-time market is the mean of
the hour's intervals when all of them are held. A daily value is the mean of a complete local operating day (a day
short of an hour is not a day). MISO's prices are paused (warehouse/metadata/paused_sources.csv): its rows are listed
and no value of them is read. PJM's are not held. Nothing is filled, smoothed or estimated anywhere.

FIGURES of a row, from its own series: last (the newest date held); the move against the value held before it (daily
series), and against the newest value held at least 7, 30 and 365 days earlier and no more than SLACK days older than
that (a weekly series has no daily move, a monthly one no daily or weekly move); the lowest and highest value of the
365 days ending on the last, when enough of them are held; the mean of the last 7 and 30 days (daily series).

SPREADS, each a series of its own with the same figures (formulas and the stated heat rates and yields are in FORMULAS).
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, HERE)
import iso_prices as ip  # noqa: E402
import price_board as pb  # noqa: E402  (read_table, is_peak, nerc_holidays)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "metadata"))
import license_status as ls  # noqa: E402  session 207: the grids whose prices are "license needed" from 20 October 2026
import price_board_v4 as v4  # noqa: E402  (the fuels' names, spark, crack_321)

SITE = os.path.join(ROOT, "site")
START = "2019-01-01T00:00:00Z"   # hourly prices are read from here; daily fuels keep the whole history held
HEAT_RATE = 7.0                  # MMBtu/MWh: the spark spread's stated assumption, about a combined-cycle gas plant
COAL_HEAT_RATE = 10.5            # MMBtu/MWh: the dark spread's stated assumption, about the US coal fleet's average
GAS_BACK = 4                     # days: the newest gas trading day up to this many days before the operating day
SLACK = 6                        # days: how much older than asked the value compared with may be
RANGE_MIN = {"D": 180, "W": 26, "M": 9, "Q": 4}     # values held of the 365 days for a range to be written (Q: session 1135)
SPARK_POINTS = 90               # session 1609 (chain 165): the trend line's most points (it was the last 30)
# session 1609: the trend line's span by step: the last ninety days of a daily series, and a span long enough to show a
# trend at a coarser step (a year of weeks, three years of months or quarters)
SPARK_DAYS = {"D": 90, "W": 365, "M": 1095, "Q": 1095}
# session 1620 (the second read): the time base and step of a row that states none of its own (a fuel, a rate, a credit)
STEP_BASIS = {"D": "A daily value as the publisher reports it, dated its trading or operating day (a fuel or a rate has no weekend or holiday value).",
              "W": "A weekly value as the publisher reports it, dated the day the publisher gives the week.",
              "M": "A monthly value as the publisher reports it, dated the first day of its month.",
              "Q": "A quarterly value as the publisher reports it, dated the first day of its auction's month."}
# session 11411 (docs/reviews/board-model-audit-2026-11-28.md, finding 5): retail electricity's interval words. It took
# STEP_BASIS["M"], "a monthly value as the publisher reports it", where EIA-861M reports cents per kilowatt-hour and the
# table holds USD/MWh (eia_series.py, x 10, exact); every price on the board is in nominal dollars (the note says so)
RETAIL_POWER_BASIS = ("A monthly value as EIA-861M reports it, dated the first day of its month, converted from EIA's cents per "
                      "kilowatt-hour to USD/MWh (x 10, exact); nominal dollars, as every price on the board.")
ISO = {"ercot": ("ERCOT", "America/Chicago"), "caiso": ("CAISO", "America/Los_Angeles"), "nyiso": ("NYISO", "America/New_York"),
       "isone": ("ISO-NE", "America/New_York"), "spp": ("SPP", "America/Chicago")}
MAIN = {"ercot": "HB_HUBAVG", "caiso": "TH_SP15_GEN-APND", "nyiso": "N.Y.C.", "isone": ".H.INTERNAL_HUB", "spp": "SPPNORTH_HUB"}
# the price tables, oldest reading first: a later table's hour replaces an earlier one's for the same hub and market.
# Session 1601 (chain 165): ERCOT's load zones (ercot_zone_prices_history, public: 8 zones day-ahead, 4 in real time) and
# the zone history (iso_zone_prices_history: CAISO ZP26 and SPP South from before the rolling tables began), first, so
# every later table's hour of the same zone replaces theirs. A table not on the machine is skipped, as before.
PRICE_TABLES = ["ercot_zone_prices_history", "iso_zone_prices_history",
                "ercot_all_hub_prices_history", "iso_hub_prices_history", "isone_rtm_zone_prices", "isone_rtm_zone_prices_hourly",
                "nyiso_dam_zone_prices", "nyiso_rtm_zone_prices", "isone_dam_zone_prices", "iso_dam_hub_prices", "iso_rtm_hub_prices"]
PRICE_VARIABLES = {"lmp_dam", "spp_dam", "lmp_rtm", "spp_rtm", "lmp_rtm_15m_mean"}
PER_HOUR = {"PT1H": 1, "PT15M": 4, "PT5M": 12}
# Session 1601: the interval each hub's hours are made of, {(entity, kind): (freq, variable)}, as the newest table read
# holds it (to_hourly fills it); a row's "basis" says it in words (basis_of)
INTERVALS = {}
MINUTES = {"PT15M": 15, "PT5M": 5}
HUB_WORDS = {
    "HB_HUBAVG": "Hub average", "HB_BUSAVG": "Bus average", "HB_NORTH": "North hub", "HB_SOUTH": "South hub", "HB_WEST": "West hub", "HB_HOUSTON": "Houston hub",
    "TH_NP15_GEN-APND": "Northern California (NP15)", "TH_SP15_GEN-APND": "Southern California (SP15)", "TH_ZP26_GEN-APND": "Central California (ZP26)",
    "CAPITL": "Capital", "CENTRL": "Central", "DUNWOD": "Dunwoodie", "GENESE": "Genesee", "HUD VL": "Hudson Valley", "LONGIL": "Long Island",
    "MHK VL": "Mohawk Valley", "MILLWD": "Millwood", "N.Y.C.": "New York City", "NORTH": "North", "WEST": "West",
    ".H.INTERNAL_HUB": "Internal hub", ".Z.MAINE": "Maine", ".Z.NEWHAMPSHIRE": "New Hampshire", ".Z.VERMONT": "Vermont", ".Z.CONNECTICUT": "Connecticut",
    ".Z.RHODEISLAND": "Rhode Island", ".Z.SEMASS": "Southeast Massachusetts", ".Z.WCMASS": "Western and Central Massachusetts", ".Z.NEMASSBOST": "Northeast Massachusetts and Boston",
    "SPPNORTH_HUB": "North hub", "SPPSOUTH_HUB": "South hub",
    # session 1601: ERCOT's load zones, as ERCOT names them in its settlement point list
    "LZ_AEN": "Austin Energy load zone", "LZ_CPS": "CPS Energy load zone", "LZ_HOUSTON": "Houston load zone", "LZ_LCRA": "LCRA load zone",
    "LZ_NORTH": "North load zone", "LZ_RAYBN": "Rayburn load zone", "LZ_SOUTH": "South load zone", "LZ_WEST": "West load zone",
}
# listed, never read: MISO is paused, PJM needs a license the ERW does not hold
MISO_HUBS = [("INDIANA.HUB", "Indiana hub"), ("ARKANSAS.HUB", "Arkansas hub"), ("ILLINOIS.HUB", "Illinois hub"), ("LOUISIANA.HUB", "Louisiana hub"),
             ("MICHIGAN.HUB", "Michigan hub"), ("MINN.HUB", "Minnesota hub"), ("MS.HUB", "Mississippi hub"), ("TEXAS.HUB", "Texas hub")]
PJM_HUBS = [("WESTERN HUB", "Western hub"), ("AEP-DAYTON HUB", "AEP-Dayton hub"), ("N ILLINOIS HUB", "Northern Illinois hub"), ("DOMINION HUB", "Dominion hub"), ("EASTERN HUB", "Eastern hub")]
PAUSED = "paused while terms are reviewed"
LICENSED = "licensed source needed"
MISO_NOTE = "MISO's terms forbid automated access to its site, so the ERW stopped asking for its prices on 4 October 2026 until a person has reviewed the terms. No MISO value is shown."
PJM_NOTE = "PJM publishes its prices under a license and an account the ERW does not hold. Source that would supply them: PJM Data Miner, under PJM's data license."
# Session 1601 (chain 165): the sources of the rows this session adds
ZONE_SOURCE = "ERCOT, settlement point prices at the load zones, day-ahead and real time (ercot_zone_prices_history)"
NODE_SOURCE = "ERW, ERCOT's nodes against the hub average by month, from ERCOT's day-ahead settlement point prices (node_basis_summary; docs/methods/node_basis.md)"
ADDER_SOURCE = "ERCOT, Historical Real-Time ORDC and Reliability Deployment Price Adders, report NP6-792-ER (ercot_rtm_price_adders)"
NODE_CLASSES = [("all", "every point"), ("gas", "gas plants' points"), ("solar", "solar plants' points"), ("wind", "wind plants' points"), ("storage", "storage points")]
ADDERS = [("rtrdpa", "Reliability deployment price adder (RTRDPA)"), ("rtorpa", "On-line reserve price adder (RTORPA, the ORDC adder)"),
          ("rtoffpa", "Off-line reserve price adder (RTOFFPA)"), ("rtordpa", "On-line reliability deployment price adder (RTORDPA)")]
ENDED_DAYS = 90   # days: a series whose newest hour is this much older than its table's newest is ended, and drawn as no row
# Session 1601: the capacity auctions, one placeholder each, the publisher and the hold named (iso_all_capacity_prices
# and pjm_rpm_capacity_prices are internal). PJM's keeps the id of the one row it replaces, so page_keep.py keeps no twin.
CAPACITY = [
    ("capacity", "PJM capacity price, Base Residual Auction", "PJM", "licensed", "USD/MW-day",
     "PJM's auction results are held internal (iso_all_capacity_prices, pjm_rpm_capacity_prices) while PJM's terms are reviewed. Source that would supply them openly: PJM, under its data license."),
    ("capacity|nyiso", "NYISO capacity price, ICAP spot auction", "NYISO", "licensed", "USD/kW-month",
     "NYISO's ICAP spot auction results are held internal (iso_all_capacity_prices) while NYISO's terms are reviewed. Source that would supply them openly: NYISO, under its terms."),
    ("capacity|isone", "ISO-NE capacity price, Forward Capacity Auction", "ISO-NE", "licensed", "USD/kW-month",
     "ISO-NE's auction results are held internal (iso_all_capacity_prices) while ISO-NE's terms are reviewed. Source that would supply them openly: ISO-NE, under its terms."),
    ("capacity|miso", "MISO capacity price, Planning Resource Auction", "MISO", "paused", "USD/MW-day", MISO_NOTE),
]
AS_WORDS = {
    "ercot": {"REGUP": "Regulation up", "REGDN": "Regulation down", "RRS": "Responsive reserve", "NSPIN": "Non-spinning reserve", "ECRS": "Contingency reserve (ECRS)"},
    "caiso": {"as_price_dam_ru": "Regulation up", "as_price_dam_rd": "Regulation down", "as_price_dam_sr": "Spinning reserve", "as_price_dam_nr": "Non-spinning reserve"},
    "nyiso": {"as_price_dam_spin10": "10-minute spinning reserve", "as_price_dam_nsync10": "10-minute non-synchronized reserve", "as_price_dam_op30": "30-minute operating reserve", "as_price_dam_reg": "Regulation"},
    "spp": {"as_price_dam_regup": "Regulation up", "as_price_dam_regdn": "Regulation down", "as_price_dam_spin": "Spinning reserve", "as_price_dam_supp": "Supplemental reserve",
            "as_price_dam_rampup": "Ramp up", "as_price_dam_rampdn": "Ramp down", "as_price_dam_uncup": "Uncertainty up"},
}
AS_REGION = {"AS_CAISO": "CAISO system", "AS_CAISO_EXP": "CAISO expanded system", "NYCA": "New York statewide", "SPP": "SPP system", "SWPW": "SPP West"}
PADD_WORDS = {"U.S.": "United States", "PADD 1": "East Coast (PADD 1)", "PADD 1A": "New England (PADD 1A)", "PADD 1B": "Central Atlantic (PADD 1B)", "PADD 1C": "Lower Atlantic (PADD 1C)",
              "PADD 2": "Midwest (PADD 2)", "PADD 3": "Gulf Coast (PADD 3)", "PADD 4": "Rocky Mountain (PADD 4)", "PADD 5": "West Coast (PADD 5)",
              "PADD 5 EXCEPT CALIFORNIA": "West Coast less California"}
SECTORS = {"ALL": "All sectors", "RES": "Residential", "COM": "Commercial", "IND": "Industrial"}
FORMULAS = {
    "spark": f"day-ahead daily mean at the hub - {HEAT_RATE:g} MMBtu/MWh x Henry Hub (the day's gas price, else the newest trading day's up to {GAS_BACK} days before). Indicative: Henry Hub is in Louisiana, not the gas a plant in this grid burns, and {HEAT_RATE:g} is an assumed heat rate",
    "heat": f"day-ahead daily mean at the hub / Henry Hub (the day's gas price, else the newest trading day's up to {GAS_BACK} days before)",
    "dark": f"the month's mean of the hub's day-ahead daily means (every day of the month held) - {COAL_HEAT_RATE:g} MMBtu/MWh x EIA's US average cost of coal delivered to power plants that month. Indicative: {COAL_HEAT_RATE:g} is an assumed heat rate and the coal cost is a national average",
    "crack_gc": "(2 x Gulf Coast conventional gasoline + 1 x Gulf Coast ultra-low sulfur diesel) x 42 / 3 - WTI at Cushing: three barrels of crude as two of gasoline and one of diesel, per barrel, before any cost",
    "crack_ny": "(2 x New York Harbor conventional gasoline + 1 x New York Harbor ultra-low sulfur diesel) x 42 / 3 - Brent: three barrels of crude as two of gasoline and one of diesel, per barrel, before any cost",
    "brent_wti": "Brent spot - WTI spot at Cushing, on trading days EIA publishes both",
    "da_rt": "day-ahead daily mean - real-time daily mean, same day and hub",
    # session 10000 (chain 701, window D's data request 14): the board audit's finding 5, its ready text
    "battery": "the day's highest hourly price - its lowest hourly price at the hub, on complete operating days, in either order, one hour each way and before losses: the top-bottom spread, not what a battery earns",
    "peak_less_off": "the day's on-peak mean - its off-peak mean (on-peak: hours ending 7 to 22 local, Monday to Friday, in CAISO Monday to Saturday; NERC holidays are off-peak)",
}
# session 11411 (docs/reviews/board-model-audit-2026-11-28.md, finding 4): the implied heat rate's interval words. It took
# STEP_BASIS["D"], "a daily value as the publisher reports it ... (a fuel or a rate has no weekend or holiday value)",
# where it is the board's own ratio and has a value on every complete operating day, weekends and holidays included
HEAT_BASIS = (f"A daily ratio the board computes, not a published value: the hub's day-ahead mean of a complete local operating day "
              f"over Henry Hub's spot price of that day, else of the newest trading day up to {GAS_BACK} days before. So it has a value "
              "on weekends and holidays, each on an earlier trading day's gas.")


def slug(key):
    return re.sub(r"[^a-z0-9]+", "-", key.lower()).strip("-")


def day_of(ts_utc):
    return dt.date.fromisoformat(str(ts_utc)[:10])


# ---------------------------------------------------------------------------
# figures of one series
# ---------------------------------------------------------------------------

# Session 1608 (chain 165): the move over the year to date, against the last value held of the year before, when that
# value is no older than a step's slack before 31 December (a daily series' SLACK days, a weekly one's week and SLACK, a
# monthly one's December, a quarterly one's fourth quarter). None when the year before ends with no such value.
YEAR_END_SLACK = {"D": SLACK, "W": 7 + SLACK, "M": 30, "Q": 91}


def year_end(days, d0, freq):
    end = dt.date(d0.year - 1, 12, 31)
    cands = [d for d in days if end - dt.timedelta(days=YEAR_END_SLACK[freq]) <= d <= end]
    return max(cands) if cands else None


def stats(series, freq="D"):
    """The figures of one series, {date: value}, freq D, W, M or Q (session 1135: a quarterly series has a move over a
    year only). None for an empty series."""
    if not series:
        return None
    days = sorted(series)
    d0, v0 = days[-1], series[days[-1]]

    def back(n):
        """The newest date held at least n days before the last, no more than SLACK days older than that."""
        cands = [d for d in days if d0 - dt.timedelta(days=n + SLACK) <= d <= d0 - dt.timedelta(days=n)]
        return max(cands) if cands else None

    def year_back():
        """Session 7051 (chain 370, done-line request 149): a weekly series' year base is the value 364 days back (the same
        weekday, 52 weeks), or the nearest within 3 days, as warehouse/derived/supply_page.py and EIA's own reports set a
        week beside the same week a year before; back(365) took EIA's storage week ending 2025-10-31 for 2026-11-06."""
        if freq != "W":
            return back(365)
        target = d0 - dt.timedelta(days=364)
        cands = [d for d in days if abs((d - target).days) <= 3]
        return min(cands, key=lambda d: (abs((d - target).days), d)) if cands else None

    def move(d):
        if d is None:
            return None
        v = series[d]
        return dict(t=d.isoformat(), v=round(v, 4), ch=round(v0 - v, 4), pct=round(100 * (v0 - v) / v, 2) if v > 0 and v0 >= 0 else None)
    prev = days[-2] if freq == "D" and len(days) > 1 and (d0 - days[-2]).days <= 1 + SLACK else None
    moves = {"d": move(prev), "w": move(back(7)) if freq in ("D", "W") else None,
             "m": None if freq == "Q" else move(back(30) if freq != "M" else back(28)), "y": move(year_back()), "ytd": move(year_end(days, d0, freq))}
    window = [series[d] for d in days if d0 - dt.timedelta(days=365) < d <= d0]
    rng = None
    if len(window) >= RANGE_MIN[freq]:
        lo, hi = min(window), max(window)
        rng = dict(lo=round(lo, 4), hi=round(hi, 4), n=len(window), pos=round((v0 - lo) / (hi - lo), 4) if hi > lo else None)
    out = dict(last=dict(t=d0.isoformat(), v=round(v0, 4)), moves=moves, range=rng)
    # session 1613 (chain 165): the trailing twelve-month mean, of the values held in the 365 days ending on the latest,
    # when as many are held as the one-year range needs, and the latest value less it
    if len(window) >= RANGE_MIN[freq]:
        mean = sum(window) / len(window)
        out["avg365"] = dict(v=round(mean, 4), n=len(window), ch=round(v0 - mean, 4))
    if freq == "D":
        for n in (7, 30):
            vals = [series[d] for d in days[-n:] if d0 - dt.timedelta(days=n) < d <= d0]
            out[f"avg{n}"] = dict(v=round(sum(vals) / len(vals), 4), n=len(vals))
        last30 = [series[d] for d in days[-30:] if d0 - dt.timedelta(days=30) < d <= d0]
        out["lo30"], out["hi30"] = round(min(last30), 4), round(max(last30), 4)
    tail = [d for d in days if d0 - dt.timedelta(days=SPARK_DAYS[freq]) < d <= d0][-SPARK_POINTS:]   # session 1609
    out["spark"] = dict(t0=tail[0].isoformat(), d=[(d - tail[0]).days for d in tail], v=[round(series[d], 4) for d in tail])
    return out


def series_file(row, series):
    """The whole history of a row, compact: day offsets from the first date, and the values."""
    days = sorted(series)
    return dict(id=row["id"], label=row["label"], at=row.get("at", ""), unit=row["unit"], freq=row["freq"], t0=days[0].isoformat(),
                d=[(d - days[0]).days for d in days], v=[round(series[d], 4) for d in days])


# ---------------------------------------------------------------------------
# power: hourly and daily prices by hub and market
# ---------------------------------------------------------------------------

def to_hourly(df):
    """One table's price rows as hourly values: a Series indexed by (entity, kind, hour), kind da or rt. An hour of a
    sub-hourly market is the mean of its intervals when every one of them is held; MISO's rows are dropped unread."""
    df = df[df["variable"].isin(PRICE_VARIABLES) & ~df["entity"].str.startswith("miso:") & df["value"].notna()].reset_index(drop=True)
    if df.empty:
        return pd.Series(dtype=float)
    kind = np.where(df["market"].str.endswith("_dam"), "da", "rt")
    # session 1601: the interval of each hub's newest row in this table, for the row's basis (a later table's replaces it)
    newest = df.assign(kind=kind).groupby(["entity", "kind"])["ts"].idxmax()
    for (entity, k), i in newest.items():
        INTERVALS[(entity, k)] = (df.at[i, "freq"], df.at[i, "variable"])
    g = (df.assign(kind=kind, hour=df["ts"].dt.floor("h"), per=df["freq"].map(PER_HOUR))
         .groupby(["entity", "kind", "hour"]).agg(v=("value", "mean"), n=("value", "size"), per=("per", "first")))
    return g.loc[g["n"] == g["per"], "v"]


def hour_words(entity, kind):
    """Session 1601: what one hour of a hub's row is, in words, from the interval its newest table holds."""
    freq, variable = INTERVALS.get((entity, kind), ("PT1H", ""))
    if kind == "da":
        return "the hour's day-ahead price"
    if freq == "PT1H":
        return "the hour's real-time price as the grid operator publishes it by the hour"
    n, m = PER_HOUR.get(freq, 1), MINUTES.get(freq, 60)
    if variable == "lmp_rtm_15m_mean":
        return f"the mean of the hour's {n} {m}-minute real-time prices, each the mean of the 5-minute prices within it"
    return f"the mean of the hour's {n} {m}-minute real-time prices, every one of them held"


def basis_of(entity, kind, what="mean"):
    """Session 1601 (the chain's rule: a series' time base and granularity are stated): a power row's basis in words,
    from its own table's interval. what: mean (a daily mean), range (the battery spread), peak or offpeak."""
    day = "the complete local operating day's hours (24; 23 or 25 on the daylight saving days; a day short of an hour is not a day)"
    lead = {"mean": f"A daily mean of {day}", "range": f"The highest less the lowest of {day}",
            "peak": "A daily mean of the on-peak hours (ending 7 to 22 local, Monday to Friday, in CAISO Monday to Saturday; NERC holidays off-peak) of a complete local operating day",
            "offpeak": "A daily mean of the off-peak hours of a complete local operating day"}[what]
    return f"{lead}, each hour {hour_words(entity, kind)}."


def hourly_store(log, tables=PRICE_TABLES):
    """{(entity, kind): Series of hourly prices indexed by UTC hour}, from every price table held, from START."""
    parts = []
    for name in tables:
        path = os.path.join(ip.OUT_DIR, name + ".csv")
        if not os.path.exists(path):
            log(f"  {name}: not on this machine, skipped")
            continue
        h = to_hourly(pb.read_table(name, since=START))
        log(f"  {name}: {len(h):,} complete hours")
        parts.append(h)
    allh = pd.concat(parts)
    allh = allh[~allh.index.duplicated(keep="last")].sort_index()
    return {key: s.droplevel([0, 1]) for key, s in allh.groupby(level=[0, 1])}


def daily_of(hourly, tz, iso, holidays):
    """The complete local operating days of one hourly series: a frame indexed by date with mean, max, min, and the
    on-peak and off-peak means (NaN on a day with no on-peak hour)."""
    local = pd.Series(hourly.index.tz_convert(tz), index=hourly.index)
    df = pd.DataFrame({"v": hourly.values, "day": local.dt.date.values, "peak": pb.is_peak(local, iso, holidays).values})
    g = df.groupby("day")["v"].agg(["mean", "max", "min", "size"])
    days = pd.to_datetime(pd.Index(g.index))
    expected = ((days + pd.Timedelta(days=1)).tz_localize(tz) - days.tz_localize(tz)) / pd.Timedelta(hours=1)
    g = g[g["size"].values == expected.values.astype(int)]
    full = df[df["day"].isin(set(g.index))]
    g["peak"] = full[full["peak"]].groupby("day")["v"].mean()
    g["offpeak"] = full[~full["peak"]].groupby("day")["v"].mean()
    return g


# Session 1611 (chain 165): the day's extremes. Of a power row's latest complete local day, its highest and lowest hour
# (each hour as the row's basis says: the day-ahead price, or the mean of the hour's real-time intervals), with the hour
# it began in the grid's local time. The board's hourly store keeps hours, not intervals, so an interval's own spike is
# in the week's spikes table (iso_rt_top_intervals), not here.
def extremes(hourly, tz, daily):
    day = max(daily.index)
    near = hourly[hourly.index >= pd.Timestamp(day, tz="UTC") - pd.Timedelta(days=1)]
    mask = np.array([t.date() == day for t in near.index.tz_convert(tz)], dtype=bool)
    h = near[mask]
    if h.empty:
        return None

    def at(ts, s=h):
        return dict(v=round(float(s[ts]), 4), utc=ts.strftime("%Y-%m-%dT%H:%M:%SZ"), local=ts.tz_convert(tz).strftime("%H:%M"),
                    day=ts.tz_convert(tz).date().isoformat())
    out = dict(t=day.isoformat(), tz=tz, hi=at(h.idxmax()), lo=at(h.idxmin()), hours=int(len(h)))
    # session 1612: the week and the month in the same cell: of the complete local days among the last 7 and 30 ending on
    # the latest, the peak hour with its day and time, and the count of hours above each of THRESHOLDS
    complete = set(daily.index)
    for key, n in (("w", 7), ("m", 30)):
        days = {d for d in complete if day - dt.timedelta(days=n) < d <= day}
        near = hourly[hourly.index >= pd.Timestamp(day - dt.timedelta(days=n), tz="UTC") - pd.Timedelta(days=1)]
        s = near[np.array([t.date() in days for t in near.index.tz_convert(tz)], dtype=bool)]
        if s.empty:
            continue
        out[key] = dict(days=len(days), first=min(days).isoformat(), hours=int(len(s)), peak=at(s.idxmax(), s),
                        above={str(x): int((s > x).sum()) for x in THRESHOLDS})
    return out


THRESHOLDS = (100, 250, 1000)   # USD/MWh: session 1612, the counts of hours above each, over the week and the month


def col(frame, name):
    return {d: float(v) for d, v in frame[name].items() if pd.notna(v)}


def hourly_file(hid, tz, iso, da, rt, holidays):
    """The hourly prices of a hub (or of an ancillary service, rt None): arrays from the first hour held to the last."""
    held = [s for s in (da, rt) if s is not None and len(s)]
    start, end = min(s.index[0] for s in held), max(s.index[-1] for s in held)
    idx = pd.date_range(start, end, freq="h")
    local = pd.Series(idx.tz_convert(tz), index=idx)
    out = dict(id=hid, tz=tz, t0=int(start.timestamp() // 3600), n=len(idx), pk="".join("1" if p else "0" for p in pb.is_peak(local, iso, holidays).values))
    for name, s in (("da", da), ("rt", rt)):
        if s is not None and len(s):
            vals = s.reindex(idx).round(2)
            out[name] = [None if pd.isna(x) else float(x) for x in vals.values]
    return out


# ---------------------------------------------------------------------------
# spreads
# ---------------------------------------------------------------------------

def gas_on(d, gas, gas_days):
    cands = [g for g in gas_days if d - dt.timedelta(days=GAS_BACK) <= g <= d]
    return gas[max(cands)] if cands else None


def spark(da, gas, heat_rate=HEAT_RATE):
    gas_days = sorted(gas)
    return {d: v - heat_rate * g for d, v in da.items() if (g := gas_on(d, gas, gas_days)) is not None}


# Chain 1010, item PRI-02 (the words part). A gas plant in California also buys a carbon allowance for the CO2 it emits,
# and the spark spread above takes nothing off for it. California's rows are labelled "before the carbon allowance" and
# their hover says what the allowance comes to at the stated heat rate, worked out from the newest current auction held
# (carb_auction_allowance_prices): the price x 0.05306 tCO2 per MMBtu x the heat rate. The list's second row, the spread
# after the allowance day by day, is the builder part and is not built yet: spark_after_allowance is its arithmetic.
CO2_PER_MMBTU = 0.05306          # tonnes of CO2 per MMBtu of natural gas (EPA, 40 CFR part 98, Table C-1; merchant_revenue.py holds the same)
ALLOWANCE_GRIDS = ("caiso",)     # the grids whose gas plants buy an allowance that the spark spread does not take off
AUCTION_TABLE = "carb_auction_allowance_prices"
AUCTION_KEY = ("carb:current_auction", "settlement_price")
MONTH_NAMES = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")


def allowance_per_mwh(price, heat_rate=HEAT_RATE):
    """What a gas plant pays for allowances, USD per MWh: the allowance price (USD per tonne of CO2) x the tonnes of CO2
    in a MMBtu of gas x the heat rate."""
    return price * CO2_PER_MMBTU * heat_rate


def allowance_on(day, auctions):
    """(the auction's day, its price) of the newest auction at or before a day, or None. auctions: {date: USD per tonne}."""
    days = [d for d in auctions if d <= day]
    return (max(days), auctions[max(days)]) if days else None


def spark_after_allowance(hub, gas_price, allowance, heat_rate=HEAT_RATE):
    """A day's spark spread after the carbon allowance: the hub's day-ahead mean less the heat rate times the gas price,
    less the allowance's cost inside the same heat rate."""
    return hub - heat_rate * gas_price - allowance_per_mwh(allowance, heat_rate)


def spark_at(iso):
    """The label of a grid's spark spread rows."""
    return "spark spread before the carbon allowance, indicative" if iso in ALLOWANCE_GRIDS else "spark spread, indicative"


# Chain 1010, item PRI-15: every spark spread is priced on Henry Hub, in Louisiana. For ERCOT the board also holds what
# Texas's power plants paid for gas, by month (EIA, Form EIA-923: eia_power_plant_fuel_costs, TX), so the hover of
# ERCOT's spark rows says what the rows would have read on it: the heat rate times (Henry Hub less the Texas cost), a
# month at a time (the mean of the month's trading days less EIA's month), the months of a period averaged with equal
# weight. The periods are the last three calendar years held whole and the newest twelve months held.
TEXAS_GAS_KEY = ("eia:plant_fuel_cost:TX:NG", "cost_per_mmbtu")
TEXAS_GAS_GRIDS = ("ercot",)


def texas_gas_gap(henry, texas, heat_rate=HEAT_RATE):
    """[{label, gap}]: what ERCOT's spark spread would have read more (or, below zero, less) on EIA's cost of gas to
    Texas power plants, USD per MWh. henry: {trading day: USD/MMBtu}; texas: {the month's first day: USD/MMBtu}."""
    by = {}
    for day, v in henry.items():
        by.setdefault((day.year, day.month), []).append(v)
    months = sorted(k for k in by if dt.date(k[0], k[1], 1) in texas)
    if not months:
        return []
    gap = {k: heat_rate * (sum(by[k]) / len(by[k]) - texas[dt.date(k[0], k[1], 1)]) for k in months}

    def mean(ks):
        return sum(gap[k] for k in ks) / len(ks)
    out = []
    whole = [y for y in sorted({k[0] for k in months}) if all((y, m) in gap for m in range(1, 13))]
    for y in whole[-3:]:
        out.append(dict(label=str(y), gap=mean([(y, m) for m in range(1, 13)])))
    last = months[-1]
    twelve = [((last[0] * 12 + last[1] - 1 - i) // 12, (last[0] * 12 + last[1] - 1 - i) % 12 + 1) for i in range(12)]
    if all(k in gap for k in twelve) and not (whole and last == (whole[-1], 12)):
        out.append(dict(label=f"the twelve months to {MONTH_NAMES[last[1] - 1]} {last[0]}", gap=mean(twelve)))
    return out


def texas_gas_words(periods):
    """The sentence of texas_gas_gap's periods, or None with none: "about the same" under half a dollar, else the
    dollars to a tenth; periods that read the same are named together."""
    if not periods:
        return None

    def said(v):
        return "about the same" if abs(v) < 0.5 else f"USD {abs(v):.1f}".replace(".0", "") + (" higher" if v > 0 else " lower")
    parts = []
    for p in periods:
        if parts and parts[-1][0] == said(p["gap"]):
            parts[-1][1].append(p["label"])
        else:
            parts.append([said(p["gap"]), [p["label"]]])
    bits = [f"{how} in {' and '.join(labels)}" for how, labels in parts]
    listed = bits[0] if len(bits) == 1 else ", ".join(bits[:-1]) + " and " + bits[-1]
    return f"On EIA's cost of gas to Texas power plants the ERCOT rows would have read {listed}."


def spark_formula(iso, auctions, texas=None):
    """The hover of a grid's spark spread rows. California's adds what the allowance comes to, from the newest auction held;
    with no auction held it says only that the row does not take the allowance off. ERCOT's adds what its rows would have
    read on the gas Texas plants bought (`texas`, texas_gas_words' sentence), when the two tables give it."""
    if iso in TEXAS_GAS_GRIDS and texas:
        return f"{FORMULAS['spark']}. {texas}"
    if iso not in ALLOWANCE_GRIDS:
        return FORMULAS["spark"]
    said = "Before the carbon allowance: a gas plant in California also buys an allowance for the CO2 it emits"
    newest = allowance_on(max(auctions), auctions) if auctions else None
    if newest:
        day, price = newest
        said += (f", about {allowance_per_mwh(price):.0f} USD per MWh at this heat rate ({price:g} USD per tonne at the California Air "
                 f"Resources Board's current auction of {MONTH_NAMES[day.month - 1]} {day.year}, x {CO2_PER_MMBTU:g} tonnes of CO2 per "
                 f"MMBtu x {HEAT_RATE:g} MMBtu/MWh)")
    return f"{FORMULAS['spark']}. {said}. This row does not take it off."


def implied_heat_rate(da, gas):
    gas_days = sorted(gas)
    return {d: v / g for d, v in da.items() if (g := gas_on(d, gas, gas_days)) is not None and g > 0}


def month_means(daily):
    """{first day of month: mean of the daily values} for the months whose every day is held."""
    by = {}
    for d, v in daily.items():
        by.setdefault((d.year, d.month), []).append(v)
    out = {}
    for (y, m), vals in by.items():
        n = (dt.date(y + (m == 12), m % 12 + 1, 1) - dt.date(y, m, 1)).days
        if len(vals) == n:
            out[dt.date(y, m, 1)] = sum(vals) / n
    return out


def dark(da, coal, heat_rate=COAL_HEAT_RATE):
    mm = month_means(da)
    return {m: v - heat_rate * coal[m] for m, v in mm.items() if m in coal}


def crack(gasoline, diesel, crude):
    return {d: (2 * gasoline[d] + diesel[d]) * 42 / 3 - crude[d] for d in gasoline if d in diesel and d in crude}


# Session 1118: what the newest value of a spread was made of, for its hover: each input's value and its own date, and
# the stated heat rate. The same rules as the spreads themselves (gas_on, month_means), on the spread's newest date.
def spark_inputs(da, gas, heat_rate=HEAT_RATE):
    gas_days = sorted(gas)
    days = [d for d in sorted(da) if gas_on(d, gas, gas_days) is not None]
    if not days:
        return None
    d = days[-1]
    g = max(x for x in gas_days if d - dt.timedelta(days=GAS_BACK) <= x <= d)
    return dict(t=d.isoformat(), hub=round(da[d], 4), gas=round(gas[g], 4), gas_t=g.isoformat(), heat_rate=heat_rate)


def dark_inputs(da, coal, heat_rate=COAL_HEAT_RATE):
    mm = month_means(da)
    months = [m for m in sorted(mm) if m in coal]
    if not months:
        return None
    m = months[-1]
    return dict(t=m.isoformat(), hub=round(mm[m], 4), coal=round(coal[m], 4), coal_t=m.isoformat(), heat_rate=heat_rate)


def crack_inputs(gasoline, diesel, crude):
    days = [d for d in sorted(gasoline) if d in diesel and d in crude]
    if not days:
        return None
    d = days[-1]
    return dict(t=d.isoformat(), gasoline=round(gasoline[d], 4), diesel=round(diesel[d], 4), crude=round(crude[d], 4))


def minus(a, b):
    return {d: a[d] - b[d] for d in a if d in b}


# ---------------------------------------------------------------------------
# the rows
# ---------------------------------------------------------------------------

class Board:
    def __init__(self):
        self.rows, self.series, self.hourly = [], {}, {}
        self.heat_ref = None   # session 1606: EIA's fleet heat rates beside the stated ones (fleet_heat_rates)

    def add(self, group, key, label, unit, freq, series, at="", code="", tags=None, formula=None, source="", also=None, curve=None, hourly=None, extra=None):
        rid = slug(key)
        if any(r["id"] == rid for r in self.rows):
            raise RuntimeError(f"two rows share the id {rid}")
        row = dict(id=rid, group=group, label=label, at=at, code=code, unit=unit, freq=freq, tags=tags or {}, source=source, status="ok")
        if formula:
            row["formula"] = formula
        if also:
            row["also"] = also
        if curve:
            row["curve"] = curve
        if hourly:
            row["hourly"] = hourly
        if extra:
            row.update(extra)
        if not row.get("basis"):
            # session 1620 (the second read): every row states its time base and step, the fuels' and the rest's too
            row["basis"] = STEP_BASIS[freq]
        s = stats(series, freq)
        if s is None:
            row.update(status="not_held", note="The warehouse holds no value of this series yet.")
            for k in ("basis", "ext", "inputs", "heat_ref"):   # session 1632: a row with no value prints its status words and no digit
                row.pop(k, None)
        else:
            row.update(s)
            self.series[rid] = series_file(row, series)
        self.rows.append(row)
        return row

    def grey(self, group, key, label, status, note, at="", code="", tags=None, unit=""):
        self.rows.append(dict(id=slug(key), group=group, label=label, at=at, code=code, unit=unit, freq="", tags=tags or {}, status=status, note=note))


ABSENT = []  # session 247: the tables a build did not find on its machine, in the order it asked for them


def here(name):
    """Whether a table is on this machine. Session 247: the builder crashed on a table the runner did not hold on 9,
    10, 11 and 12 October 2026 (ercot_as_prices, then carb_lcfs_credit_prices; sessions 166 and 202 made it skip
    those two). Any table can be missing there on the day its own pull fails, so every table is asked for here first:
    one that is absent is noted, its rows are not built, and page_keep.py keeps the held rows as they were."""
    if os.path.exists(os.path.join(ip.OUT_DIR, name + ".csv")):
        return True
    if name not in ABSENT:
        ABSENT.append(name)
    return False


def table_daily(name, since=None):
    """{(entity, variable): {date: value}} of a daily, weekly or monthly table, with each pair's unit and node. A table
    that is not on this machine gives two empty maps (here(), above): nothing is built from it."""
    if not here(name):
        return {}, {}
    t = pb.read_table(name, since=since)
    out, meta = {}, {}
    for (entity, variable), g in t.groupby(["entity", "variable"]):
        out[(entity, variable)] = {day_of(ts): float(v) for ts, v in zip(g["ts_utc"], g["value"]) if pd.notna(v)}
        meta[(entity, variable)] = dict(unit=g["unit"].iloc[0], node=g["node"].iloc[0], geo=g["geo"].iloc[0])
    return out, meta


FUT_NOTE = "EIA's NYMEX contracts 1 to 4 end on 5 April 2024 (\"Futures prices after April 5, 2024, are not available\"). Source that would supply the curve: CME Group."
CURVE = dict(status="licensed", note=FUT_NOTE)


def build_power(b, store, holidays, log):
    """Hubs and zones: the day-ahead and real-time rows, on-peak and off-peak, the spreads between markets, the
    battery spread. Returns {(entity, kind): daily frame}."""
    daily = {}
    for (entity, kind), h in store.items():
        iso, node = entity.split(":", 1)
        if iso not in ISO:
            continue
        daily[(entity, kind)] = daily_of(h, ISO[iso][1], iso, holidays)
    held = ls.held_grids()  # session 207: from 20 October 2026, a grid whose terms ask for permission is shown as PJM is
    for iso, (grid, tz) in ISO.items():
        # the main hub first, then the hubs, then (session 1601) ERCOT's load zones, each set by its words
        nodes = sorted({e.split(":", 1)[1] for (e, k) in daily if e.startswith(iso + ":")}, key=lambda n: (n != MAIN[iso], n.startswith("LZ_"), HUB_WORDS.get(n, n)))
        if grid in held:
            for node in nodes or [MAIN[iso]]:
                for kind, name in (("da", "day-ahead"), ("rt", "real time")):
                    b.grey("power", f"{iso}:{node}|{kind}", f"{grid} {HUB_WORDS.get(node, node)}", "licensed", ls.note(grid), at=name, code=node,
                           unit="USD/MWh", tags=dict(grid=grid, market=kind, scope="main" if node == MAIN[iso] else "all"))
            log(f"  {grid}: {len(nodes)} hubs and zones held, license needed (warehouse/metadata/license_status.csv)")
            continue
        for node in nodes:
            entity, words = f"{iso}:{node}", HUB_WORDS.get(node, node)
            scope = "main" if node == MAIN[iso] else "all"
            hid = slug(entity)
            da_h, rt_h = store.get((entity, "da")), store.get((entity, "rt"))
            b.hourly[hid] = hourly_file(hid, tz, iso, da_h, rt_h, holidays)
            for kind, name in (("da", "day-ahead"), ("rt", "real time")):
                d = daily.get((entity, kind))
                tags = dict(grid=grid, market=kind, scope=scope)
                src = ZONE_SOURCE if node.startswith("LZ_") else "the grid operator's published prices (iso_hub_prices_history, ercot_all_hub_prices_history and the rolling hub and zone tables)"
                h = store.get((entity, kind))
                b.add("power", f"{entity}|{kind}", f"{grid} {words}", "USD/MWh", "D", col(d, "mean") if d is not None else {}, at=name, code=node, tags=tags, source=src, hourly=hid,
                      extra=dict(basis=basis_of(entity, kind), **({"ext": extremes(h, tz, d)} if d is not None and h is not None and len(d) else {})))
                if d is not None:
                    b.add("battery", f"{entity}|{kind}|battery", f"{grid} {words}", "USD/MWh", "D", {x: float(r["max"] - r["min"]) for x, r in d.iterrows()},
                          at=name, code=node, tags=tags, formula=FORMULAS["battery"], source=src, extra=dict(hub=hid, basis=basis_of(entity, kind, "range")))
                    if scope == "main":
                        for measure, title in (("peak", "on-peak"), ("offpeak", "off-peak")):
                            b.add("peak", f"{entity}|{kind}|{measure}", f"{grid} {words}", "USD/MWh", "D", col(d, measure), at=f"{name}, {title}", code=node, tags=dict(tags, measure=measure), source=src,
                                  extra=dict(hub=hid, basis=basis_of(entity, kind, measure)))
                        both = d.dropna(subset=["peak", "offpeak"])
                        b.add("peak", f"{entity}|{kind}|peak_less_off", f"{grid} {words}", "USD/MWh", "D", {x: float(r["peak"] - r["offpeak"]) for x, r in both.iterrows()},
                              at=f"{name}, on-peak less off-peak", code=node, tags=dict(tags, measure="spread"), formula=FORMULAS["peak_less_off"], source=src,
                              extra=dict(hub=hid, basis=f"The two means of one complete local operating day; each hour {hour_words(entity, kind)}."))
            da, rt = daily.get((entity, "da")), daily.get((entity, "rt"))
            if da is not None and rt is not None:
                b.add("da_rt", f"{entity}|da_minus_rt", f"{grid} {words}", "USD/MWh", "D", minus(col(da, "mean"), col(rt, "mean")), code=node,
                      tags=dict(grid=grid, scope=scope), formula=FORMULAS["da_rt"], source="the day-ahead and real-time rows above",
                      extra=dict(hub=hid, basis=f"Two daily means of the same complete local operating day: day-ahead, each hour {hour_words(entity, 'da')}; real time, each hour {hour_words(entity, 'rt')}."))
        log(f"  {grid}: {len(nodes)} hubs and zones")
    for code, words in MISO_HUBS:
        for kind, name in (("da", "day-ahead"), ("rt", "real time")):
            b.grey("power", f"miso:{code}|{kind}", f"MISO {words}", "paused", MISO_NOTE, at=name, code=code, unit="USD/MWh",
                   tags=dict(grid="MISO", market=kind, scope="main" if code == "INDIANA.HUB" else "all"))
    for code, words in PJM_HUBS:
        for kind, name in (("da", "day-ahead"), ("rt", "real time")):
            b.grey("power", f"pjm:{code}|{kind}", f"PJM {words}", "licensed", PJM_NOTE, at=name, code=code, unit="USD/MWh",
                   tags=dict(grid="PJM", market=kind, scope="main" if code == "WESTERN HUB" else "all"))
    return daily


def build_as(b, holidays, log):
    held = ls.held_grids()  # session 207
    for iso, table in (("ercot", "ercot_as_prices"), ("caiso", "caiso_as_prices"), ("nyiso", "nyiso_as_prices"), ("spp", "spp_as_prices")):
        grid, tz = ISO[iso]
        if grid in held:
            b.grey("as", f"{iso}|as", f"{grid} reserves and regulation", "licensed", ls.note(grid), tags=dict(grid=grid), unit="USD/MW-hour")
            log(f"  {grid} ancillary services: held, license needed (warehouse/metadata/license_status.csv)")
            continue
        if not os.path.exists(os.path.join(ip.OUT_DIR, table + ".csv")):
            # session 166: on the runner NYISO's and SPP's tables are held out of the restore, and ERCOT's is written
            # later in the run; the rows of a table not on the machine are left to page_keep.py, which keeps the
            # held ones (the builder failed here on 7 and 8 October 2026 and the board stayed on 6 October)
            log(f"  {grid} ancillary services: {table} not on this machine, skipped (page_keep.py keeps the held rows)")
            continue
        t = pb.read_table(table, since=START)
        t = t[t["value"].notna()]
        n = 0
        for (entity, variable), g in t.groupby(["entity", "variable"]):
            node = entity.split(":", 1)[1]
            product = AS_WORDS[iso].get(node if iso == "ercot" else variable, variable)
            region = "" if iso == "ercot" else AS_REGION.get(node, HUB_WORDS.get(node, node))
            h = g.set_index("ts")["value"].sort_index()
            h = h[~h.index.duplicated(keep="last")]
            d = daily_of(h, tz, iso, holidays)
            hid = slug(f"{entity}|{variable}")
            b.hourly[hid] = hourly_file(hid, tz, iso, h, None, holidays)
            b.add("as", f"{entity}|{variable}", f"{grid} {product}", "USD/MW-hour", "D", col(d, "mean"), at=region, code=f"{node} {variable}", tags=dict(grid=grid),
                  source=f"the grid operator's day-ahead ancillary service prices ({table})", hourly=hid,
                  extra=dict(basis="A daily mean of the complete local operating day's hourly day-ahead prices (24; 23 or 25 on the daylight saving days)."))
            n += 1
        log(f"  {grid} ancillary services: {n} rows")
    # session 1604: held, so "licensed source needed" with the publisher named (the chain's rule), not "not held yet"
    b.grey("as", "isone|as", "ISO-NE reserves and regulation", "licensed", "ISO-NE's reserve and regulation prices are held internal (isone_as_prices) while ISO-NE's terms are reviewed. Source that would supply them openly: ISO-NE, under its terms.",
           tags=dict(grid="ISO-NE"), unit="USD/MW-hour")
    b.grey("as", "miso|as", "MISO reserves and regulation", "paused", MISO_NOTE, tags=dict(grid="MISO"), unit="USD/MW-hour")
    b.grey("as", "pjm|as", "PJM reserves and regulation", "licensed", PJM_NOTE, tags=dict(grid="PJM"), unit="USD/MW-hour")


# Session 1601 (chain 165): ERCOT's node basis, summarized. A row a class of points: the month's median, across the
# class's points, of each point's mean daily day-ahead basis to the hub average (node less hub), with its link to the
# node view (/cost-of-power, which draws the month's p10 to p90). The thousands of nodes stay off the board.
NODE_LINK = dict(href="/cost-of-power", words="node view")


def build_nodes(b, log):
    if not here("node_basis_summary"):
        log("  ERCOT's node basis: node_basis_summary not on this machine, skipped (page_keep.py keeps the held rows)")
        return
    s, _ = table_daily("node_basis_summary")
    n = 0
    for cls, words in NODE_CLASSES:
        key = ("ercot:HB_HUBAVG", f"dam_{cls}_basis_p50")
        if key not in s:
            continue
        b.add("power", f"ercot:nodes|{cls}|basis_p50", "ERCOT nodes against the hub average", "USD/MWh", "M", s[key], at=f"{words}, median day-ahead basis, monthly",
              code=f"HB_HUBAVG dam_{cls}_basis_p50", tags=dict(grid="ERCOT", market="da", scope="all"), source=NODE_SOURCE,
              extra=dict(link=NODE_LINK, basis=("The month's median, across ERCOT's " + ("points" if cls == "all" else words) + ", of each point's mean daily day-ahead basis to the hub average "
                                                 "(the point's price less HB_HUBAVG's, over the days of the month it holds). A negative basis: the points sell below the hub.")))
        n += 1
    log(f"  ERCOT's node basis: {n} rows")


def build_adders(b, holidays, log):
    """Session 1601: ERCOT's real-time price adders, a daily row each of the complete local days. An adder whose newest
    hour is ENDED_DAYS older than the table's newest has ended (RTORPA, RTOFFPA and RTORDPA end on 4 December 2025 and
    RTRDPA begins on 5 December, as docs/methods/ercot_rtm_price_adders.md says) and is drawn as no row: a stale price is
    never shown as current. The board's method note says which ended and when."""
    if not here("ercot_rtm_price_adders"):
        log("  ERCOT's real-time adders: ercot_rtm_price_adders not on this machine, skipped (page_keep.py keeps the held rows)")
        return
    t = pb.read_table("ercot_rtm_price_adders", since=START)
    t = t[t["value"].notna()]
    newest = t["ts"].max()
    for stem, words in ADDERS:
        g = t[t["variable"] == f"{stem}_mean"]
        if g.empty:
            continue
        h = g.set_index("ts")["value"].sort_index()
        h = h[~h.index.duplicated(keep="last")]
        if (newest - h.index[-1]).days > ENDED_DAYS:
            log(f"  ERCOT's {stem.upper()}: ended {h.index[-1]:%Y-%m-%d} (the table's newest hour is {newest:%Y-%m-%d}); no row")
            continue
        d = daily_of(h, "America/Chicago", "ercot", holidays)
        # session 1620 (the second read): the adder's day extremes too, as the power group's other daily rows have them
        b.add("power", f"ercot:system|{stem}", f"ERCOT {words}", "USD/MWh", "D", col(d, "mean"), at="real time, system-wide", code=stem.upper(),
              tags=dict(grid="ERCOT", market="rt", scope="all"), source=ADDER_SOURCE,
              extra=dict(**({"ext": extremes(h, "America/Chicago", d)} if len(d) else {}), basis=f"A daily mean of the complete local operating day's hours (24; 23 or 25 on the daylight saving days), each the hour's mean of the adder over its SCED intervals ({stem}_mean)."))
        log(f"  ERCOT's {stem.upper()}: a row to {h.index[-1]:%Y-%m-%d}")


def build_lcfs(b, log):
    """California's low-carbon fuel credit, two rows. Session 202: skipped when the table is not on the machine, as an
    ancillary service table is (build_as): on the runner it never is (CARB answers the runner HTTP 202, a known gap; the
    table is refreshed on a data machine), and reading it stopped the whole builder on every daily run from 7 to 12
    October 2026 (FileNotFoundError), so the runner did not rebuild the board at all. page_keep.py keeps the held rows."""
    if not os.path.exists(os.path.join(ip.OUT_DIR, "carb_lcfs_credit_prices.csv")):
        log("  California low-carbon fuel credit: carb_lcfs_credit_prices not on this machine, skipped (page_keep.py keeps the held rows)")
        return
    s, meta = table_daily("carb_lcfs_credit_prices")
    b.add("carbon", "carb:lcfs|avg", "California low-carbon fuel credit", "USD/t CO2e", "W", s.get(("carb:lcfs_credit", "credit_price_weekly_avg"), {}), at="all transfers, weekly average", code="LCFS",
          source="California Air Resources Board, Weekly LCFS Credit Transfer Activity Report (carb_lcfs_credit_prices)")
    b.add("carbon", "carb:lcfs|type1", "California low-carbon fuel credit", "USD/t CO2e", "W", s.get(("carb:lcfs_credit", "credit_price_type1_weekly_avg"), {}), at="Type 1 transfers, weekly average", code="LCFS Type 1",
          source="California Air Resources Board, Weekly LCFS Credit Transfer Activity Report (carb_lcfs_credit_prices)")


def build_fuels(b, log):
    """Gas, crude, products, retail fuel, retail electricity, plant fuel costs, metals, rates, credits. Returns the
    daily fuel series by EIA entity, and the US coal cost by month."""
    fuels = {}
    for table in ("eia_fuel_spot_prices", "eia_product_spot_prices"):
        s, _ = table_daily(table)
        for (entity, variable), series in s.items():
            if variable == "spot_price" and entity in v4.FUELS:
                fuels[entity] = series
    spot = "EIA's daily spot prices (EIA names Refinitiv, an LSEG business, as their source)"
    # gas
    b.add("gas", "eia:henry_hub|spot", "Henry Hub natural gas", "USD/MMBtu", "D", fuels.get("eia:henry_hub", {}), at="Louisiana, spot", code="RNGWHHD", source=spot, curve=CURVE)
    b.grey("gas", "nymex|ng", "Henry Hub futures, contracts 1 to 4", "licensed", FUT_NOTE, at="NYMEX", unit="USD/MMBtu")
    # session 1602: three more of the hubs a gas trader reads, each with its own placeholder (none is held)
    for name, where in (("Waha", "West Texas"), ("SoCal Citygate", "Southern California"), ("Algonquin Citygate", "New England"), ("Chicago Citygate", "Illinois"),
                        ("Houston Ship Channel", "Texas Gulf Coast"), ("Transco Zone 6 New York", "New York City"), ("Eastern Gas South", "Appalachia, formerly Dominion South")):
        b.grey("gas", f"gashub|{name}", name, "licensed", "Source that would supply it: S&P Global Commodity Insights (Platts) or Natural Gas Intelligence, daily indices.", at=where, unit="USD/MMBtu")
    b.grey("gas", "ttf", "TTF, the Dutch gas benchmark", "licensed", "Source that would supply the daily price: ICE Endex or LSEG. The World Bank's monthly average for Europe is under World energy benchmarks, monthly.", at="Netherlands, daily", unit="EUR/MWh")
    b.grey("gas", "jkm", "JKM, the Japan-Korea LNG marker", "licensed", "Source that would supply the daily price: S&P Global Commodity Insights (Platts). The World Bank's monthly price of LNG in Japan, a customs average of mostly oil-linked contracts and not the JKM spot price, is under World energy benchmarks, monthly.", at="Northeast Asia, daily", unit="USD/MMBtu")
    # crude
    wti, brent = fuels.get("eia:wti_cushing", {}), fuels.get("eia:brent", {})
    b.add("crude", "eia:wti_cushing|spot", "WTI crude oil", "USD/bbl", "D", wti, at="Cushing, Oklahoma, spot", code="RWTC", tags=dict(kind="daily"), source=spot, curve=CURVE)
    b.add("crude", "eia:brent|spot", "Brent crude oil", "USD/bbl", "D", brent, at="Europe, FOB, spot", code="RBRTE", tags=dict(kind="daily"), source=spot)
    b.add("crude", "erw:brent_minus_wti", "Brent minus WTI", "USD/bbl", "D", minus(brent, wti), at="the gap", tags=dict(kind="daily"), formula=FORMULAS["brent_wti"], source="the two rows above", also=["oilspreads"])
    b.grey("crude", "nymex|cl", "WTI futures, contracts 1 to 4", "licensed", FUT_NOTE, at="NYMEX", unit="USD/bbl", tags=dict(kind="daily"))
    s, meta = table_daily("eia_crude_stream_prices")
    kinds = {"first_purchase_price": "first purchase price", "landed_cost": "landed cost of imports", "fob_cost": "F.O.B. cost of imports", "refiner_acquisition_cost": "refiner acquisition cost"}
    for (entity, variable), series in sorted(s.items(), key=lambda kv: (list(kinds).index(kv[0][1]), meta[kv[0]]["node"])):
        node = meta[(entity, variable)]["node"]
        m = re.match(r"(.*) Crude Oil (Composite|Domestic|Imported) Acquisition Cost by Refiners", node)
        label, at = (f"{m.group(1).replace('U.S.', 'United States')}, {m.group(2).lower()}", kinds[variable]) if m else (node, kinds[variable])
        b.add("crude", f"{entity}|{variable}", label, "USD/bbl", "M", series, at=f"{at}, monthly", code=entity.split(":", 1)[1], tags=dict(kind=variable), source="EIA, monthly crude oil prices (eia_crude_stream_prices)")
    # products
    for entity, (group, label, at, unit, geo) in v4.FUELS.items():
        if group == "products":
            is_curve = entity in ("eia:EER_EPMRU_PF4_Y35NY_DPG", "eia:EER_EPD2F_PF4_Y35NY_DPG")
            b.add("products", f"{entity}|spot", label, unit, "D", fuels.get(entity, {}), at=f"{at}, spot", code=entity.split(":", 1)[1], source=spot, curve=CURVE if is_curve else None)
    b.grey("products", "nymex|rb", "RBOB gasoline futures, contracts 1 to 4", "licensed", FUT_NOTE, at="NYMEX, New York Harbor", unit="USD/gal")
    b.grey("products", "nymex|ho", "Heating oil futures, contracts 1 to 4", "licensed", FUT_NOTE, at="NYMEX, New York Harbor", unit="USD/gal")
    # retail fuel, weekly
    s, meta = table_daily("eia_regional_retail_fuel_prices")

    def area_kind(entity, node):
        code = entity.split("_")[-2]
        return "region" if node in PADD_WORDS else "city" if code.startswith("Y") else "state"
    order = {"region": 0, "state": 1, "city": 2}
    for (entity, variable), series in sorted(s.items(), key=lambda kv: ("EPD2D" in kv[0][0], order[area_kind(kv[0][0], meta[kv[0]]["node"])], list(PADD_WORDS).index(meta[kv[0]]["node"]) if meta[kv[0]]["node"] in PADD_WORDS else 99, meta[kv[0]]["node"])):
        node = meta[(entity, variable)]["node"]
        product = "diesel" if "EPD2D" in entity else "gasoline"
        b.add("retailfuel", f"{entity}|retail", "Diesel, No. 2" if product == "diesel" else "Gasoline, regular", "USD/gal", "W", series, at=f"{PADD_WORDS.get(node, node.title())}, retail, weekly",
              code=entity.split(":", 1)[1], tags=dict(product=product, area=area_kind(entity, node)), source="EIA, Gasoline and Diesel Fuel Update (eia_regional_retail_fuel_prices)")
    # plant fuel costs, monthly; their names serve the retail electricity rows too
    s, meta = table_daily("eia_power_plant_fuel_costs")
    names = {e.split(":")[2]: meta[(e, v)]["node"] for (e, v) in s}
    us_coal = s.get(("eia:plant_fuel_cost:US:COW", "cost_per_mmbtu"), {})

    def loc_kind(loc):
        return "us" if loc == "US" else "state" if len(loc) == 2 else "division"
    korder = {"us": 0, "division": 1, "state": 2}
    measures = [("COW", "cost_per_mmbtu", "Coal delivered to power plants", "coal"), ("COW", "cost_per_short_ton", "Coal delivered to power plants", "coal_ton"), ("NG", "cost_per_mmbtu", "Natural gas delivered to power plants", "gas")]
    for fuel, variable, label, tag in measures:
        keys = sorted([k for k in s if k[1] == variable and k[0].endswith(":" + fuel)], key=lambda k: (korder[loc_kind(k[0].split(":")[2])], names[k[0].split(":")[2]]))
        for key in keys:
            loc = key[0].split(":")[2]
            b.add("plantfuel", f"{key[0]}|{variable}", label, meta[key]["unit"].replace("_", " "), "M", s[key], at=f"{names[loc].replace('U.S. Total', 'United States')}, monthly", code=f"{loc} {fuel}",
                  tags=dict(fuel=tag, area=loc_kind(loc)), source="EIA, Form EIA-923, cost of fossil fuels delivered to the electric power sector (eia_power_plant_fuel_costs)")
    for basin in ("Central Appalachia", "Northern Appalachia", "Illinois Basin", "Powder River Basin", "Uinta Basin"):
        b.grey("plantfuel", f"coalspot|{basin}", "Coal spot price", "licensed", "EIA shows the week's coal spot prices with S&P Global's permission and says the history is proprietary and cannot be released. Source that would supply it: S&P Global. "
               "The World Bank's monthly export prices of Australian and South African coal are under World energy benchmarks, monthly.",
               at=f"{basin}, weekly", unit="USD/short ton", tags=dict(fuel="coal_spot", area="us"))
    # retail electricity, monthly, by state and sector
    s, meta = table_daily("eia_retail_electricity_prices", since=START)
    keys = [k for k in s if k[0].split(":")[3] in SECTORS]
    for key in sorted(keys, key=lambda k: (list(SECTORS).index(k[0].split(":")[3]), korder[loc_kind(k[0].split(":")[2])], names.get(k[0].split(":")[2], k[0].split(":")[2]))):
        loc, sec = key[0].split(":")[2], key[0].split(":")[3]
        b.add("retailpower", f"{key[0]}", "Retail electricity", "USD/MWh", "M", s[key], at=f"{names.get(loc, loc).replace('U.S. Total', 'United States')}, {SECTORS[sec].lower()}, monthly", code=f"{loc} {sec}",
              tags=dict(sector=sec, area=loc_kind(loc)), source="EIA, Form EIA-861M, average retail price of electricity (eia_retail_electricity_prices)",
              extra=dict(basis=RETAIL_POWER_BASIS))   # session 11411: converted from EIA's cents per kWh, said
    # metals and uranium, monthly (IMF)
    s, meta = table_daily("imf_commodity_prices")
    for code in ("PURAN", "PLITH", "PCOBA", "PNICK", "PCOPP"):
        key = (f"imf:PCPS:{code}", "price")
        b.add("metals", f"{key[0]}", meta[key]["node"] if key in meta else code, meta[key]["unit"] if key in meta else "", "M", s.get(key, {}), at="IMF monthly average", code=code,
              source="International Monetary Fund, Primary Commodity Price System (imf_commodity_prices)")
    b.grey("metals", "uranium|daily", "Uranium, daily spot", "licensed", "Source that would supply it: UxC or TradeTech.", unit="USD/lb")
    b.grey("metals", "lithium|daily", "Lithium, daily", "licensed", "Source that would supply it: Fastmarkets or Benchmark Mineral Intelligence.", unit="USD/t")
    # rates
    # session 207: from the Board's own H.15 download (frb_treasury_yields), no longer through FRED. The row ids keep
    # FRED's series codes (DGS2, DGS10, DGS30), so the page's bookmarks and checked numbers keep their names
    s, meta = table_daily("frb_treasury_yields")
    for sid, entity, words in (("DGS2", "frb:tcm_2y", "2-year"), ("DGS10", "frb:tcm_10y", "10-year"), ("DGS30", "frb:tcm_30y", "30-year")):
        b.add("rates", f"fred:{sid}", f"US Treasury yield, {words}", "percent", "D", s.get((entity, "yield"), {}), at="constant maturity", code=sid,
              source="Board of Governors of the Federal Reserve System, release H.15, the Board's Data Download Program (frb_treasury_yields)")
    # carbon and credits
    build_lcfs(b, log)
    # session 1135: CARB's auction settlement prices, public (carb_auction_allowance_prices, docs/licenses.md), a quarterly
    # row each; the current auction's row keeps the id of the grey row it replaces, so page_keep.py keeps no stale twin
    if here("carb_auction_allowance_prices"):
        s, meta = table_daily("carb_auction_allowance_prices")
        src = "California Air Resources Board, Summary of California and Joint Auction Settlement Prices and Results (carb_auction_allowance_prices)"
        for key, entity, at in (("cca|auction", "carb:current_auction", "current auction, settlement price, quarterly"),
                                ("cca|advance", "carb:advance_auction", "advance auction, settlement price, quarterly")):
            b.add("carbon", key, "California carbon allowance", "USD/t CO2e", "Q", s.get((entity, "settlement_price"), {}), at=at, code=entity.split(":")[1], source=src)
    else:
        log("  California carbon allowances: carb_auction_allowance_prices not on this machine, skipped (page_keep.py keeps the held rows)")
    # session 1604: held, so "licensed source needed" with the publisher named
    b.grey("carbon", "rggi|auction", "RGGI carbon allowance, quarterly auction", "licensed", RGGI_NOTE, unit="USD/short ton CO2")
    b.grey("carbon", "rin|price", "Renewable fuel credits (RINs), D4 and D6", "licensed", RIN_NOTE, at="daily", unit="USD/RIN")
    b.grey("carbon", "eua", "European carbon allowance (EUA)", "licensed", "Source that would supply it: ICE Endex.", unit="EUR/t CO2e")
    b.grey("carbon", "rec", "Renewable energy credits", "licensed", "Source that would supply them: S&P Global Commodity Insights or ICE.", unit="USD/MWh")
    # capacity and equities
    # session 1601: one row an auction, the publisher and the hold named (CAPACITY)
    for key, label, grid, status, unit, note in CAPACITY:
        b.grey("other", key, label, status, note, unit=unit, tags=dict(grid=grid))
    b.grey("other", "equities", "Energy equities", "licensed", "Source that would supply them: an exchange data vendor (for example Nasdaq Data Link or LSEG).", unit="USD")
    return fuels, us_coal


# Session 1117 (chain 075, the owner's ruling of 5 October 2026: "pretty much all energy prices"): three public price
# tables the warehouse held and the board did not draw. Each is built only when its table is on the machine (here()):
# one that is absent is noted and page_keep.py keeps the rows held, as for every other table.
WB_SOURCE = "World Bank Commodity Price Data (The Pink Sheet), monthly averages (wb_commodity_prices_monthly)"
WB_ENERGY = [("crude_oil_average", "Crude oil, average", "Brent, Dubai and WTI, equally weighted", "crude"),
             ("crude_oil_brent", "Brent crude oil", "World Bank, monthly", "crude"),
             ("crude_oil_dubai", "Dubai crude oil", "World Bank, monthly", "crude"),
             ("crude_oil_wti", "WTI crude oil", "World Bank, monthly", "crude"),
             ("coal_australian", "Coal, Australian", "export, World Bank, monthly", "coal"),
             ("coal_south_african", "Coal, South African", "export, World Bank, monthly", "coal"),
             ("natural_gas_us", "Natural gas, United States", "World Bank, monthly", "gas"),
             ("natural_gas_europe", "Natural gas, Europe", "World Bank, monthly", "gas"),
             ("liquefied_natural_gas_japan", "Liquefied natural gas, Japan", "World Bank, monthly", "gas")]
GAS_SECTORS = {"PG1": ("citygate", "citygate"), "PRS": ("residential", "delivered to homes"), "PCS": ("commercial", "sold to commercial consumers"),
               "PIN": ("industrial", "industrial"), "PEU": ("electric_power", "electric power")}
GAS_SOURCE = "EIA, Natural Gas Monthly, prices by state and sector (eia_gas_prices_state_monthly)"
HEAT_PRODUCTS = {"EPD2F": ("heating_oil", "No. 2 heating oil"), "EPLLPA": ("propane", "Propane")}
HEAT_PROCESSES = {"PRS": ("residential", "residential"), "PWR": ("wholesale", "wholesale and resale")}
HEAT_SOURCE = "EIA, Heating Oil and Propane Update, weekly in the heating season (eia_heating_fuel_prices_weekly)"


# EIA's area codes in these two tables: NUS the United States, S<state> a state, R<n> a PADD. A name is read from the
# code, not from EIA's series names, which write the same area three ways ("Natural Gas Citygate Price in Alabama",
# "Alabama Price of Natural Gas ...", "PADD 2" and "Midwest (PADD 2)")
STATE_NAMES = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut",
               "DE": "Delaware", "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois",
               "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland",
               "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana",
               "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
               "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
               "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah",
               "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"}
PADD_CODES = {"R10": "East Coast (PADD 1)", "R1X": "New England (PADD 1A)", "R1Y": "Central Atlantic (PADD 1B)", "R1Z": "Lower Atlantic (PADD 1C)",
              "R20": "Midwest (PADD 2)", "R30": "Gulf Coast (PADD 3)", "R40": "Rocky Mountain (PADD 4)", "R50": "West Coast (PADD 5)"}


def area_name(code):
    """The words for one of EIA's area codes; the code itself when it is none of the three kinds."""
    if code == "NUS":
        return "United States"
    if code in PADD_CODES:
        return PADD_CODES[code]
    if code.startswith("S") and code[1:] in STATE_NAMES:
        return STATE_NAMES[code[1:]]
    return code


def build_world(b, log):
    """The World Bank's monthly energy benchmarks: crude oil, coal, natural gas and LNG, the prices the world trades
    against (the daily TTF and JKM rows stay "licensed source needed". Chain 1010, TAX-04: this said "these are their
    months, published openly". The Europe price is TTF's month. The price of LNG in Japan is a customs average of what Japan imports, not the JKM spot price)."""
    if not here("wb_commodity_prices_monthly"):
        log("  the World Bank's monthly prices: wb_commodity_prices_monthly not on this machine, skipped (page_keep.py keeps the held rows)")
        return
    s, meta = table_daily("wb_commodity_prices_monthly")
    for code, label, at, kind in WB_ENERGY:
        key = (f"wb_pink:{code}", "price")
        if key not in s:
            continue
        b.add("world", f"wb_pink:{code}", label, meta[key]["unit"], "M", s[key], at=at, code=code, tags=dict(kind=kind), source=WB_SOURCE)


# Session 8014 (chain 581, part E): the materials the World Bank prints monthly and the board lacked, beside the IMF's
# battery metals: aluminum (transmission and solar frames), zinc, lead and tin. New rows of the metals group, after its
# existing rows; no existing row changes. Copper and nickel are on the board from the IMF already.
WB_MATERIALS = [("aluminum", "Aluminum", "World Bank, monthly"),
                ("zinc", "Zinc", "World Bank, monthly"),
                ("lead", "Lead", "World Bank, monthly"),
                ("tin", "Tin", "World Bank, monthly")]


def build_materials(b, log):
    """The World Bank's monthly prices of four more materials, as new rows of the metals group."""
    if not here("wb_commodity_prices_monthly"):
        log("  the World Bank's materials: wb_commodity_prices_monthly not on this machine, skipped (page_keep.py keeps the held rows)")
        return
    s, meta = table_daily("wb_commodity_prices_monthly")
    for code, label, at in WB_MATERIALS:
        key = (f"wb_pink:{code}", "price")
        if key not in s:
            log(f"  the World Bank's {label.lower()}: not in the table, no row")
            continue
        b.add("metals", f"wb_pink:{code}", label, meta[key]["unit"], "M", s[key], at=at, code=code, source=WB_SOURCE)


def build_gas_prices(b, log):
    """Natural gas prices by sector and state, monthly: citygate, homes, commercial, industrial and electric power."""
    if not here("eia_gas_prices_state_monthly"):
        log("  natural gas by state: eia_gas_prices_state_monthly not on this machine, skipped (page_keep.py keeps the held rows)")
        return
    s, meta = table_daily("eia_gas_prices_state_monthly", since=START)
    keys = [k for k in s if k[0].count(":") == 2 and k[0].split(":")[1] in GAS_SECTORS]

    def where(k):
        area = k[0].split(":")[2]
        return ("us" if area == "NUS" else "state"), area_name(area)
    for k in sorted(keys, key=lambda k: (list(GAS_SECTORS).index(k[0].split(":")[1]), where(k)[0] != "us", where(k)[1])):
        process, area = k[0].split(":")[1], k[0].split(":")[2]
        tag, words = GAS_SECTORS[process]
        kind, name = where(k)
        b.add("gasprices", k[0], f"Natural gas, {words}", meta[k]["unit"], "M", s[k], at=f"{name}, monthly", code=f"{process} {area}",
              tags=dict(sector=tag, area=kind), source=GAS_SOURCE)


def build_heating(b, log):
    """Heating oil and propane, weekly in the heating season (EIA publishes no week from April to September)."""
    if not here("eia_heating_fuel_prices_weekly"):
        log("  heating oil and propane: eia_heating_fuel_prices_weekly not on this machine, skipped (page_keep.py keeps the held rows)")
        return
    s, meta = table_daily("eia_heating_fuel_prices_weekly", since=START)
    pat = re.compile(r"^eia_heating_price:W_(EPD2F|EPLLPA)_(PRS|PWR)_([A-Z0-9]+)_DPG$")
    keys = [k for k in s if pat.match(k[0])]

    def kind(area):
        return "us" if area == "NUS" else "region" if area.startswith("R") else "state"
    korder = {"us": 0, "region": 1, "state": 2}
    for k in sorted(keys, key=lambda k: (list(HEAT_PRODUCTS).index(pat.match(k[0]).group(1)), list(HEAT_PROCESSES).index(pat.match(k[0]).group(2)),
                                         korder[kind(pat.match(k[0]).group(3))], list(PADD_CODES).index(pat.match(k[0]).group(3)) if pat.match(k[0]).group(3) in PADD_CODES else 0,
                                         area_name(pat.match(k[0]).group(3)))):
        product, process, area = pat.match(k[0]).groups()
        ptag, pwords = HEAT_PRODUCTS[product]
        qtag, qwords = HEAT_PROCESSES[process]
        b.add("heating", k[0], pwords, meta[k]["unit"], "W", s[k], at=f"{area_name(area)}, {qwords}, weekly", code=k[0].split(":", 1)[1],
              tags=dict(product=ptag, process=qtag, area=kind(area)), source=HEAT_SOURCE)


# Session 1604 (chain 165): carbon and the costs. RGGI's auctions and the RIN prices name their publishers; ERCOT's four
# coincident peaks are a row of a cost group, beside the Texas delivery charges' placeholder.
RGGI_NOTE = ("RGGI, Inc. publishes the auctions' clearing prices; the ERW holds them (rggi_auction_allowance_prices) internal while RGGI's terms are reviewed. "
             "Source that would supply them openly: RGGI, Inc., under its terms.")
RIN_NOTE = ("No RIN price is held: the ERW holds EPA's RINs generated by month (epa_rfs_rins_monthly), not their prices. "
            "Sources that would supply daily prices: OPIS or Argus Media, under license.")
CP_SOURCE = "ERCOT, Four Coincident Peak Calculations, report NP9-83-M (ercot_4cp_intervals)"
DELIVERY_NOTE = ("The Texas delivery charges the ERW holds (texas_delivery_charges) were read by a model from five news outlets' reports and are internal. "
                 "Source that would supply them openly: each transmission and distribution utility's tariff, as the Public Utility Commission of Texas posts it.")


def build_costs(b, log):
    """ERCOT's coincident peaks: one value a summer month (June to September), dated the month's first day, so the row is
    a monthly series that holds four months a year; its month's move is the month before in the same summer and its
    year's move the same month a year before. ERCOT publishes a summer's calculation by December."""
    if here("ercot_4cp_intervals"):
        s, _ = table_daily("ercot_4cp_intervals")
        by_month = {d.replace(day=1): v for d, v in s.get(("ercot:system", "cp4_load_mw"), {}).items()}
        b.add("costs", "ercot:system|cp4_load_mw", "ERCOT coincident peak load", "MW", "M", by_month, at="the month's 4CP interval, June to September", code="4CP",
              tags=dict(grid="ERCOT"), source=CP_SOURCE,
              extra=dict(basis="ERCOT's load in the 15-minute interval it names as the month's coincident peak, June to September; a transmission customer's share of the four sets its "
                                "transmission charge for the next year. One value a summer month, dated the month: the row holds four months a year."))
        cp4_price(b, log)
    else:
        log("  ERCOT's coincident peaks: ercot_4cp_intervals not on this machine, skipped (page_keep.py keeps the held rows)")
    b.grey("costs", "texas|delivery", "Texas delivery charges, by utility", "licensed", DELIVERY_NOTE, at="transmission and distribution", unit="USD/kWh", tags=dict(grid="ERCOT"))


# Session 1626 (chain 167): the 4CP exposure. ERCOT's hub average's 15-minute real-time price in each interval ERCOT names
# as a summer month's coincident peak: what a load paid for energy in the interval that also sets its transmission charge.
# Read from the history and the rolling table, filtered to the hub and the market as each is streamed (never the whole
# history in memory), the later table's price for an interval winning.
CP4_PRICE_TABLES = ["ercot_all_hub_prices_history", "iso_rtm_hub_prices"]
CP4_PRICE_SOURCE = "ERCOT, the hub average's real-time settlement point price (ercot_all_hub_prices_history, iso_rtm_hub_prices) at the 4CP intervals of ercot_4cp_intervals"


def cp4_price(b, log):
    if not here("ercot_4cp_intervals"):
        return
    cp = pb.read_table("ercot_4cp_intervals")
    cp = cp[(cp["variable"] == "cp4_load_mw") & cp["value"].notna()]
    want = set(cp["ts_utc"])
    if not want:
        return
    price = {}
    for name in CP4_PRICE_TABLES:
        if not here(name):
            continue
        t = pb.read_table(name, market="ercot_rtm", node="HB_HUBAVG", since=min(want))
        t = t[t["ts_utc"].isin(want) & t["value"].notna() & (t["freq"] == "PT15M")]
        price.update({ts: float(v) for ts, v in zip(t["ts_utc"], t["value"])})
    by_month = {day_of(ts).replace(day=1): price[ts] for ts in sorted(want) if ts in price}
    missing = len(want) - len(by_month)
    b.add("costs", "ercot:HB_HUBAVG|cp4_rt", "ERCOT hub average, real time", "USD/MWh", "M", by_month, at="at the month's 4CP interval, June to September", code="HB_HUBAVG 4CP",
          tags=dict(grid="ERCOT"), source=CP4_PRICE_SOURCE,
          extra=dict(basis="The hub average's 15-minute real-time price in the interval ERCOT names as the month's coincident peak (the interval of the row above), "
                           "June to September, dated the month: what energy cost in the interval that also sets a load's transmission charge."))
    log(f"  ERCOT's 4CP exposure: {len(by_month)} of {len(want)} intervals priced" + (f"; {missing} not held" if missing else ""))


# Session 1603 (chain 165): the two oil series the warehouse held and the board did not draw. eia_crude_first_purchase_prices'
# Mars Blend (F003075793) is the crude stream row already drawn (91 of 91 months equal on 6 November 2026), so only North
# Dakota's (F002038__3) is a row; eia_retail_fuel_prices' US regular and diesel are the regional table's US rows (406 of
# 406 weeks equal), so only gasoline of all grades is a row, beside the US regular one.
FIRST_PURCHASE = [("eia:F002038__3", "North Dakota crude oil", "first purchase price, monthly",
                   "The month's average first purchase price of crude oil produced in North Dakota, as EIA reports it (series F002038__3, by area); the table's method note calls it a proxy for Bakken crude.")]
FIRST_PURCHASE_SOURCE = "EIA, Domestic Crude Oil First Purchase Prices by area (eia_crude_first_purchase_prices)"
ALL_GRADES_SOURCE = "EIA, Gasoline and Diesel Fuel Update, US average retail price (eia_retail_fuel_prices)"


def build_more_oil(b, log):
    if here("eia_crude_first_purchase_prices"):
        s, _ = table_daily("eia_crude_first_purchase_prices")
        for entity, label, at, basis in FIRST_PURCHASE:
            b.add("crude", f"{entity}|first_purchase_price", label, "USD/bbl", "M", s.get((entity, "first_purchase_price"), {}), at=at, code=entity.split(":", 1)[1],
                  tags=dict(kind="first_purchase_price"), source=FIRST_PURCHASE_SOURCE, extra=dict(basis=basis))
    else:
        log("  first purchase prices: eia_crude_first_purchase_prices not on this machine, skipped (page_keep.py keeps the held rows)")
    if here("eia_retail_fuel_prices"):
        s, _ = table_daily("eia_retail_fuel_prices")
        row = b.add("retailfuel", "eia:EMM_EPM0_PTE_NUS_DPG|retail", "Gasoline, all grades", "USD/gal", "W", s.get(("eia:EMM_EPM0_PTE_NUS_DPG", "retail_price"), {}), at="United States, retail, weekly",
                    code="EMM_EPM0_PTE_NUS_DPG", tags=dict(product="gasoline", area="region"), source=ALL_GRADES_SOURCE,
                    extra=dict(basis="The week's US average retail price of gasoline of every grade, taxes included, as EIA's weekly survey reports it, dated the Monday of the survey."))
        regular = next((i for i, r in enumerate(b.rows) if r["id"] == "eia-emm-epmr-pte-nus-dpg-retail"), None)
        if regular is not None:                       # beside the US regular row, not after the cities
            b.rows.remove(row)
            b.rows.insert(regular + 1, row)
    else:
        log("  US retail gasoline, all grades: eia_retail_fuel_prices not on this machine, skipped (page_keep.py keeps the held rows)")


# Session 1602 (chain 165): the gas a trader reads beside Henry Hub. EIA's weekly working gas in storage by region, and
# its monthly LNG exports by terminal: the price at the terminal and the volume, and the United States' total from the
# trade table. Volumes beside prices, in a group of their own; the daily feedgas is not held.
STORAGE_SOURCE = "EIA, Weekly Natural Gas Storage Report, working gas in underground storage (eia_gas_storage_weekly)"
LNG_SOURCE = "EIA, U.S. Natural Gas Exports and Re-Exports by Point of Exit, liquefied natural gas (eia_lng_exports_monthly)"
TRADE_SOURCE = "EIA, U.S. Natural Gas Imports and Exports, monthly (eia_gas_trade_monthly)"
STORAGE_REGIONS = {("SWO", "R48"): "Lower 48 states", ("SWO", "R31"): "East", ("SWO", "R32"): "Midwest", ("SWO", "R34"): "Mountain", ("SWO", "R35"): "Pacific",
                   ("SWO", "R33"): "South Central", ("SSO", "R33"): "South Central, salt", ("SNO", "R33"): "South Central, nonsalt"}
LNG_TERMINALS = {"YSPL": "Sabine Pass, Louisiana", "YCRP": "Corpus Christi, Texas", "YCAM": "Cameron, Louisiana", "YFPT": "Freeport, Texas",
                 "YCCPL": "Calcasieu Pass, Louisiana", "YPLAQ": "Plaquemines, Louisiana", "YCPT": "Cove Point, Maryland", "YELBA": "Elba Island, Georgia",
                 "YGPT": "Golden Pass, Texas"}
TRADE = [("eia:N9133US2", "LNG exports, United States", "all terminals, monthly"), ("eia:N9132MX2", "Pipeline exports to Mexico", "monthly"),
         ("eia:N9132CN2", "Pipeline exports to Canada", "monthly"), ("eia:N9102CN2", "Pipeline imports from Canada", "monthly")]
FEEDGAS_NOTE = ("Daily LNG feedgas is compiled from pipeline nominations by data vendors (for example S&P Global Commodity Insights or Wood Mackenzie); "
                "the ERW holds none. Source that would supply it: such a vendor, under license. The monthly exports by terminal are rows of this group.")


def build_gasflows(b, log):
    if here("eia_gas_storage_weekly"):
        s, _ = table_daily("eia_gas_storage_weekly")
        pat = re.compile(r"^eia:NW2_EPG0_(SWO|SSO|SNO)_(R\d\d)_BCF$")
        order = list(STORAGE_REGIONS)
        keys = [k for k in s if k[1] == "working_gas" and pat.match(k[0]) and pat.match(k[0]).groups() in STORAGE_REGIONS]
        for k in sorted(keys, key=lambda k: order.index(pat.match(k[0]).groups())):
            region = STORAGE_REGIONS[pat.match(k[0]).groups()]
            b.add("gasflows", k[0], "Working gas in storage", "Bcf", "W", s[k], at=f"{region}, weekly", code=k[0].split(":", 1)[1], tags=dict(kind="storage"), source=STORAGE_SOURCE,
                  extra=dict(basis="The working gas in underground storage at the end of the week EIA reports (the week ending on the row's date), in billion cubic feet, as EIA publishes it each Thursday."))
    else:
        log("  gas in storage: eia_gas_storage_weekly not on this machine, skipped (page_keep.py keeps the held rows)")
    if here("eia_lng_exports_monthly"):
        s, _ = table_daily("eia_lng_exports_monthly")
        pat = re.compile(r"^eia:NGM_EPG0_(PNG|ENG)_(Y[A-Z]+)-Z00_(DMCF|MMCF)$")
        for variable, kind, unit, what in (("export_price", "lng_price", "USD/Mcf", "export price"), ("export_volume", "lng_volume", "MMcf", "exports")):
            keys = [k for k in s if k[1] == variable and pat.match(k[0]) and pat.match(k[0]).group(2) in LNG_TERMINALS]
            for k in sorted(keys, key=lambda k: list(LNG_TERMINALS).index(pat.match(k[0]).group(2))):
                where = LNG_TERMINALS[pat.match(k[0]).group(2)]
                b.add("gasflows", k[0], f"LNG {what}", unit, "M", s[k], at=f"{where}, monthly", code=k[0].split(":", 1)[1], tags=dict(kind=kind), source=LNG_SOURCE,
                      extra=dict(basis=("The month's average price of the LNG exported at the terminal, in dollars per thousand cubic feet, as EIA reports it." if kind == "lng_price"
                                        else "The month's volume of LNG exported at the terminal, in million cubic feet of gas, as EIA reports it.")))
    else:
        log("  LNG by terminal: eia_lng_exports_monthly not on this machine, skipped (page_keep.py keeps the held rows)")
    if here("eia_gas_trade_monthly"):
        s, _ = table_daily("eia_gas_trade_monthly")
        for entity, label, at in TRADE:
            key = next((k for k in s if k[0] == entity), None)
            if key is None:
                continue
            b.add("gasflows", entity, label, "MMcf", "M", s[key], at=at, code=entity.split(":", 1)[1], tags=dict(kind="lng_volume"), source=TRADE_SOURCE,
                  extra=dict(basis="The month's volume, in million cubic feet, as EIA reports it."))
    else:
        log("  gas trade: eia_gas_trade_monthly not on this machine, skipped (page_keep.py keeps the held rows)")
    b.grey("gasflows", "lng|feedgas", "LNG feedgas, daily", "licensed", FEEDGAS_NOTE, at="the export terminals' pipeline receipts", unit="Bcf/d", tags=dict(kind="lng_volume"))


# Session 1606 (chain 165): the spreads a power trader watches between hubs, and the source of the stated heat rates.
HEAT_SOURCE = "EIA, Electric Power Annual, Table 8.1, average operating heat rates (eia_heat_rates_annual)"
# (first hub, second hub, scope): within a grid, then across two grids where both are public; each a day-ahead and a
# real-time row, the first hub's daily mean less the second's on the same date
HUB_PAIRS = [("ercot:HB_NORTH", "ercot:HB_HOUSTON", "within"), ("ercot:HB_WEST", "ercot:HB_NORTH", "within"), ("ercot:HB_SOUTH", "ercot:HB_HOUSTON", "within"),
             ("caiso:TH_NP15_GEN-APND", "caiso:TH_SP15_GEN-APND", "within"), ("spp:SPPNORTH_HUB", "spp:SPPSOUTH_HUB", "within"),
             ("ercot:HB_HUBAVG", "spp:SPPNORTH_HUB", "across"), ("caiso:TH_SP15_GEN-APND", "ercot:HB_HUBAVG", "across")]


def fleet_heat_rates():
    """EIA's newest average operating heat rates of the US natural gas and coal fleets, {fuel: {t, v, table}}, or None
    when the table is not on the machine (the rows then say the assumption without the comparison)."""
    if not here("eia_heat_rates_annual"):
        return None
    s, _ = table_daily("eia_heat_rates_annual")
    out = {}
    for fuel in ("natural_gas", "coal"):
        series = s.get((f"eia_epa_heat_rate:{fuel}", "heat_rate"), {})
        if series:
            d = max(series)
            out[fuel] = dict(t=d.isoformat(), v=round(series[d], 4), table="eia_heat_rates_annual")
    return out or None


def heat_basis(kind, ref):
    """The hover words of a spark or dark spread: the stated heat rate is an assumption, and EIA's fleet average beside it."""
    rate, fuel, plant = (HEAT_RATE, "natural_gas", "a combined-cycle gas plant") if kind == "spark" else (COAL_HEAT_RATE, "coal", "the US coal fleet's average")
    words = f"The heat rate, {rate:g} MMBtu/MWh, is the board's stated assumption, about {plant}; it is no plant's own heat rate."
    if ref and fuel in ref:
        r = ref[fuel]
        fleet = "the US natural gas fleet (combined-cycle and peaking plants together)" if fuel == "natural_gas" else "the US coal fleet"
        words += f" EIA's average operating heat rate of {fleet} was {r['v']:g} MMBtu/MWh in {r['t'][:4]} ({HEAT_SOURCE})."
    return words


def build_hubspreads(b, daily):
    held = ls.held_grids()   # session 1606 (test_session207 counts four since session 3008)
    for a, z, scope in HUB_PAIRS:
        ga, gz = ISO[a.split(":")[0]][0], ISO[z.split(":")[0]][0]
        if ga in held or gz in held:
            continue
        wa, wz = HUB_WORDS[a.split(":", 1)[1]], HUB_WORDS[z.split(":", 1)[1]]
        label = f"{ga} {wa} less {wz}" if ga == gz else f"{ga} {wa} less {gz} {wz}"
        for kind, name in (("da", "day-ahead"), ("rt", "real time")):
            da, dz = daily.get((a, kind)), daily.get((z, kind))
            series = minus(col(da, "mean"), col(dz, "mean")) if da is not None and dz is not None else {}
            when = ("the same local operating day" if ga == gz else
                    f"the same date, each on its own local operating day ({ISO[a.split(':')[0]][1]} and {ISO[z.split(':')[0]][1]})")
            b.add("hubspread", f"{a}|{z}|{kind}", label, "USD/MWh", "D", series, at=name, code=f"{a.split(':', 1)[1]} less {z.split(':', 1)[1]}",
                  tags=dict(market=kind, scope=scope), formula=f"the first hub's {name} daily mean - the second's, on {when}",
                  source="the two hubs' rows of Power, by hub and zone",
                  extra=dict(basis=f"Two daily means of complete local operating days, on {when}; each hour {hour_words(a, kind)}."))


# Session 1607 (chain 165): the gas spreads the world trades on, by the month (the World Bank's monthly averages: the
# daily TTF and JKM are licensed), and the cracks by product (each product's barrel less the crude's).
# Chain 1010, item TAX-04: the World Bank's "Liquefied natural gas, Japan" is the average price of the LNG the country
# imports, as its customs record it, mostly cargoes on oil-linked contracts. The first of its two rows was called a
# spread to Henry Hub of the spot marker, which it is not. Each tuple now holds the row's whole label and its words.
JAPAN_LNG_WORDS = "a customs average, mostly oil-linked contracts, not the JKM spot price"
JAPAN_LNG_BASIS = ("Japan's average LNG import price is the World Bank's \"Liquefied natural gas, Japan\": the average price of the LNG Japan imports, "
                   "as its customs record it, mostly cargoes on oil-linked contracts. It is not the JKM spot price, which is licensed and not held. ")
GAS_SPREADS = [("natural_gas_europe", "natural_gas_us", "Natural gas, Europe less United States", "the TTF-to-Henry Hub spread, by the month"),
               ("liquefied_natural_gas_japan", "natural_gas_us", "Japan's average LNG import price less Henry Hub", JAPAN_LNG_WORDS),
               ("liquefied_natural_gas_japan", "natural_gas_europe", "Japan's average LNG import price less Europe (TTF)", JAPAN_LNG_WORDS)]
PRODUCT_CRACKS = [("eia:EER_EPMRU_PF4_RGC_DPG", "eia:wti_cushing", "Gasoline crack", "Gulf Coast conventional gasoline, WTI"),
                  ("eia:EER_EPD2DXL0_PF4_RGC_DPG", "eia:wti_cushing", "Diesel crack", "Gulf Coast ultra-low sulfur diesel, WTI"),
                  ("eia:EER_EPJK_PF4_RGC_DPG", "eia:wti_cushing", "Jet fuel crack", "Gulf Coast kerosene-type jet fuel, WTI"),
                  ("eia:EER_EPMRU_PF4_Y35NY_DPG", "eia:brent", "Gasoline crack", "New York Harbor conventional gasoline, Brent"),
                  ("eia:EER_EPD2DXL0_PF4_Y35NY_DPG", "eia:brent", "Diesel crack", "New York Harbor ultra-low sulfur diesel, Brent"),
                  ("eia:EER_EPD2F_PF4_Y35NY_DPG", "eia:brent", "Heating oil crack", "New York Harbor No. 2 heating oil, Brent")]
NETBACK_NOTE = ("An LNG netback needs the destination price, the shipping and the regasification costs on the same days. The ERW holds the World Bank's monthly "
                "Japan LNG and US gas (rows above) and no freight. Source that would supply the freight: a shipping assessment (for example Spark Commodities "
                "or the Baltic Exchange), under license.")
BASIS_NOTE = ("A regional hub's basis to Henry Hub needs the hub's daily price, which no free source publishes (the gas group's placeholders). "
              "Source that would supply them: S&P Global Commodity Insights (Platts) or Natural Gas Intelligence, under license.")


def product_crack(product, crude):
    """A product's barrel less the crude's: USD/gal x 42 - USD/bbl, on the days both are published."""
    return {d: product[d] * 42 - crude[d] for d in product if d in crude}


def build_fuel_spreads(b, fuels, log):
    if here("wb_commodity_prices_monthly"):
        s, _ = table_daily("wb_commodity_prices_monthly")
        for a, z, label, at in GAS_SPREADS:
            sa, sz = s.get((f"wb_pink:{a}", "price"), {}), s.get((f"wb_pink:{z}", "price"), {})
            b.add("gasspreads", f"erw:wb:{a}|less|{z}", label, "USD/MMBtu", "M", minus(sa, sz), at=f"{at}, monthly",
                  formula=f"the World Bank's monthly average price of {a.replace('_', ' ')} - its {z.replace('_', ' ')}, the same month", source=WB_SOURCE,
                  extra=dict(basis=(JAPAN_LNG_BASIS if "japan" in a else "") + "Two monthly averages of the World Bank's Commodity Price Data (the Pink Sheet), the same month, in USD per MMBtu."))
    else:
        log("  the gas spreads: wb_commodity_prices_monthly not on this machine, skipped (page_keep.py keeps the held rows)")
    b.grey("gasspreads", "gasbasis|regional", "Regional gas basis to Henry Hub", "licensed", BASIS_NOTE, at="Waha, SoCal, Algonquin, Chicago and the rest, daily", unit="USD/MMBtu")
    b.grey("gasspreads", "lng|netback", "LNG netback to the US Gulf", "licensed", NETBACK_NOTE, at="Japan and Europe less shipping and regasification", unit="USD/MMBtu")
    for product, crude, label, at in PRODUCT_CRACKS:
        p, c = fuels.get(product, {}), fuels.get(crude, {})
        days = [d for d in sorted(p) if d in c]
        inputs = dict(t=days[-1].isoformat(), product=round(p[days[-1]], 4), crude=round(c[days[-1]], 4)) if days else None
        b.add("oilspreads", f"{product}|less|{crude}", label, "USD/bbl", "D", product_crack(p, c), at=at, code=f"{product.split(':', 1)[1]} less {crude.split(':', 1)[1]}",
              formula=f"{at.split(',')[0]} x 42 - {at.split(', ')[1]}: a barrel of the product less a barrel of crude, before any cost", source="EIA's daily spot prices",
              extra=dict(dict(inputs=inputs) if inputs else {}, basis="Two daily spot closes of the same trading day, as EIA publishes them; the product's price per gallon times 42 gallons a barrel."))


def build_spreads(b, daily, fuels, us_coal):
    gas = fuels.get("eia:henry_hub", {})
    auctions = table_daily(AUCTION_TABLE)[0].get(AUCTION_KEY, {})   # chain 1010, PRI-02: California's allowance, for its rows' words
    # chain 1010, PRI-15: what ERCOT's rows would have read on the gas Texas plants bought, for their hover
    texas = texas_gas_words(texas_gas_gap(gas, table_daily("eia_power_plant_fuel_costs")[0].get(TEXAS_GAS_KEY, {})))
    held = ls.held_grids()   # session 1606 (test_session207 counts four since session 3008)
    for iso, (grid, tz) in ISO.items():
        if grid in held:
            # session 3940 (request 28 of docs/state/data_requests_licenses.md): a held grid's main hub builds no spark,
            # heat or dark row data and no series file, as its power-hub rows build none; one row reads "licensed"
            b.grey("spark", f"{iso}|spark", f"{grid} spark and dark spreads", "licensed", ls.note(grid), tags=dict(grid=grid), unit="USD/MWh")
            continue
        entity, words = f"{iso}:{MAIN[iso]}", HUB_WORDS[MAIN[iso]]
        d = daily.get((entity, "da"))
        da = col(d, "mean") if d is not None else {}
        si, di = spark_inputs(da, gas), dark_inputs(da, us_coal)   # session 1118: the newest value's inputs, for its hover
        b.add("spark", f"{entity}|spark", f"{grid} {words}", "USD/MWh", "D", spark(da, gas), at=spark_at(iso), code=MAIN[iso], tags=dict(grid=grid), formula=spark_formula(iso, auctions, texas), source="the hub's day-ahead row and Henry Hub",
              extra=dict(inputs=si) if si else None)
        b.add("spark", f"{entity}|heat", f"{grid} {words}", "MMBtu/MWh", "D", implied_heat_rate(da, gas), at="implied heat rate", code=MAIN[iso], tags=dict(grid=grid), formula=FORMULAS["heat"], source="the hub's day-ahead row and Henry Hub",
              extra=dict(basis=HEAT_BASIS, **({"inputs": {k: v for k, v in si.items() if k != "heat_rate"}} if si else {})))   # session 11411: HEAT_BASIS
        b.add("spark", f"{entity}|dark", f"{grid} {words}", "USD/MWh", "M", dark(da, us_coal), at="dark spread, indicative, monthly", code=MAIN[iso], tags=dict(grid=grid), formula=FORMULAS["dark"], source="the hub's day-ahead row and eia_power_plant_fuel_costs",
              extra=dict(inputs=di) if di else None)
    # session 1606 (chain 165): the spark spread at every other public hub (not the load zones), behind the group's Show
    # filter; the stated heat rate's source in every spark and dark row's hover (heat_basis)
    ref = fleet_heat_rates()
    if ref:
        b.heat_ref = ref
    for r in b.rows:
        if r["group"] == "spark" and r["id"].endswith(("-spark", "-dark")):
            r["basis"] = heat_basis("dark" if r["id"].endswith("-dark") else "spark", ref)
            # session 10000 (chain 701, done-line request 580): a held row carries no figure, the fleet's heat rate either
            # (the board's own check counts heat_ref among a row's figures: nyiso-spark and isone-spark failed it)
            if ref and r.get("status") == "ok":
                r["heat_ref"] = ref["coal" if r["id"].endswith("-dark") else "natural_gas"]
    for (entity, kind), d in sorted(daily.items()):
        iso, node = entity.split(":", 1)
        if kind != "da" or node == MAIN.get(iso) or node.startswith("LZ_") or iso not in ISO or ISO[iso][0] in held:
            continue
        grid = ISO[iso][0]
        da = col(d, "mean")
        si = spark_inputs(da, gas)
        b.add("spark", f"{entity}|spark", f"{grid} {HUB_WORDS.get(node, node)}", "USD/MWh", "D", spark(da, gas), at=spark_at(iso), code=node,
              tags=dict(grid=grid, scope="all"), formula=spark_formula(iso, auctions, texas), source="the hub's day-ahead row and Henry Hub",
              extra=dict(dict(inputs=si) if si else {}, basis=heat_basis("spark", ref), **({"heat_ref": ref["natural_gas"]} if ref else {})))
    for grid, status, note in (("MISO", "paused", MISO_NOTE), ("PJM", "licensed", PJM_NOTE)):
        b.grey("spark", f"{grid}|spark", f"{grid} spark and dark spreads", status, note, tags=dict(grid=grid), unit="USD/MWh")
    build_hubspreads(b, daily)
    g, d = fuels.get("eia:EER_EPMRU_PF4_RGC_DPG", {}), fuels.get("eia:EER_EPD2DXL0_PF4_RGC_DPG", {})
    ci = crack_inputs(g, d, fuels.get("eia:wti_cushing", {}))
    b.add("oilspreads", "erw:crack_321_gulf_coast", "3-2-1 crack spread", "USD/bbl", "D", crack(g, d, fuels.get("eia:wti_cushing", {})), at="Gulf Coast products, WTI", formula=FORMULAS["crack_gc"], source="EIA's daily spot prices",
          extra=dict(inputs=ci) if ci else None)
    g, d = fuels.get("eia:EER_EPMRU_PF4_Y35NY_DPG", {}), fuels.get("eia:EER_EPD2DXL0_PF4_Y35NY_DPG", {})
    ci = crack_inputs(g, d, fuels.get("eia:brent", {}))
    b.add("oilspreads", "erw:crack_321_new_york", "3-2-1 crack spread", "USD/bbl", "D", crack(g, d, fuels.get("eia:brent", {})), at="New York Harbor products, Brent", formula=FORMULAS["crack_ny"], source="EIA's daily spot prices",
          extra=dict(inputs=ci) if ci else None)


def off_hours(d, tz):
    """The off-peak hours of a local day as trader_view.py counts them: every hour of a weekend
    day or NERC holiday (23 or 25 on the days the clocks change), the day less its 16 on-peak hours otherwise."""
    day = dt.date.fromisoformat(d[:10])
    a = dt.datetime(day.year, day.month, day.day, tzinfo=ZoneInfo(tz))
    b = a + dt.timedelta(days=1)
    n = round((b.astimezone(dt.timezone.utc) - a.astimezone(dt.timezone.utc)).total_seconds() / 3600)
    work = day.weekday() < 5 and day not in pb.nerc_holidays([day.year])
    return n - 16 if work else n


def build_week(log):
    """The week's table and spikes the markets page showed, from iso_trader_daily and iso_rt_top_intervals (no MISO).
    Session 247: without either table on this machine no week is built (two empty lists), and page_keep.py keeps the
    held week and spikes."""
    if not (here("iso_trader_daily") and here("iso_rt_top_intervals")):
        log("  the week: iso_trader_daily or iso_rt_top_intervals is not on this machine; no week built (page_keep.py keeps the held one)")
        return [], []
    t = pb.read_table("iso_trader_daily")
    t = t[t["market"].isin(ISO)]
    means = ["da_mean_usd", "da_onpeak_mean_usd", "da_offpeak_mean_usd", "da_rt_spread_mean_usd", "implied_heat_rate"]
    out = []
    # Session 10000 (chain 701, data request 13 of docs/state/data_requests_five_tools.md, the board audit): a grid the
    # license holds (ls.held_grids(): NYISO and ISO-NE) has no week line and no spike in the file. Until now the page
    # stripped them on the server, but the file is in the public repository: 20 week lines and 20 spikes of theirs
    held_now = ls.held_grids()
    for iso, (grid, tz) in ISO.items():
        if grid in held_now:
            log(f"  the week, {grid}: held by its license; no week line")
            continue
        rows = t[t["market"] == iso]
        days = sorted(set(rows["ts_utc"]))
        if len(days) < 7:
            log(f"  the week, {grid}: {len(days)} days held, a week needs 7")
            continue
        by = {(e, v, ts): float(x) for e, v, ts, x in zip(rows["entity"], rows["variable"], rows["ts_utc"], rows["value"])}
        days_of = {v: sorted(set(rows.loc[rows["variable"] == v, "ts_utc"])) for v in set(rows["variable"])}
        week_of = lambda v: days_of.get(v, [])[-7:]          # noqa: E731
        prev_of = lambda v: days_of.get(v, [])[-14:-7]       # noqa: E731

        def wmean(e, v, ds):
            vals = [by[(e, v, d)] for d in ds if (e, v, d) in by]
            need = 1 if v == "da_onpeak_mean_usd" else len(ds)
            if not (len(ds) == 7 and len(vals) >= max(need, 1)):
                return None
            if v == "da_offpeak_mean_usd":
                # the trader view audit of 26 November, finding 3, decided by chain 795 on 29 November 2026: the off-peak week
                # is the mean of its hours (a weekend day's 24 hours count three times a weekday's 8), not of its daily means
                w = [off_hours(d, tz) for d in ds]
                return sum(x * k for x, k in zip(vals, w)) / sum(w)
            return sum(vals) / len(vals)
        last = days[-1]
        for entity in sorted(set(rows["entity"]), key=lambda e: (e.split(":", 1)[1] != MAIN[iso], HUB_WORDS.get(e.split(":", 1)[1], e))):
            node = entity.split(":", 1)[1]
            item = dict(hub=slug(entity), grid=grid, label=f"{grid} {HUB_WORDS.get(node, node)}", code=node, means={})
            if (entity, "da_mean_usd", last) in by:
                item["last_da"] = dict(t=last[:10], v=round(by[(entity, "da_mean_usd", last)], 4))
            for v in means:
                a, p = wmean(entity, v, week_of(v)), wmean(entity, v, prev_of(v))
                if a is not None:
                    item["means"][v] = dict(v=round(a, 4), ch=None if p is None else round(a - p, 4), end=week_of(v)[-1][:10])
            for v, fn, name in (("da_rt_spread_max_usd", max, "max_spread"), ("hours_rt_over_da_50", sum, "hours50")):
                vals = [by.get((entity, v, d)) for d in week_of(v)]
                if len(vals) == 7 and all(x is not None for x in vals):
                    item[name] = dict(v=round(fn(vals), 4), start=week_of(v)[0][:10], end=week_of(v)[-1][:10])
            vols = [(d, by[(entity, "da_volatility_30d_usd", d)]) for d in days if (entity, "da_volatility_30d_usd", d) in by]
            if vols:
                item["vol"] = dict(t=vols[-1][0][:10], v=round(vols[-1][1], 4))
            out.append(item)
    top = pb.read_table("iso_rt_top_intervals")
    top = top[top["market"].isin([m for m, (g, _) in ISO.items() if g not in held_now])]   # session 10000: no held grid's spike
    spikes = [dict(hub=slug(e), grid=ISO[m][0], label=f"{ISO[m][0]} {HUB_WORDS.get(e.split(':', 1)[1], e.split(':', 1)[1])}", code=e.split(":", 1)[1], t=ts, v=round(float(x), 4), tz=ISO[m][1], freq=f)
              for e, m, ts, x, f in zip(top["entity"], top["market"], top["ts_utc"], top["value"], top["freq"])]
    spikes.sort(key=lambda r: (-r["v"], r["t"]))
    return out, spikes


GROUPS = [
    # session 1611: extremes, a column of the day's high and low hour (the rows' "ext")
    dict(id="power", title="Power, by hub and zone", extremes=True, filters=[
        dict(key="grid", label="Grid", options=[["all", "All grids"], ["ERCOT", "ERCOT"], ["CAISO", "CAISO"], ["NYISO", "NYISO"], ["ISO-NE", "ISO-NE"], ["SPP", "SPP"], ["MISO", "MISO"], ["PJM", "PJM"]], default="all"),
        dict(key="market", label="Market", options=[["all", "Both"], ["da", "Day-ahead"], ["rt", "Real time"]], default="all"),
        dict(key="scope", label="Show", options=[["main", "Main hubs"], ["all", "Every hub and zone"]], default="main", inclusive=True)]),
    dict(id="peak", title="Power, on-peak and off-peak", filters=[
        dict(key="market", label="Market", options=[["all", "Both"], ["da", "Day-ahead"], ["rt", "Real time"]], default="da"),
        dict(key="measure", label="Measure", options=[["all", "All"], ["peak", "On-peak"], ["offpeak", "Off-peak"], ["spread", "On-peak less off-peak"]], default="all")]),
    dict(id="spark", title="Spark and dark spreads, by grid", filters=[
        dict(key="grid", label="Grid", options=[["all", "All grids"], ["ERCOT", "ERCOT"], ["CAISO", "CAISO"], ["NYISO", "NYISO"], ["ISO-NE", "ISO-NE"], ["SPP", "SPP"]], default="all"),
        # session 1606: the spark spread at every public hub, behind the same Show filter the power groups have
        dict(key="scope", label="Show", options=[["main", "Main hubs"], ["all", "Every hub"]], default="main", inclusive=True)]),
    # session 1606: hub less hub, within a grid and across two
    dict(id="hubspread", title="Hub spreads, within and across grids", filters=[
        dict(key="market", label="Market", options=[["da", "Day-ahead"], ["rt", "Real time"], ["all", "Both"]], default="da"),
        dict(key="scope", label="Show", options=[["all", "All"], ["within", "Within a grid"], ["across", "Across grids"]], default="all")]),
    dict(id="da_rt", title="Day-ahead minus real time, by hub", filters=[
        dict(key="grid", label="Grid", options=[["all", "All grids"], ["ERCOT", "ERCOT"], ["CAISO", "CAISO"], ["NYISO", "NYISO"], ["ISO-NE", "ISO-NE"], ["SPP", "SPP"]], default="all"),
        dict(key="scope", label="Show", options=[["main", "Main hubs"], ["all", "Every hub and zone"]], default="main", inclusive=True)]),
    dict(id="battery", title="Battery spread, by hub", filters=[
        dict(key="grid", label="Grid", options=[["all", "All grids"], ["ERCOT", "ERCOT"], ["CAISO", "CAISO"], ["NYISO", "NYISO"], ["ISO-NE", "ISO-NE"], ["SPP", "SPP"]], default="all"),
        dict(key="market", label="Market", options=[["da", "Day-ahead"], ["rt", "Real time"]], default="da"),
        dict(key="scope", label="Show", options=[["main", "Main hubs"], ["all", "Every hub and zone"]], default="main", inclusive=True)]),
    dict(id="as", title="Ancillary services, day-ahead", filters=[
        dict(key="grid", label="Grid", options=[["all", "All grids"], ["ERCOT", "ERCOT"], ["CAISO", "CAISO"], ["NYISO", "NYISO"], ["SPP", "SPP"]], default="ERCOT")]),
    dict(id="gas", title="Natural gas", curve=True, filters=[]),
    # session 1602: the week's storage and the month's LNG exports, volumes beside the prices
    dict(id="gasflows", title="Natural gas in storage and LNG exports", filters=[
        dict(key="kind", label="Show", options=[["storage", "Gas in storage, weekly"], ["lng_price", "LNG export price, monthly"], ["lng_volume", "Exports and imports, monthly"], ["all", "Everything"]], default="storage")]),
    # session 1117: natural gas prices by sector and state, monthly (EIA)
    dict(id="gasprices", title="Natural gas by sector and state, monthly", filters=[
        dict(key="sector", label="Sector", options=[["all", "All sectors"], ["citygate", "Citygate"], ["residential", "Homes"], ["commercial", "Commercial"], ["industrial", "Industrial"], ["electric_power", "Electric power"]], default="all"),
        dict(key="area", label="Area", options=[["us", "United States"], ["state", "States"], ["all", "All"]], default="us")]),
    dict(id="crude", title="Crude oil", curve=True, filters=[
        dict(key="kind", label="Show", options=[["daily", "Daily benchmarks"], ["first_purchase_price", "First purchase, monthly"], ["landed_cost", "Landed cost, monthly"], ["fob_cost", "F.O.B. cost, monthly"],
                                                 ["refiner_acquisition_cost", "Refiner acquisition cost, monthly"], ["all", "Everything"]], default="daily")]),
    dict(id="products", title="Refined products, spot", curve=True, filters=[]),
    dict(id="oilspreads", title="Oil spreads", filters=[]),
    # session 1607: the gas spreads, by the month
    dict(id="gasspreads", title="Gas spreads, monthly", filters=[]),
    # session 1117: the World Bank's monthly energy benchmarks
    dict(id="world", title="World energy benchmarks, monthly", filters=[
        dict(key="kind", label="Show", options=[["all", "All"], ["crude", "Crude oil"], ["coal", "Coal"], ["gas", "Natural gas and LNG"]], default="all")]),
    dict(id="retailfuel", title="Retail gasoline and diesel, weekly", filters=[
        dict(key="product", label="Fuel", options=[["gasoline", "Gasoline"], ["diesel", "Diesel"], ["all", "Both"]], default="gasoline"),
        dict(key="area", label="Area", options=[["region", "Regions"], ["state", "States"], ["city", "Cities"], ["all", "All"]], default="region")]),
    # session 1117: heating oil and propane, weekly in the heating season (EIA)
    dict(id="heating", title="Heating oil and propane, weekly", filters=[
        dict(key="product", label="Fuel", options=[["heating_oil", "Heating oil"], ["propane", "Propane"], ["all", "Both"]], default="all"),
        dict(key="process", label="Price", options=[["residential", "Residential"], ["wholesale", "Wholesale"], ["all", "Both"]], default="residential"),
        dict(key="area", label="Area", options=[["us", "United States"], ["region", "Regions"], ["state", "States"], ["all", "All"]], default="us")]),
    dict(id="retailpower", title="Retail electricity by state, monthly", filters=[
        dict(key="sector", label="Sector", options=[["ALL", "All sectors"], ["RES", "Residential"], ["COM", "Commercial"], ["IND", "Industrial"]], default="ALL"),
        dict(key="area", label="Area", options=[["us", "United States"], ["division", "Census divisions"], ["state", "States"], ["all", "All"]], default="state")]),
    dict(id="plantfuel", title="Coal and gas delivered to power plants, monthly", filters=[
        dict(key="fuel", label="Fuel", options=[["coal", "Coal, USD/MMBtu"], ["coal_ton", "Coal, USD/short ton"], ["gas", "Natural gas, USD/MMBtu"], ["coal_spot", "Coal spot by basin"]], default="coal"),
        dict(key="area", label="Area", options=[["us", "United States"], ["division", "Census divisions"], ["state", "States"], ["all", "All"]], default="all")]),
    dict(id="metals", title="Uranium and battery metals, monthly", filters=[]),
    dict(id="rates", title="US Treasury yields", filters=[]),
    dict(id="carbon", title="Carbon and credits", filters=[]),
    # session 1604: the costs a large load in ERCOT reads beside the prices
    dict(id="costs", title="Delivery charges and transmission peaks", filters=[]),
    dict(id="other", title="Capacity and equities", filters=[]),
]


def build(log):
    b = Board()
    holidays = pb.nerc_holidays(range(2018, dt.date.today().year + 2))
    log("hourly prices:")
    store = hourly_store(log)
    daily = build_power(b, store, holidays, log)
    build_nodes(b, log)          # session 1601
    build_adders(b, holidays, log)
    build_as(b, holidays, log)
    fuels, us_coal = build_fuels(b, log)
    build_more_oil(b, log)       # session 1603
    build_costs(b, log)          # session 1604
    build_world(b, log)          # session 1117
    build_materials(b, log)      # session 8014 (chain 581, part E)
    build_gas_prices(b, log)
    build_gasflows(b, log)       # session 1602
    build_heating(b, log)
    build_spreads(b, daily, fuels, us_coal)
    build_fuel_spreads(b, fuels, log)    # session 1607
    week, spikes = build_week(log)
    return b, week, spikes


def write_site(b, week, spikes, site_dir, built, log):
    data_dir, s_dir, h_dir = os.path.join(site_dir, "data"), os.path.join(site_dir, "public", "board", "s"), os.path.join(site_dir, "public", "board", "h")
    for d in (data_dir, s_dir, h_dir):
        os.makedirs(d, exist_ok=True)
    order = {g["id"]: i for i, g in enumerate(GROUPS)}
    rows = sorted(b.rows, key=lambda r: order[r["group"]])       # stable: a group's rows keep the order they were added in
    sources = sorted({r["source"] for r in rows if r.get("source")})
    rows = [dict(r, source=sources.index(r["source"])) if r.get("source") else r for r in rows]     # a source is written once, and a row points at it
    board = dict(built=built, sources=sources, heat_rate=HEAT_RATE, coal_heat_rate=COAL_HEAT_RATE, gas_back_days=GAS_BACK, slack_days=SLACK, groups=GROUPS, rows=rows, week=week, spikes=spikes)
    if b.heat_ref:
        board["heat_ref"] = b.heat_ref      # session 1606
    with open(os.path.join(data_dir, "board.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(board, f, separators=(",", ":"))
        f.write("\n")
    for kind, folder, files in (("series", s_dir, b.series), ("hourly", h_dir, b.hourly)):
        keep = set()
        for rid, body in files.items():
            keep.add(rid + ".json")
            with open(os.path.join(folder, rid + ".json"), "w", encoding="utf-8", newline="\n") as f:
                json.dump(body, f, separators=(",", ":"))
        for old in os.listdir(folder):
            if old.endswith(".json") and old not in keep:
                os.remove(os.path.join(folder, old))      # a row that left the board leaves its file: the folder is this builder's own output
        log(f"  {kind}: {len(files)} files in {os.path.relpath(folder, ROOT)}")
    held = [r for r in rows if r["status"] == "ok"]
    log(f"  board.json: {len(rows)} rows, {len(held)} with values, {len(rows) - len(held)} placeholders; the week: {len(week)} hubs, {len(spikes)} spikes")
    return board


def main(argv=None):
    ap = argparse.ArgumentParser(description="the price board's site files")
    ap.add_argument("--site-dir", default=SITE, help="write under this folder (default: site/)")
    args = ap.parse_args(argv)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"board_page_{run_id}.log"))
    del ABSENT[:]
    b, week, spikes = build(log)
    board = write_site(b, week, spikes, args.site_dir, ip.utc_iso(pd.Timestamp.now(tz="UTC")), log)
    held = sum(1 for r in board["rows"] if r["status"] == "ok")
    for t in ABSENT:
        log(f"  {t}: not on this machine; its rows are not built (page_keep.py keeps the held ones)")
    print(f"board: {len(board['rows'])} rows ({held} with values), {len(b.series)} series files, {len(b.hourly)} hourly files"
          + (f"; not on this machine, their rows not built: {', '.join(ABSENT)}" if ABSENT else ""))
    log.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
