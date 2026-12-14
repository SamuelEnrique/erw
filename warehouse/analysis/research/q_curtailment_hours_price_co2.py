"""Research answer: the hours in which CAISO curtailed wind or solar, with the day-ahead price and the CO2 rate of those hours beside the other hours.

Chain 910 (session 23029), for the people who decide where and when to run a flexible load. Three series are set side by
side, hour by hour, and each is read by the answer that already reads it, so that there is one definition of each. The
curtailment hours are those of the curtailment-hours answer (q_caiso_curtailment_hours.compute, asked here for the same
period: caiso_curtailment_intervals summed into clock hours of Pacific standard time, UTC-8 all year, an hour counted
when its curtailed energy is above zero or above a threshold the question names; every Pacific day of the period held).
The price is CAISO's day-ahead hourly price as the flat-load answer reads it (q_flat_load_dollars_tons._prices: the plain
mean of SP15 and NP15, iso_hub_prices_history first and iso_dam_hub_prices only where the history lacks the hour; one of
the two hubs alone when the question names it for the price). The
CO2 rate is the grid's average rate in the hour as that answer reads it (carbon_intensity_hourly, eia930:CISO,
intensity_demand: EIA-930's CO2 of the electricity consumed over demand, kg per MWh). The period is a calendar year
named, or the twelve whole months to the latest whole month all three series hold, on Pacific standard time (the
flat-load answer's year is on the UTC clock). Only hours that hold all three are compared, and their count is on the
card: the price must be held in 99 percent of the period's hours; the rate in 99 percent, or, because EIA-930's rate for
California is held for 98.3 percent of 2025's hours, in at least the 95 percent the flat-load answer asks of the same
series, said on the card. No hour is filled. The file holds one row for each hour of the day. A load of a stated MW is
priced and given its tons in the curtailment hours beside the same MW in every hour compared. Tons are at the grid's
average rate; EPA AVERT's marginal rate is added beside it only when the question asks (research_marginal, the one reader
of that table), with its caveats. A load that runs in curtailment hours is not shown to use the energy that was
curtailed: CAISO publishes one figure for its whole system and nothing says where on the grid a curtailment was. Day-ahead
energy only: no real-time price, no transmission, capacity, delivery or ancillary charge. ERCOT has no curtailment table
in the warehouse and SPP's is daily: both are refused by name.
"""

import datetime as dt
import os
import re

import pandas as pd

import q_caiso_curtailment_hours as hours_answer
import q_flat_load_dollars_tons as flat_load
import research_marginal
from research_common import NoData, callout, do_file, fmt, table_line

NAME = "curtailment_hours_price_co2"
TITLE = "THE HOURS CAISO CURTAILED WIND OR SOLAR: THEIR DAY-AHEAD PRICE AND CO2 RATE"
ASKS = ("In the clock hours in which CAISO curtailed wind or solar, over a year named or the last twelve whole months: what was the day-ahead price and "
        "the grid's average CO2 rate against the other hours, what would a load of a stated MW have paid and carried in those hours against the same "
        "load in every hour, and at which hours of the day does the curtailment fall?")
EXAMPLE = "In the hours CAISO curtailed solar or wind in 2025, what was the day-ahead price and the grid's CO2 rate, against the other hours?"
# what the question must hold beside curtailment: a word of time (the hours, or "when"), and a price, a cost or CO2 word, or the hours of the day
MEASURE_WORDS = ("price", "co2", "carbon", "emission", " cost", "paid", " pay", "dollar", " tons", "tonnes", " bill", "spend", " usd ",
                 "hour of the day", "hours of the day", "hour of day", "hours of day", "time of day", "times of day")
# Five groups, the first written twice. engine.pick gives a question to the answer with the most groups, and the first of two that tie. "In the
# hours when CAISO curtailed solar, what was the price?" holds every word of the curtailment-hours answer's four groups, which refuses it for its
# price; this answer, later in the engine's list, takes such a question only with a group more. The count questions stay with that answer (AVOID).
# chain 910 (session 23035, the fourth thirty's fa08): "how much wind did the Southwest Power Pool curtail between midnight and 6 a.m." names
# hours by the clock and no word of the groups below: it was taken by no answer. A clock word now counts as a word of time and of the hours
# of the day, so the question comes here and is refused by name (SPP's table is daily; for CAISO one named hour or run of hours is not given)
CLOCK_WORDS = ("midnight", " noon ", "midday", " a m ", " p m ", " am ", " pm ", "overnight", "at night", "in the morning", "in the evening",
               "in the afternoon")
MEASURE_WORDS = MEASURE_WORDS + CLOCK_WORDS
MATCH = [("curtail",), ("caiso", "california", "spp", "southwest power pool", "ercot", "texas"),      # SPP, ERCOT and Texas are taken and refused by name
         ("hour", " when ", " while ", "during", "whenever", " times ") + CLOCK_WORDS, MEASURE_WORDS, ("curtail",)]
# a count of hours is the curtailment-hours answer's question (with a price beside it, that answer refuses it by name, as before this one existed);
# a battery is the battery answers'; a delivered or retail price is nobody's here
AVOID = ("how many hours", "how many clock hours", "how many of the hours", "in how many", "number of hours", "number of clock hours", "count of hours",
         "count the hours", "count of clock hours", "count the clock hours", "share of hours", "share of the hours", "percent of hours",
         "percent of the hours", "fraction of hours", "fraction of the hours", "forecast", "batter", "storage", "retail", "tariff", "delivered")
PLACES = {"caiso", "california", "spp", "southwest power pool", "ercot", "texas", "los angeles", "san diego", "san francisco"}      # all but CAISO refused by name
COVERS = {"price", "cost", "pay", "load", "emission", "carbon intensit", "bill", "spend"}
TAKES_QUESTION = True
ANY_YEAR = True
CONDITIONS_READ = hours_answer.CONDITIONS_READ      # a threshold in MWh or MW, read as the curtailment-hours answer reads it
# the marginal table is read only when the question asks for a marginal rate, through its one reader (research_marginal)
TABLES = ["caiso_curtailment_intervals", "iso_hub_prices_history", "iso_dam_hub_prices", "carbon_intensity_hourly", research_marginal.TABLE]
READS = {"iso_hub_prices_history": ["CAISO"], "iso_dam_hub_prices": ["CAISO"]}
GRID = "CAISO"
HUB_NAMED = {" sp15 ": ("TH_SP15_GEN-APND", "SP15"), " np15 ": ("TH_NP15_GEN-APND", "NP15")}      # one hub named for the price: that hub's price alone
PRICE_FLOOR = 0.99      # the share of the period's hours that must hold a price at both hubs
RATE_FLOOR = flat_load.FLOOR      # 0.95: the flat-load answer's floor for the same rate series, used when the rate is under 99 percent
CSV_NAME = "erw_2026_research_curtailment_hours_price_co2.csv"
MONTHS = hours_answer.MONTHS
THRESHOLD = re.compile(rf"\b(?:more than|above|over|greater than|larger than|bigger than|exceed(?:ed|ing|s)?|in excess of|at least|no less than)\s+"
                       rf"{hours_answer.NUM}\s*{hours_answer.UNIT}\b|\b{hours_answer.NUM}\s*{hours_answer.UNIT}\s+or (?:more|larger|greater|above)\b")
BELOW = re.compile(rf"\b(?:less than|below|under|smaller than|at most|no more than|fewer than)\s+{hours_answer.NUM}\s*{hours_answer.UNIT}\b")
SIZE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:-\s*)?(mwh|mw|megawatt[ -]hours?|megawatts?|gwh|gw|gigawatt[ -]hours?|gigawatts?)\b")
LOAD_WORDS = (" load", "data center", "datacenter", "data centre", "electrolyz", "electrolys", " facility", " plant ", " factory", " consumer",
              " customer", " buyer", " user", " miner", " mining", " campus")
# a place inside California: CAISO's record is one figure for its whole system ("the hours where CAISO curtailed" names no place)
INSIDE = (" county", " counties", " zone ", " zones ", " zonal ", " node ", " nodes ", " nodal ", " pnode", " zp26 ", " substation",
          " northern california ", " southern california ", " central california ", " central valley ", " bay area ", " los angeles ", " san diego ",
          " san francisco ", " sacramento ", " kern ", " imperial ", " riverside ", " fresno ", " where in ", " where on ", " which part", " which area",
          " which region", " which place", " by place", " by location", " by area", " by region", " local area")
HELD_WORDS = ("curtailment is held for CAISO by hour (caiso_curtailment_intervals) and for the Southwest Power Pool by day, by balancing authority area "
              "(spp_curtailment_daily)")
BY_HOUR = ("hour of the day", "hours of the day", "hour of day", "hours of day", "time of day", "times of day", "which hour", "what hour")
CLOCK_HOUR = re.compile(r"\b\d{1,2}\s*(?:a\.?\s?m\.?|p\.?\s?m\.?)(?![a-z])|\bnoon\b|\bmidnight\b|\bmidday\b|\bhour (?:starting|beginning|ending)\b|\b\d{1,2}:\d\d\b|"
                        r"o'?clock")
USD_WORDS = ("paid", " pay", "cost", "dollar", " bill", "spend", "price", " usd ")
CO2_WORDS = (" tons", "tonnes", "co2", "carbon", "emission")
MARGINAL_HERE = ("In an hour with curtailed wind or solar the true marginal rate is near zero wherever a load can reach the curtailed energy, and AVERT's "
                 "fossil-only rate does not see it, so the marginal tons of the curtailment hours are an upper reading.")


def _words(question):
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", (question or "").lower())).strip() + " "


def read_question(question):
    """What the question asks, or NoData naming what this answer does not give. Returns a dict: fuels (["solar"], ["wind"] or both), threshold
    (the question's own words for it, or ""), period (("year", Y) or ("last12", None)), mw (a load's MW, or None), asked (["price"], ["co2"] or
    both), by_hour (the hours of the day are asked), marginal (a marginal rate is asked)."""
    t = re.sub(r"(?<=\d),(?=\d)", "", (question or "").lower())
    w = _words(t)
    if " ercot " in w or " texas " in w:
        raise NoData("the question names ERCOT, and no curtailment table is held for it (ERCOT publishes no figure of the wind or solar it curtailed "
                     f"that the warehouse holds); {HELD_WORDS}; this answer reads CAISO's hours")
    if " spp " in w or " southwest power pool " in w:
        raise NoData("the question names the Southwest Power Pool, whose curtailment table (spp_curtailment_daily) is daily, by balancing authority "
                     "area: it holds no hour to set beside an hourly price or CO2 rate; this answer reads CAISO's hours, and the Southwest Power "
                     "Pool's curtailed MWh by year or month are the yearly curtailment answer's (\"How much wind and solar did the Southwest Power "
                     "Pool curtail in 2025, in MWh?\")")
    inside = next((k.strip() for k in INSIDE if k in w), None)
    hubs = [v for k, v in HUB_NAMED.items() if k in w]
    if inside or len(hubs) > 1:
        raise NoData(f"the question names a place inside California ({inside or 'SP15 and NP15, one against the other'}); CAISO's curtailment record "
                     "is one figure for its whole system (the table holds one entity, caiso:ISO) and does not say where on the grid a curtailment "
                     "was, so this answer gives CAISO as a whole and no county, zone or node. Its price is the plain mean of SP15 and NP15, or one "
                     "of the two hubs when the question names one for the price")
    rt = re.search(r" (real time|realtime|rtm|rt|spot|15 minute|five minute|5 minute) ", w)
    if rt:
        raise NoData(f"the question asks for {rt.group(1)} prices; this answer sets the curtailment hours beside CAISO's day-ahead hourly price and "
                     "reads no real-time price")
    if re.search(r" negative | below zero | under zero | less than zero ", w):
        raise NoData("the question asks about prices below zero; this answer gives the mean day-ahead price and the mean CO2 rate of the curtailment "
                     "hours beside the other hours, and does not count hours by their price")
    stat = re.search(r" (median|percentile|quartile) | (lowest|highest|minimum|maximum|cheapest|dearest) (?:day ahead |hourly |energy |average |mean )*"
                     r"(?:price|rate|co2|carbon|cost) ", w)
    if stat:
        raise NoData(f"the question asks for a {stat.group(1) or stat.group(2)} figure; this answer gives means over the curtailment hours and over the "
                     "other hours")
    for keys, why in hours_answer.NOT_GIVEN[:1]:      # a reason for the curtailment: every reason is counted together, as in that answer
        if any(k in w for k in keys):
            raise NoData(why)
    if any(k in w for k in hours_answer.NOT_GIVEN[1][0]):
        raise NoData("the question asks for a run of hours or for hours a day; this answer compares the clock hours with curtailment and the other "
                     "hours of a year or of the last twelve whole months, and gives the 24 hours of the day")
    if any(k in w for k in (" worth ", " value of ", " of generation ", " of output ", " of production ", " lost revenue ")):
        raise NoData("the question asks what the curtailed energy was worth, or for a share of output; this answer gives the day-ahead price and the "
                     "CO2 rate of the hours with curtailment, not a value of the energy curtailed")
    clock = CLOCK_HOUR.search(t)
    if clock:
        raise NoData(f"the question names an hour of the day ({clock.group(0).strip()}); this answer gives the 24 hours of the day in its file and "
                     "leads with the hours that hold the most curtailed MWh, and does not answer for one named hour")
    if BELOW.search(t):
        raise NoData("the question asks for the hours below a threshold; this answer counts the hours with curtailment above zero, or above a "
                     "threshold in MWh or MW")
    m = THRESHOLD.search(t)
    threshold = m.group(0) if m else ""
    rest = t.replace(threshold, " ") if threshold else t
    sizes = [(float(v) * (1000 if u.startswith("g") else 1), u) for v, u in SIZE.findall(rest)]
    energy = [s for s in sizes if s[1].endswith("h") or "hour" in s[1]]
    power = sorted({s[0] for s in sizes if s not in energy})
    if energy:
        raise NoData("the question names an amount of energy this answer does not read (a threshold is read after \"more than\" or \"at least\"; a load "
                     "is read in MW)")
    if len(power) > 1:
        raise NoData("the question names more than one size in MW; this answer reads one load, and one threshold after \"more than\" or \"at least\"")
    mw = None
    if power:
        if not any(k in w for k in LOAD_WORDS):
            raise NoData(f"the question names {power[0]:,.0f} MW and no load: this answer reads a load's MW (\"a 50 MW load\"), or a threshold on the "
                         "curtailment after \"more than\" or \"at least\"")
        if power[0] <= 0:
            raise NoData("the question names a load of zero MW")
        mw = power[0]
    rest = SIZE.sub(" ", rest)
    q = _words(rest)
    span = flat_load.SPAN_NOT_READ.search(q)
    if span:
        raise NoData(f"the question names a span this answer does not read ({span.group(1)}); it reads a calendar year named, or the last twelve "
                     "whole months")
    mon = "|".join(MONTHS)
    if re.search(rf"\b(?:{mon})\b", re.sub(r"\bmay\b(?! (?:19|20)\d\d)", " ", q)):
        raise NoData("the question names a month; this answer reads a calendar year named, or the last twelve whole months")
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    months_back = re.search(r"\b(?:last|past|previous|trailing|latest) (\w+) months\b", q)
    if months_back and months_back.group(1) not in ("twelve", "12"):
        raise NoData(f"the question asks for the last {months_back.group(1)} months; this answer reads a calendar year named, or the last twelve whole "
                     "months")
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one calendar year, or the last twelve whole months")
    if years and months_back:
        raise NoData("the question names a year and the last twelve months; this answer reads one or the other")
    solar, wind = " solar " in w or "photovoltaic" in w, " wind " in w
    fuels = ["solar"] if solar and not wind else ["wind"] if wind and not solar else ["solar", "wind"]
    padded = " " + re.sub(r"[^a-z0-9$]+", " ", t) + " "
    asked = [k for k, keys in (("price", USD_WORDS), ("co2", CO2_WORDS)) if any(x in padded for x in keys) or (k == "price" and "$" in padded)]
    by_hour = any(k in w for k in BY_HOUR)
    if hubs and "price" not in asked:
        asked = ["price"] + asked      # a hub is named: its price is asked
    # a question about the hours of the day that names neither a price nor CO2 is answered with the hours alone (the paragraph holds the rest)
    return {"fuels": fuels, "threshold": threshold, "period": ("year", years[0]) if years else ("last12", None), "mw": mw,
            "asked": asked or ([] if by_hour else ["price", "co2"]), "by_hour": by_hour, "marginal": research_marginal.asked(question),
            "hub": hubs[0] if hubs else None}


def _what(fuels):
    return "wind or solar" if len(fuels) == 2 else fuels[0]


def _hours_question(period_words, rq):
    """The question put to the curtailment-hours answer: the same fuels and the same threshold, in that answer's own wording."""
    of = f"{rq['threshold']} of " if rq["threshold"] else ""
    return f"In how many hours{' ' + period_words if period_words else ''} was CAISO curtailing {of}{_what(rq['fuels'])}?"


def _month_name(y, m):
    return f"{MONTHS[m - 1].title()} {y}"


def _ask_hours(in_dir, period_words, rq, memo):
    """The curtailment-hours answer's (rows, meta) for a period in its own words; asked once (each asking reads the table)."""
    if period_words not in memo:
        memo[period_words] = hours_answer.compute(in_dir, _hours_question(period_words, rq))
    return memo[period_words]


def _curtailment(in_dir, rq, start, end, memo):
    """(the curtailment-hours answer's rows for the Pacific standard time span [start, end), its meta): that answer asked once for each calendar
    year the span touches (a whole year, or a year so far, and where neither is held whole the months themselves), its rows kept for the span.
    It refuses a period whose Pacific days are not all held, and so does this."""
    rows, meta = [], None
    for y in range(start.year, (end - dt.timedelta(hours=1)).year + 1):
        a, b = max(start, dt.datetime(y, 1, 1)), min(end, dt.datetime(y + 1, 1, 1))
        whole_year = (a, b) == (dt.datetime(y, 1, 1), dt.datetime(y + 1, 1, 1))
        got = None
        for words in ([f"of {y}"] if whole_year else [f"of {y}", f"of {y} so far"]):
            try:
                r, m = _ask_hours(in_dir, words, rq, memo)
            except NoData as exc:
                if whole_year and "is not held for every day" in str(exc):      # a year named, or a whole year of the twelve months
                    raise NoData(str(exc).split("; of ")[0] + "; this answer reads a calendar year held whole, or, with no year named, the last "
                                 "twelve whole months") from None
                if whole_year:
                    raise
                continue
            if dt.datetime.strptime(m["start"], "%Y-%m-%d") <= a and dt.datetime.strptime(m["end"], "%Y-%m-%d") >= b:
                got = (r, m)
                break
        if got is None:      # neither the year nor the year so far covers the part asked: its months, one by one
            r, m = [], None
            mo = a
            while mo < b:
                try:
                    r1, m = _ask_hours(in_dir, f"of {_month_name(mo.year, mo.month)}", rq, memo)
                except NoData as exc:
                    if "lists no interval" not in str(exc):
                        raise
                    r1 = []
                r += r1
                mo = hours_answer.month_span(mo.year, mo.month)[1]
            got = (r, m)
        lo, hi = a.strftime("%Y-%m-%d %H:00"), b.strftime("%Y-%m-%d %H:00")
        rows += [x for x in got[0] if lo <= x["hour_pst"] < hi]
        meta = got[1] or meta
    return rows, meta


def _hubs(rq):
    """The hubs the price is read at: CAISO's two main hubs as the flat-load answer lists them, or the one the question names."""
    return [h for h in flat_load.HUBS[GRID] if rq["hub"] is None or h[1] == rq["hub"][0]]


def _prices(in_dir, a, b, rq):
    """({hour: the day-ahead price}, the newest read of the rows by table, hub-hours by table). With no hub named, the flat-load answer's own
    figure (the plain mean of SP15 and NP15, an hour kept when both hold it); with one named, that hub's rows through the same reader."""
    if rq["hub"] is None:
        price, reads, counts = flat_load._prices(GRID, in_dir, a, b)
        return price.to_dict(), reads, counts
    (market, node), = _hubs(rq)
    d = flat_load._hub_rows(GRID, market, node, in_dir, a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ"))
    reads = {t: g["retrieved_at"].max() for t, g in d.groupby("table")}
    counts = {t: len(g) for t, g in d.groupby("table")}
    return d.set_index("ts_utc")["value"].astype(float).to_dict(), reads, counts


def _latest_end(in_dir, rq, memo):
    """The start of the month after the latest whole month (Pacific standard time) that the curtailment record, both hubs' prices and the rate
    all hold: the end of the last twelve whole months."""
    try:
        r, m = hours_answer.compute(in_dir, _hours_question("so far this year", rq))      # the latest year the table holds, to its latest whole month
        memo[f"of {m['start'][:4]} so far"] = (r, m)
    except NoData:
        r, m = _ask_hours(in_dir, "", rq, memo)      # no whole month of that year: the latest whole year held
    ends = [pd.Timestamp(m["end"])]
    newest = []
    for market, node in _hubs(rq):
        d = flat_load._hub_rows(GRID, market, node, in_dir, cols=("ts_utc",))
        if d.empty:
            raise NoData(f"no day-ahead price is held for {node}")
        newest.append(d["ts_utc"].max())
    d = flat_load._rate_rows(GRID, in_dir)
    if d.empty:
        raise NoData(f"no hourly CO2 rate is held for CAISO ({flat_load.BA[GRID]})")
    newest.append(d["ts_utc"].max())
    for ts in newest:      # the newest hour held, on Pacific standard time: the month it closes, or the month before the one it is in
        pst = pd.Timestamp(ts).tz_localize(None) - pd.Timedelta(hours=8)
        ends.append((pst + pd.Timedelta(hours=1)).to_period("M").to_timestamp())
    return min(ends).to_pydatetime()


def compute(in_dir=None, question=None):
    rq = read_question(question)
    what = _what(rq["fuels"])
    if rq["marginal"]:      # before any large table is read: the marginal table is on the machine with every month and local hour, or its
        research_marginal.profile(GRID, in_dir)      # one reader refuses, naming the table
    hub_words = f"the {rq['hub'][1]} hub ({rq['hub'][0]})" if rq["hub"] else "the plain mean of the SP15 and NP15 hubs"
    memo = {}
    if rq["period"][0] == "year":
        y = rq["period"][1]
        start, end = dt.datetime(y, 1, 1), dt.datetime(y + 1, 1, 1)
        label, said = str(y), "the year named, on Pacific standard time"
    else:
        end = _latest_end(in_dir, rq, memo)
        start = (pd.Timestamp(end) - pd.DateOffset(months=12)).to_pydatetime()
        last = end - dt.timedelta(days=1)
        label = f"the twelve months from {_month_name(start.year, start.month)} to {_month_name(last.year, last.month)}"
        said = "no year was named: the twelve whole months to the latest whole month that the curtailment record, both hubs' prices and the rate all hold"
    crows, cmeta = _curtailment(in_dir, rq, start, end, memo)
    thr = (cmeta or {}).get("thr")
    a, b = pd.Timestamp(start, tz="UTC") + pd.Timedelta(hours=8), pd.Timestamp(end, tz="UTC") + pd.Timedelta(hours=8)
    total = int((b - a) / pd.Timedelta(hours=1))
    price, preads, pcounts = _prices(in_dir, a, b, rq)
    rate, cread = flat_load._rates(GRID, in_dir, a, b)
    rate = rate.to_dict()
    if len(price) < PRICE_FLOOR * total:
        raise NoData(f"CAISO's day-ahead price at {'the ' + rq['hub'][1] + ' hub' if rq['hub'] else 'both SP15 and NP15'} is held for {len(price):,} of "
                     f"the {total:,} hours of {label}, under 99 percent; the period is not answered and no hour is filled")
    if len(rate) < RATE_FLOOR * total:
        raise NoData(f"the grid's hourly CO2 rate for CAISO (carbon_intensity_hourly, {flat_load.BA[GRID]}) is held for {len(rate):,} of the {total:,} "
                     f"hours of {label}, under 95 percent; the period is not answered and no hour is filled")
    floor_used = len(rate) < 0.99 * total
    joint = sorted(h for h in price if h in rate)
    if len(joint) < (RATE_FLOOR if floor_used else 0.99) * total:
        raise NoData(f"a day-ahead price and a CO2 rate are held together in {len(joint):,} of the {total:,} hours of {label}, under "
                     f"{'95' if floor_used else '99'} percent; the period is not answered and no hour is filled")
    counted = {r["hour_utc"]: float(r["mwh"]) for r in crows if int(r["counted"])}
    below = {r["hour_utc"]: float(r["mwh"]) for r in crows if not int(r["counted"])}      # curtailment at or under the threshold named
    if not counted:
        raise NoData(f"no clock hour of {label} had {what} curtailment {thr['words'] if thr else 'above zero'}: there are no curtailment hours to "
                     "set beside the others")
    marginal, mread = (None, "")
    if rq["marginal"]:
        marginal, mread = research_marginal.rates(GRID, joint, in_dir)
        marginal = marginal.to_dict()
    by = {k: {"curtailment_hours": 0, "curtailed_mwh": 0.0, "price_sum_curtailment": 0.0, "rate_sum_curtailment": 0.0, "marginal_sum_curtailment": 0.0,
              "other_hours": 0, "curtailed_mwh_other_hours": 0.0, "price_sum_other": 0.0, "rate_sum_other": 0.0, "marginal_sum_other": 0.0,
              "curtailment_hours_not_compared": 0, "curtailed_mwh_not_compared": 0.0, "read": ""} for k in range(24)}

    def hour_of_day(h):
        return (int(h[11:13]) - 8) % 24      # the UTC hour on Pacific standard time
    for h in joint:
        x = by[hour_of_day(h)]
        side = "curtailment" if h in counted else "other"
        x[f"{side}_hours"] += 1
        if side == "curtailment":
            x["curtailed_mwh"] += counted[h]
        else:
            x["curtailed_mwh_other_hours"] += below.get(h, 0.0)
        x[f"price_sum_{side}"] += float(price[h])
        x[f"rate_sum_{side}"] += float(rate[h])
        if marginal is not None:
            x[f"marginal_sum_{side}"] += float(marginal[h])
    held = set(joint)
    for h, v in counted.items():
        if h not in held:
            x = by[hour_of_day(h)]
            x["curtailment_hours_not_compared"] += 1
            x["curtailed_mwh_not_compared"] += v
    for r in crows:
        x = by[hour_of_day(r["hour_utc"])]
        x["read"] = max(x["read"], str(r["read"]))
    if not sum(x["curtailment_hours"] for x in by.values()) or not sum(x["other_hours"] for x in by.values()):
        raise NoData(f"the hours of {label} that hold a price and a rate are all on one side (with curtailment, or without): there is nothing to compare")
    ptables = sorted(t for t, n in pcounts.items() if n)

    def mean(s, n):
        return round(s / n, 6) if n else None
    rows = []
    for k in range(24):
        x = by[k]
        row = {"hour_of_day_pst": k, "hours_compared": x["curtailment_hours"] + x["other_hours"],
               "curtailment_hours": x["curtailment_hours"], "curtailed_mwh": round(x["curtailed_mwh"], 6),
               "price_mean_curtailment": mean(x["price_sum_curtailment"], x["curtailment_hours"]),
               "rate_mean_curtailment": mean(x["rate_sum_curtailment"], x["curtailment_hours"]),
               "other_hours": x["other_hours"], "price_mean_other": mean(x["price_sum_other"], x["other_hours"]),
               "rate_mean_other": mean(x["rate_sum_other"], x["other_hours"]),
               "price_sum_curtailment": round(x["price_sum_curtailment"], 6), "rate_sum_curtailment": round(x["rate_sum_curtailment"], 6),
               "price_sum_other": round(x["price_sum_other"], 6), "rate_sum_other": round(x["rate_sum_other"], 6)}
        if marginal is not None:
            row.update({"marginal_sum_curtailment": round(x["marginal_sum_curtailment"], 6), "marginal_sum_other": round(x["marginal_sum_other"], 6)})
        row.update({"curtailed_mwh_other_hours": round(x["curtailed_mwh_other_hours"], 6),
                    "curtailment_hours_not_compared": x["curtailment_hours_not_compared"],
                    "curtailed_mwh_not_compared": round(x["curtailed_mwh_not_compared"], 6),
                    "mw": rq["mw"], "threshold_mwh": thr["mwh"] if thr else 0.0, "at_least": thr["at_least"] if thr else 0,
                    "hours_in_period": total, "hours_with_price": len(price), "hours_with_rate": len(rate),
                    "table": TABLES[0], "read": x["read"], "price_at": rq["hub"][1] if rq["hub"] else "mean of SP15 and NP15",
                    "price_table": "; ".join(ptables), "price_read": max(preads[t] for t in ptables), "rate_table": TABLES[3], "rate_read": cread})
        if marginal is not None:
            row.update({"marginal_table": research_marginal.TABLE, "marginal_read": mread})
        rows.append(row)
    lines = [table_line(TABLES[0], in_dir)]
    for t in ptables:
        lines.append({**table_line(t, in_dir), "read": preads[t][:10]})
    lines.append({**table_line(TABLES[3], in_dir), "read": cread[:10]})
    if marginal is not None:
        lines.append({**table_line(research_marginal.TABLE, in_dir), "read": mread[:10]})
    of = f"{thr['words']} of " if thr else ""
    asks = (f"In the clock hours of {label} in which CAISO curtailed {of}{what}, against the other hours: how many hours, the mean day-ahead price "
            f"({hub_words}) and the grid's average CO2 rate, on Pacific standard time, over the hours that hold all three. ({said})")
    if rq["mw"]:
        asks += (f" And what a {fmt(rq['mw'], 0)} MW load taken only in those hours paid for day-ahead energy and the CO2 it carried, beside the same "
                 "MW in every hour compared.")
    if rq["by_hour"]:
        asks += " Led by the hours of the day with the most curtailed MWh."
    if marginal is not None:
        asks += " With EPA AVERT's marginal rate beside the average rate."
    return rows, {"tables": lines, "asks": asks, "what": what, "label": label, "said": said, "thr": thr, "asked": rq["asked"],
                  "by_hour": rq["by_hour"], "floor_used": floor_used, "basis": sorted({b_ for r in crows for b_ in str(r["basis"]).split("+")}),
                  "price_tables": ptables, "hub": rq["hub"], "hub_words": hub_words}


def _num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return None if v != v else v


def numbers(rows):
    def total(col, only=None):
        return sum(_num(r.get(col)) or 0.0 for r in rows if only is None or int(r["hour_of_day_pst"]) in only)
    r0 = rows[0]
    hc, ho = int(total("curtailment_hours")), int(total("other_hours"))
    if not hc or not ho:
        raise NoData("the hours compared are all on one side (with curtailment, or without): there is nothing to compare")
    n = {"hours_period": int(float(r0["hours_in_period"])), "hours_compared": hc + ho, "hours_with_price": int(float(r0["hours_with_price"])),
         "hours_with_rate": int(float(r0["hours_with_rate"])), "threshold_mwh": float(r0["threshold_mwh"]),
         "curtailment_hours": hc, "other_hours": ho, "curtailed_mwh": round(total("curtailed_mwh"), 6),
         "curtailment_hours_not_compared": int(total("curtailment_hours_not_compared")),
         "curtailed_mwh_not_compared": round(total("curtailed_mwh_not_compared"), 6),
         "curtailed_mwh_other_hours": round(total("curtailed_mwh_other_hours"), 6)}
    n["share_compared_pct"] = round(n["hours_compared"] / n["hours_period"] * 100, 6)
    n["share_curtailment_hours_pct"] = round(hc / (hc + ho) * 100, 6)
    pc, po, rc, ro = total("price_sum_curtailment"), total("price_sum_other"), total("rate_sum_curtailment"), total("rate_sum_other")
    n.update({"price_curtailment_usd_mwh": round(pc / hc, 4), "price_other_usd_mwh": round(po / ho, 4),
              "price_apart_usd_mwh": round(pc / hc - po / ho, 4), "price_all_usd_mwh": round((pc + po) / (hc + ho), 4),
              "rate_curtailment_kg_mwh": round(rc / hc, 4), "rate_other_kg_mwh": round(ro / ho, 4),
              "rate_apart_kg_mwh": round(rc / hc - ro / ho, 4), "rate_all_kg_mwh": round((rc + ro) / (hc + ho), 4)})
    has_marginal = "marginal_sum_curtailment" in r0
    if has_marginal:
        mc, mo = total("marginal_sum_curtailment"), total("marginal_sum_other")
        n.update({"marginal_curtailment_kg_mwh": round(mc / hc, 4), "marginal_other_kg_mwh": round(mo / ho, 4),
                  "marginal_all_kg_mwh": round((mc + mo) / (hc + ho), 4)})
    # the hours of the day with the most curtailed MWh: every curtailment hour of the period, compared or not; a tie by the earlier hour
    mwh = {int(r["hour_of_day_pst"]): (_num(r["curtailed_mwh"]) or 0.0) + (_num(r["curtailed_mwh_not_compared"]) or 0.0) for r in rows}
    top = sorted((k for k in mwh if mwh[k] > 0), key=lambda k: (-mwh[k], k))[:3]
    n["curtailed_mwh_all"] = round(sum(mwh.values()), 6)
    for i, k in enumerate(top):
        n[f"top_hour_{i + 1}"] = k
    n["top_hours_mwh"] = round(sum(mwh[k] for k in top), 6)
    n["top_hours_share_pct"] = round(n["top_hours_mwh"] / n["curtailed_mwh_all"] * 100, 6)
    th = int(total("curtailment_hours", top))
    n["top_hours_curtailment_hours"] = th
    if th:
        n["top_hours_price_curtailment_usd_mwh"] = round(total("price_sum_curtailment", top) / th, 4)
        n["top_hours_rate_curtailment_kg_mwh"] = round(total("rate_sum_curtailment", top) / th, 4)
    mw = _num(r0.get("mw"))
    if mw:
        n.update({"mw": mw, "load_curtailment_mwh": round(mw * hc, 3), "load_curtailment_usd": round(mw * pc, 2),
                  "load_curtailment_t": round(mw * rc / 1000, 3), "load_all_mwh": round(mw * (hc + ho), 3), "load_all_usd": round(mw * (pc + po), 2),
                  "load_all_t": round(mw * (rc + ro) / 1000, 3)})
        if has_marginal:
            n.update({"load_curtailment_t_marginal": round(mw * mc / 1000, 3), "load_all_t_marginal": round(mw * (mc + mo) / 1000, 3)})
    return n


def _usd(v):
    return f"USD {fmt(v / 1e6, 2)} million" if abs(v) >= 1e6 else f"USD {fmt(v, 0)}"


def _clock(k):
    return f"{int(k):02d}:00"


def card(rows, meta, n):
    what, label, thr = meta["what"], meta["label"], meta.get("thr")
    has_usd, has_t = "price" in meta["asked"], "co2" in meta["asked"]
    has_marginal = "marginal_curtailment_kg_mwh" in n
    mw = n.get("mw")
    of = f"{thr['words']} of " if thr else ""
    top = [n[k] for k in ("top_hour_1", "top_hour_2", "top_hour_3") if k in n]
    tops = " and ".join([", ".join(_clock(k) for k in top[:-1]), _clock(top[-1])]) if len(top) > 1 else _clock(top[0])
    hub = meta.get("hub")
    at_hub = f" at {hub[1]}" if hub else ""
    if meta["by_hour"]:
        sub = (f"In {label} CAISO curtailed the most {of}{what} in the hour{'s' if len(top) > 1 else ''} of the day beginning {tops} (Pacific standard "
               f"time): {fmt(n['top_hours_share_pct'], 1)}% of the {fmt(n['curtailed_mwh_all'], 0)} MWh curtailed")
        if "top_hours_price_curtailment_usd_mwh" in n and (has_usd or has_t):
            sub += ("; in the curtailment hours at those hours of the day "
                    + " and ".join(x for x in ((f"the day-ahead price{at_hub} averaged USD {fmt(n['top_hours_price_curtailment_usd_mwh'], 2)} per MWh"
                                                if has_usd else ""),
                                               (f"the grid's average CO2 rate {'was ' if not has_usd else ''}{fmt(n['top_hours_rate_curtailment_kg_mwh'], 1)} kg per MWh"
                                                if has_t else "")) if x))
    elif mw:
        def paid(key_usd, key_t, key_m):
            return " and ".join(x for x in ((_usd(n[key_usd]) if has_usd else ""),
                                            (f"{fmt(n[key_t], 0)} t of CO2" + (f" ({fmt(n[key_m], 0)} t at EPA AVERT's marginal rate)" if has_marginal else "")
                                             if has_t else "")) if x)
        at = " and ".join(x for x in ((f"at day-ahead prices{at_hub}" if has_usd else ""), ("at the grid's average CO2 rate" if has_t else "")) if x)
        sub = (f"A {fmt(mw, 0)} MW load taken only in the hours CAISO curtailed {of}{what} in {label}, {at}: "
               f"{paid('load_curtailment_usd', 'load_curtailment_t', 'load_curtailment_t_marginal')}; the same {fmt(mw, 0)} MW in every hour compared: "
               + paid("load_all_usd", "load_all_t", "load_all_t_marginal"))
    else:
        parts = []
        if has_usd:
            parts.append(f"the day-ahead price{at_hub} averaged USD {fmt(n['price_curtailment_usd_mwh'], 2)} per MWh, against USD "
                         f"{fmt(n['price_other_usd_mwh'], 2)} in the other hours")
        if has_t:
            parts.append(f"the grid's average CO2 rate {'was ' if not has_usd else ''}{fmt(n['rate_curtailment_kg_mwh'], 1)} kg per MWh, against "
                         f"{fmt(n['rate_other_kg_mwh'], 1)}" + ("" if has_usd else " in the other hours")
                         + (f" (EPA AVERT's marginal rate: {fmt(n['marginal_curtailment_kg_mwh'], 1)} against {fmt(n['marginal_other_kg_mwh'], 1)})"
                            if has_marginal else ""))
        count = f"{fmt(n['curtailment_hours'], 0)} " if len(parts) == 1 else ""
        sub = (f"In the {count}hours of {label} in which CAISO curtailed {of}{what} (Pacific standard time), " + ", and ".join(parts))
    basis = meta.get("basis", [])
    src = " and ".join(x for b, x in (("PT5M", "every five-minute interval CAISO's Production and curtailments workbook lists with a curtailment, in MW, "
                                               "each counted as MW x 5/60 MWh"),
                                      ("PT1H", "the hourly MWh by fuel of CAISO's Daily Renewable Report")) if b in basis) or "CAISO's curtailment rows"
    rule = thr["words"] if thr else "above zero"
    why = (f"CAISO's own curtailment record as the warehouse holds it (caiso_curtailment_intervals), {label} ({meta['said']}), read as the "
           f"curtailment-hours answer reads it: {src}, summed into clock hours of Pacific standard time (UTC-8 all year, no daylight saving shift). An "
           f"hour is a curtailment hour when its {what} curtailment is {rule}; every Pacific day of the period is held, and an hour with no row had none. "
           f"Each hour is set beside CAISO's day-ahead hourly price, {meta.get('hub_words') or 'the plain mean of the SP15 and NP15 hubs'} ("
           + ", ".join(meta.get("price_tables") or TABLES[1:2]) + "; CAISO's rows only), and the grid's average CO2 rate in the hour "
           "(carbon_intensity_hourly, eia930:CISO, intensity_demand: EIA-930's CO2 of the electricity consumed over demand, kg per MWh). "
           "Each mean is the plain mean over hours, what a load of the same MW in each of those hours meets. Only hours that "
           f"hold all three are compared: {fmt(n['hours_compared'], 0)} of the period's {fmt(n['hours_period'], 0)} hours "
           f"({fmt(n['share_compared_pct'], 1)}%); a price at {'the hub' if hub else 'both hubs'} is held in {fmt(n['hours_with_price'], 0)} and a rate in "
           f"{fmt(n['hours_with_rate'], 0)}. ")
    if meta.get("floor_used"):
        why += ("The rate is held in under 99 percent of the period's hours, so the period is answered under the 95 percent floor the flat-load answer "
                "uses for the same series, not under the 99 percent rule; the price meets 99 percent. ")
    why += (f"Of the hours compared, {fmt(n['curtailment_hours'], 0)} were curtailment hours ({fmt(n['share_curtailment_hours_pct'], 1)}%, "
            f"{fmt(n['curtailed_mwh'], 0)} MWh curtailed in them) and {fmt(n['other_hours'], 0)} were not")
    if thr:
        why += f" (the others include hours with curtailment at or under the threshold, {fmt(n['curtailed_mwh_other_hours'], 0)} MWh in all)"
    why += (f"; {fmt(n['curtailment_hours_not_compared'], 0)} more curtailment hours ({fmt(n['curtailed_mwh_not_compared'], 0)} MWh) lack a price or a "
            "rate and are in neither mean. No hour is filled. "
            f"Day-ahead price: USD {fmt(n['price_curtailment_usd_mwh'], 2)} per MWh in the curtailment hours and USD {fmt(n['price_other_usd_mwh'], 2)} in "
            f"the others, USD {fmt(abs(n['price_apart_usd_mwh']), 2)} apart (USD {fmt(n['price_all_usd_mwh'], 2)} over every hour compared). "
            f"CO2 at the grid's average rate in each hour (EIA-930, consumed): {fmt(n['rate_curtailment_kg_mwh'], 1)} kg per MWh in the curtailment hours "
            f"and {fmt(n['rate_other_kg_mwh'], 1)} in the others, {fmt(abs(n['rate_apart_kg_mwh']), 1)} apart ({fmt(n['rate_all_kg_mwh'], 1)} over every "
            "hour compared). ")
    if has_marginal:
        why += (f"EPA AVERT's marginal rate beside it: {fmt(n['marginal_curtailment_kg_mwh'], 1)} kg per MWh in the curtailment hours and "
                f"{fmt(n['marginal_other_kg_mwh'], 1)} in the others ({research_marginal.WORDS}). ")
    if mw:
        why += (f"A {fmt(mw, 0)} MW load taken only in the curtailment hours takes {fmt(n['load_curtailment_mwh'], 0)} MWh: {_usd(n['load_curtailment_usd'])} "
                f"of day-ahead energy and {fmt(n['load_curtailment_t'], 0)} t of CO2 at the average rate"
                + (f" ({fmt(n['load_curtailment_t_marginal'], 0)} t at the marginal rate)" if has_marginal else "")
                + f". The same {fmt(mw, 0)} MW in every hour compared takes {fmt(n['load_all_mwh'], 0)} MWh: {_usd(n['load_all_usd'])} and "
                f"{fmt(n['load_all_t'], 0)} t" + (f" ({fmt(n['load_all_t_marginal'], 0)} t at the marginal rate)" if has_marginal else "")
                + ". These are the figures of the hours compared, not of the whole period. ")
    why += (f"By hour of the day (the file's 24 rows, each with its curtailed MWh, its curtailment hours and their mean price and rate): the most MWh "
            f"were curtailed in the hour{'s' if len(top) > 1 else ''} beginning {tops}, {fmt(n['top_hours_mwh'], 0)} of the "
            f"{fmt(n['curtailed_mwh_all'], 0)} MWh curtailed in the period's curtailment hours ({fmt(n['top_hours_share_pct'], 1)}%)")
    if "top_hours_price_curtailment_usd_mwh" in n:
        why += (f"; the {fmt(n['top_hours_curtailment_hours'], 0)} curtailment hours compared at those hours of the day averaged USD "
                f"{fmt(n['top_hours_price_curtailment_usd_mwh'], 2)} per MWh and {fmt(n['top_hours_rate_curtailment_kg_mwh'], 1)} kg per MWh")
    why += (". What this does not say: a load that runs in curtailment hours is not shown to use the energy that was curtailed. CAISO publishes one "
            "figure for its whole system, nothing says where on the grid a curtailment was, and these are the price and the rate of those hours and no "
            f"more. The price is day-ahead energy at {'the ' + hub[1] + ' hub' if hub else 'the mean of the two hubs'}, not a node's and not a delivered "
            "price: no real-time price, and no "
            "transmission, capacity, delivery or ancillary charge. The rate is the grid's average in the hour, not the marginal plant's: the tons are "
            "what the grid's average MWh carried in those hours, not what adding a load would add. ")
    if has_marginal:
        why += research_marginal.CAVEAT + " " + MARGINAL_HERE + " "
    if not thr:
        why += ("An hour counts as a curtailment hour however little was curtailed in it; the count depends on how small an amount the source lists, "
                "and CAISO's source changed on 1 January 2026 (its five-minute workbooks before, its daily report's hourly figures after). A threshold "
                "can be named (\"more than 500 MWh\").")
    x = [_clock(k) for k in range(24)]
    ordered = sorted(rows, key=lambda r: int(r["hour_of_day_pst"]))
    if meta["by_hour"]:
        series = [{"name": f"MWh of {what} curtailed in the period's curtailment hours", "type": "bar", "unit": "MWh",
                   "values": [round((_num(r["curtailed_mwh"]) or 0.0) + (_num(r["curtailed_mwh_not_compared"]) or 0.0), 0) for r in ordered]}]
        y_label, dec = "MWh", 0
    elif has_usd or not has_t:
        series = [{"name": "Day-ahead price, curtailment hours", "type": "bar", "unit": "USD/MWh",
                   "values": [None if _num(r["price_mean_curtailment"]) is None else round(_num(r["price_mean_curtailment"]), 2) for r in ordered]},
                  {"name": "Day-ahead price, other hours", "type": "bar", "unit": "USD/MWh",
                   "values": [None if _num(r["price_mean_other"]) is None else round(_num(r["price_mean_other"]), 2) for r in ordered]}]
        y_label, dec = "USD per MWh", 2
    else:
        series = [{"name": "Grid's average CO2 rate, curtailment hours", "type": "bar", "unit": "kg/MWh",
                   "values": [None if _num(r["rate_mean_curtailment"]) is None else round(_num(r["rate_mean_curtailment"]), 1) for r in ordered]},
                  {"name": "Grid's average CO2 rate, other hours", "type": "bar", "unit": "kg/MWh",
                   "values": [None if _num(r["rate_mean_other"]) is None else round(_num(r["rate_mean_other"]), 1) for r in ordered]}]
        y_label, dec = "kg CO2 per MWh", 1
    chart = {"kind": "bars_free", "x": x, "x_label": f"Hour of the day beginning, Pacific standard time (UTC-8), {label}", "series": series,
             "y_left_label": y_label, "decimals": dec}
    outs = [callout(f"Day-ahead price, {hub[1] if hub else 'the mean of SP15 and NP15'}", "curtailment hours", f"USD {fmt(n['price_curtailment_usd_mwh'], 2)}", "other hours",
                    f"USD {fmt(n['price_other_usd_mwh'], 2)}", "per MWh"),
            callout("CO2 at the grid's average rate", "curtailment hours", f"{fmt(n['rate_curtailment_kg_mwh'], 1)} kg", "other hours",
                    f"{fmt(n['rate_other_kg_mwh'], 1)} kg", "per MWh"),
            callout("Hours compared", "with curtailment", fmt(n["curtailment_hours"], 0), "without", fmt(n["other_hours"], 0), "")]
    if mw:
        outs.append(callout(f"A {fmt(mw, 0)} MW load, day-ahead energy", "curtailment hours only", _usd(n["load_curtailment_usd"]), "every hour compared",
                            _usd(n["load_all_usd"]), ""))
        outs.append(callout(f"A {fmt(mw, 0)} MW load, CO2 at the average rate", "curtailment hours only", f"{fmt(n['load_curtailment_t'], 0)} t",
                            "every hour compared", f"{fmt(n['load_all_t'], 0)} t", ""))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_hours_price_co2). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)      # one row for each hour of the day, Pacific standard time (UTC-8)
hc, ho = int(d["curtailment_hours"].sum()), int(d["other_hours"].sum())
pc, po = d["price_sum_curtailment"].sum(), d["price_sum_other"].sum()      # USD per MWh summed over the hours
rc, ro = d["rate_sum_curtailment"].sum(), d["rate_sum_other"].sum()        # kg CO2 per MWh summed over the hours
period = int(d["hours_in_period"].iloc[0])
print("hours_period=%%d" %% period)
print("hours_compared=%%d" %% (hc + ho))
print("hours_with_price=%%d" %% d["hours_with_price"].iloc[0])
print("hours_with_rate=%%d" %% d["hours_with_rate"].iloc[0])
print("threshold_mwh=%%.6f" %% d["threshold_mwh"].iloc[0])
print("curtailment_hours=%%d" %% hc)
print("other_hours=%%d" %% ho)
print("curtailed_mwh=%%.6f" %% d["curtailed_mwh"].sum())
print("curtailment_hours_not_compared=%%d" %% d["curtailment_hours_not_compared"].sum())
print("curtailed_mwh_not_compared=%%.6f" %% d["curtailed_mwh_not_compared"].sum())
print("curtailed_mwh_other_hours=%%.6f" %% d["curtailed_mwh_other_hours"].sum())
print("share_compared_pct=%%.6f" %% ((hc + ho) / period * 100))
print("share_curtailment_hours_pct=%%.6f" %% (hc / (hc + ho) * 100))
print("price_curtailment_usd_mwh=%%.4f" %% (pc / hc))
print("price_other_usd_mwh=%%.4f" %% (po / ho))
print("price_apart_usd_mwh=%%.4f" %% (pc / hc - po / ho))
print("price_all_usd_mwh=%%.4f" %% ((pc + po) / (hc + ho)))
print("rate_curtailment_kg_mwh=%%.4f" %% (rc / hc))
print("rate_other_kg_mwh=%%.4f" %% (ro / ho))
print("rate_apart_kg_mwh=%%.4f" %% (rc / hc - ro / ho))
print("rate_all_kg_mwh=%%.4f" %% ((rc + ro) / (hc + ho)))
marginal = "marginal_sum_curtailment" in d.columns
if marginal:
    mc, mo = d["marginal_sum_curtailment"].sum(), d["marginal_sum_other"].sum()
    print("marginal_curtailment_kg_mwh=%%.4f" %% (mc / hc))
    print("marginal_other_kg_mwh=%%.4f" %% (mo / ho))
    print("marginal_all_kg_mwh=%%.4f" %% ((mc + mo) / (hc + ho)))
# the hours of the day with the most curtailed MWh (every curtailment hour of the period; a tie by the earlier hour)
d["mwh_all"] = d["curtailed_mwh"] + d["curtailed_mwh_not_compared"]
top = d[d["mwh_all"] > 0].sort_values(["mwh_all", "hour_of_day_pst"], ascending=[False, True]).head(3)
print("curtailed_mwh_all=%%.6f" %% d["mwh_all"].sum())
for i, k in enumerate(top["hour_of_day_pst"]):
    print("top_hour_%%d=%%d" %% (i + 1, k))
print("top_hours_mwh=%%.6f" %% top["mwh_all"].sum())
print("top_hours_share_pct=%%.6f" %% (top["mwh_all"].sum() / d["mwh_all"].sum() * 100))
th = int(top["curtailment_hours"].sum())
print("top_hours_curtailment_hours=%%d" %% th)
if th:
    print("top_hours_price_curtailment_usd_mwh=%%.4f" %% (top["price_sum_curtailment"].sum() / th))
    print("top_hours_rate_curtailment_kg_mwh=%%.4f" %% (top["rate_sum_curtailment"].sum() / th))
mw = d["mw"].iloc[0]
if pd.notna(mw) and float(mw) > 0:      # a load of a stated MW: in the curtailment hours, and in every hour compared
    mw = float(mw)
    print("mw=%%.6f" %% mw)
    print("load_curtailment_mwh=%%.3f" %% (mw * hc))
    print("load_curtailment_usd=%%.2f" %% (mw * pc))
    print("load_curtailment_t=%%.3f" %% (mw * rc / 1000))
    print("load_all_mwh=%%.3f" %% (mw * (hc + ho)))
    print("load_all_usd=%%.2f" %% (mw * (pc + po)))
    print("load_all_t=%%.3f" %% (mw * (rc + ro) / 1000))
    if marginal:
        print("load_curtailment_t_marginal=%%.3f" %% (mw * mc / 1000))
        print("load_all_t_marginal=%%.3f" %% (mw * (mc + mo) / 1000))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_hours_price_co2: reproduces the card's numbers from its CSV",
        "* one row for each hour of the day, Pacific standard time (UTC-8); sums are over the hours compared",
        "* the marginal columns are in the file only when the question asked for a marginal rate; mw is empty when no load was named",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring hour_of_day_pst hours_compared curtailment_hours curtailed_mwh other_hours, replace force",
        "destring price_sum_curtailment rate_sum_curtailment price_sum_other rate_sum_other, replace force",
        "destring curtailed_mwh_other_hours curtailment_hours_not_compared curtailed_mwh_not_compared, replace force",
        "destring mw threshold_mwh at_least hours_in_period hours_with_price hours_with_rate, replace force",
        "generate double mwh_all = curtailed_mwh + curtailed_mwh_not_compared",
        "quietly summarize curtailment_hours",
        "scalar hc = r(sum)",
        "quietly summarize other_hours",
        "scalar ho = r(sum)",
        "quietly summarize price_sum_curtailment",
        "scalar pc = r(sum)",
        "quietly summarize price_sum_other",
        "scalar po = r(sum)",
        "quietly summarize rate_sum_curtailment",
        "scalar rc = r(sum)",
        "quietly summarize rate_sum_other",
        "scalar ro = r(sum)",
        'display "hours_period=" hours_in_period[1]',
        'display "hours_compared=" hc + ho',
        'display "curtailment_hours=" hc',
        'display "other_hours=" ho',
        "quietly summarize curtailed_mwh",
        'display "curtailed_mwh=" %16.6f r(sum)',
        "quietly summarize curtailment_hours_not_compared",
        'display "curtailment_hours_not_compared=" r(sum)',
        'display "share_compared_pct=" %12.6f (hc + ho) / hours_in_period[1] * 100',
        'display "share_curtailment_hours_pct=" %12.6f hc / (hc + ho) * 100',
        'display "price_curtailment_usd_mwh=" %12.4f pc / hc',
        'display "price_other_usd_mwh=" %12.4f po / ho',
        'display "price_apart_usd_mwh=" %12.4f pc / hc - po / ho',
        'display "price_all_usd_mwh=" %12.4f (pc + po) / (hc + ho)',
        'display "rate_curtailment_kg_mwh=" %12.4f rc / hc',
        'display "rate_other_kg_mwh=" %12.4f ro / ho',
        'display "rate_apart_kg_mwh=" %12.4f rc / hc - ro / ho',
        'display "rate_all_kg_mwh=" %12.4f (rc + ro) / (hc + ho)',
        "* a load of a stated MW: in the curtailment hours, and in every hour compared (missing when no load was named)",
        'display "load_curtailment_mwh=" %16.3f mw[1] * hc',
        'display "load_curtailment_usd=" %16.2f mw[1] * pc',
        'display "load_curtailment_t=" %16.3f mw[1] * rc / 1000',
        'display "load_all_mwh=" %16.3f mw[1] * (hc + ho)',
        'display "load_all_usd=" %16.2f mw[1] * (pc + po)',
        'display "load_all_t=" %16.3f mw[1] * (rc + ro) / 1000',
        "* the hours of the day with the most curtailed MWh (every curtailment hour of the period; a tie by the earlier hour)",
        "quietly summarize mwh_all",
        "scalar mwh_total = r(sum)",
        'display "curtailed_mwh_all=" %16.6f mwh_total',
        "gsort -mwh_all hour_of_day_pst",
        "list hour_of_day_pst mwh_all curtailment_hours in 1/3, noobs",
        "quietly summarize mwh_all in 1/3",
        'display "top_hours_mwh=" %16.6f r(sum)',
        'display "top_hours_share_pct=" %12.6f r(sum) / mwh_total * 100',
        "quietly summarize curtailment_hours in 1/3",
        "scalar th = r(sum)",
        "quietly summarize price_sum_curtailment in 1/3",
        'display "top_hours_price_curtailment_usd_mwh=" %12.4f r(sum) / th',
        "quietly summarize rate_sum_curtailment in 1/3",
        'display "top_hours_rate_curtailment_kg_mwh=" %12.4f r(sum) / th',
        "* the marginal rate, when the file holds its columns",
        "capture confirm variable marginal_sum_curtailment",
        ["if _rc == 0 {",
         "    destring marginal_sum_curtailment marginal_sum_other, replace force",
         "    quietly summarize marginal_sum_curtailment",
         "    scalar mc = r(sum)",
         "    quietly summarize marginal_sum_other",
         "    scalar mo = r(sum)",
         '    display "marginal_curtailment_kg_mwh=" %12.4f mc / hc',
         '    display "marginal_other_kg_mwh=" %12.4f mo / ho',
         '    display "marginal_all_kg_mwh=" %12.4f (mc + mo) / (hc + ho)',
         '    display "load_curtailment_t_marginal=" %16.3f mw[1] * mc / 1000',
         '    display "load_all_t_marginal=" %16.3f mw[1] * (mc + mo) / 1000',
         "}"],
    ])


SOURCE_PATH = os.path.abspath(__file__)
