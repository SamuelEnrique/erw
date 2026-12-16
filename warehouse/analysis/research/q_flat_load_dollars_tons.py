"""Research answer: what a flat load of a stated size paid for day-ahead energy, and the CO2 it carried, grid against grid.

Chain 910 (14 December 2026, the thirty's b01 and b02). A flat load takes the same MW in every hour. On each public grid
(ERCOT, CAISO, SPP) its cost is the day-ahead hourly price at the grid's main hubs, as the flat-load card reads them
(flat_load_spread_grids: ERCOT's hub average HB_HUBAVG; the plain mean of CAISO's SP15 and NP15; of SPP's North and South
hubs), and its CO2 is that hour's energy at the balancing authority's average rate (carbon_intensity_hourly,
intensity_demand: EIA-930's CO2 of the electricity consumed over demand, kg per MWh; ERCO, CISO, SWPP), the rate the
decision record uses. The answer gives what the question asks: the dollars, the tons, or both. The period is a calendar
year named, or the twelve whole months to the latest whole month every series asked for holds, on the UTC clock. A grid is
in the answer only when it holds what is asked (a price, a rate, or both in the same hour) in at least 95 percent of the
period's hours; one that does not is named with its count and left out. The grids kept are then compared over the same
hours, those every kept grid holds, and the count of those hours is on the card: the dollars and tons are of those hours,
not of the whole period, and no missing hour is filled. Day-ahead energy only: no transmission, capacity, delivery or
ancillary charge. The rate is the grid's average in the hour, not the marginal plant's, and a flat load added to a grid
would not change emissions by this amount. NYISO, ISO-NE and MISO are held under a license the ERW does not have and are
not read; PJM's prices are not in the warehouse.

Session 23027 (the fourth thirty's fc01 and fc02): when the question asks for the marginal rate, the same hours are also
given at EPA AVERT's marginal rate (research_marginal.py: epa_avert_marginal_co2_hourly, the mean of 2023's hours with
the hour's month and local standard hour, the decision record's rule), for ERCOT and CAISO, the two regions that table
holds. The average rate stays beside it when the question asks for the average or for both rates. A grid named with no
marginal rate held (SPP) is left out by name; a machine without the table refuses with the table's name. The card says
what the marginal rate is not (the 2023 fossil fleet's, by hour of day and month, short-run) and that a large load in
every hour is not the small change a marginal rate reads.

Session 23040 (the fifth thirty's gc02 and gc03), two more readings of the same rows. By month: asked which month, or by
month, the card names on each grid the month with the highest and the month with the lowest dollars (and tons), each with
its figure and the hours counted in it; a month ranks on its total over the hours counted; a month with under 99 percent
of its hours in the comparison is named and left out of the ranking, and fewer than two months ranked is a refusal; the
months of one grid are never set against another grid's; the whole-period figures stay in the numbers. A daily window: a
load that runs only between two whole clock hours every day ("from 10 a.m. to 4 p.m.") takes its MW in those hours of the
day and none in the others. The hours of the day are on the grid's standard time all year, with no daylight saving shift
(Central, UTC-6, for ERCOT and SPP; Pacific, UTC-8, for CAISO), the convention of the curtailment answers
(q_curtailment_hours_price_co2.py) and of the marginal rate's reader; for a window the period's days and months are on
that clock too, the 95 percent floor is of the window's own hours in the period, and two grids are compared over the same
clock hours of the same days. A part of the day not given as two clock hours (overnight, the evening, solar hours, one
clock hour) is refused by name.
"""

import os
import re

import pandas as pd

import ci_caution as cc
import research_marginal as rm
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "flat_load_dollars_tons"
TITLE = "A FLAT LOAD ON EACH GRID: DOLLARS AND TONS OF CO2"
ASKS = ("What did a flat load of a stated size pay for day-ahead energy, and how much CO2 did it carry at the grid's average hourly rate, "
        "on ERCOT, CAISO and SPP, over a year named or the last twelve whole months (and, when the marginal rate is asked for, at EPA AVERT's "
        "marginal rate on ERCOT and CAISO)?")
EXAMPLE = "What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 did it carry?"
# " mw " with its spaces: engine.words pads every word, and "mwh" must not match (the flat-load card's own question says "USD per MWh").
# Four groups: a question that also names ERCOT and day-ahead prices would otherwise go to the hub price answer (three groups), which
# covers one grid's hub and refuses the others as places it does not cover (the thirty's b01)
# session 23040 (the sixth thirty's hc02): "a constant 50 MW load" is not the phrase "constant load" and was taken by no answer
FLAT_WORDS = ("flat", "baseload", "round-the-clock", "around the clock", "24/7", "constant load", " constant ",
              " 24 hours a day ", " 24 hours per day ", " 24 hours each day ", " 24 hours every day ", " every hour of ",      # session 23052
              # session 23101 (the eleventh thirty's mc01, "A 250 MW load drawing the same power every hour in SPP during 2025: what was its
              # day-ahead energy bill, and its CO2 in tons at the average rate?", taken by no answer): a lender's words for a flat load
              " same power every hour ", " same power each hour ", " same power in every hour ", " same mw every hour ", " same mw each hour ",
              " same amount every hour ", " same amount each hour ", " steady load ", " steady draw ")
# session 23040 (the fifth thirty's gc03): a load that "ran only from 10 a.m. to 4 p.m." is not flat and was taken by no answer. The words
# that say a load runs part of the time, as engine.words pads them; compute refuses by name one that gives no two clock hours
ONLY_WORDS = (" ran only ", " runs only ", " run only ", " running only ", " operated only ", " operates only ", " operating only ",
              " only ran ", " only runs ", " only run ", " only running ", " only operated ", " only operates ", " only operating ",
              # session 23052: a count of hours a day says the load is not flat and not which hours ("ran 12 hours a day" was taken by no
              # answer and refused with no name); with two clock hours beside it the window is read, with none compute refuses by name
              " hours a day ", " hours per day ", " hours each day ", " hours every day ", " hours daily ", " half of each day ", " half of the day ",
              " half the day ", " part of the day ", " part of each day ")
# session 23093 (the owner's ruling of 15 December 2026, replacing session 23090's refusal): a data center whose question does not say
# when it draws its power is read as flat, the same MW in every hour; the card's first sentence says so and how to ask for another draw
DATA_CENTER_WORDS = (" data center", " data centre", " datacenter", " datacentre")
DRAW_ANOTHER = 'for another draw, name its hours, as "only from 9 a.m. to 5 p.m."'
DRAW_UNSAID_ASKS = f"The question does not say when the data center draws its power: it is read as flat, the same MW in every hour; {DRAW_ANOTHER}."


def draw_unsaid(question):
    """Session 23093: True when the question names a data center and no word of how it draws (flat, around the clock, only, a count of
    hours a day) and no two clock hours."""
    w = " " + re.sub(r"[^a-z0-9%-]+", " ", (question or "").lower()) + " "      # the words as engine.pick matched them
    return (any(k in w for k in DATA_CENTER_WORDS) and not any(k in w for k in FLAT_WORDS + ONLY_WORDS)
            and _window(question) is None)


# session 23040 (the sixth thirty's hc01): "a 200 MW data center running around the clock" is a load, and no answer took it. A data
# center comes here only with a word of the first group beside it (flat, around the clock, constant, or a window's "only")
MATCH = [FLAT_WORDS + ONLY_WORDS, (" load", " data center ", " datacenter "), (" mw ", "megawatt"),
         ("paid", " pay", "cost", " tons", "tonnes", "co2", "carbon", "dollar", "emission", " bill", "spend")]
AVOID = ("batter", "storage", "forecast", "on-site", "onsite", "behind the meter", "gas turbine", "retail", "tariff", "delivered")
# chain 910 (session 23059, the seventh thirty's ic04): "which month of 2025 was cheapest for a flat 100 MW load" asks what the load paid,
# in the word of a superlative; the months are read by BY_MONTH below
MATCH[3] = MATCH[3] + ("cheapest", "dearest", "costliest", "priciest", "most expensive", "least expensive")
# session 23049: a part of the day named by a word, not by two clock hours, is not applied by this answer. Said here (the engine reads
# NOT_APPLIED) so that the refusal does not rest on the engine's own list of conditions; the nine are the curtailment answer's of session 23038
PART_OF_DAY = ("solar hours", "sunlight hours", "daylight hours", "daytime hours", "evening hours", "morning hours", "afternoon hours",
               "nighttime hours", "midday hours")
NOT_APPLIED = PART_OF_DAY
# chain 910 (the twenty near neighbours, n02): a span this answer does not read. "Last summer" was given the last twelve months.
# Session 23034 (the fifth thirty's gc02): "which month of 2025 cost a flat load the most" was given the year's total, and the words
# that ask for the months were refused here; since session 23040 they are read (BY_MONTH), and what stays here is a figure for one
# month or a mean of the months, which the answer does not give
SPAN_NOT_READ = re.compile(r"\b(summer|winter|spring|autumn|last fall|this fall|in the fall|quarter|q[1-4]|week|weekend|weekday|yesterday|today|this year|"
                           r"year to date|so far|last year|per month|monthly|each day|per day|daily|peak hours?|on peak|off peak|"
                           r"overnight|at night|evening|morning|midday|(?:a single|one) months?)\b")
# session 23040: the words that ask for the months of the period, each grid's ranked on its own
BY_MONTH = re.compile(r"\b(each month|by month|every month|month by month|(?:which|what) months?|"
                      r"(?:dearest|cheapest|costliest|priciest|worst|best|highest|lowest|cleanest|dirtiest|most expensive|least expensive) months?)\b")
# session 23040: a grid's hour of the day is on its standard time all year, with no daylight saving shift: the convention of
# q_curtailment_hours_price_co2.py (Pacific standard time, UTC-8) and of research_marginal.STANDARD_UTC
CLOCK = {"ERCOT": (-6, "Central standard time, UTC-6"), "CAISO": (-8, "Pacific standard time, UTC-8"), "SPP": (-6, "Central standard time, UTC-6")}
SLOT = "%Y-%m-%dT%H:00:00"      # an hour on a grid's standard time, as the rows of a daily window are counted
# session 23065: the words of a load in every hour beside a window, as engine.words pads them (window_against_flat's AGAINST group)
AGAINST_EVERY_HOUR = (" every hour ", " each hour ", " all hours ", " all the hours ", " flat ", "around the clock", "round-the-clock", " 24 7 ",
                      " baseload ", " 24 hours a day ", " 24 hours per day ", " all day ")
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool"}
COVERS = {"price", "cost", "pay", "load", "emission", "carbon intensit", "bill", "spend",
          # session 23052: "8 hours a day" is a count of the load's hours here, not a battery's duration (a battery is kept away by AVOID);
          # with two clock hours the window is read, with none compute refuses by name
          "4-hour", "4 hour", "four-hour", "four hour", "8-hour", "8 hour"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_all_hub_prices_history", "iso_hub_prices_history", "iso_dam_hub_prices", "carbon_intensity_hourly", rm.TABLE]
READS = {"iso_hub_prices_history": ["CAISO", "SPP"], "iso_dam_hub_prices": ["CAISO", "ERCOT", "SPP"]}
HUBS = {"ERCOT": [("ercot_dam", "HB_HUBAVG")], "CAISO": [("caiso_dam", "TH_SP15_GEN-APND"), ("caiso_dam", "TH_NP15_GEN-APND")],
        "SPP": [("spp_dam", "SPPNORTH_HUB"), ("spp_dam", "SPPSOUTH_HUB")]}
BA = {"ERCOT": "eia930:ERCO", "CAISO": "eia930:CISO", "SPP": "eia930:SWPP"}
NAMED = {"ERCOT": ("ercot", "texas"), "CAISO": ("caiso", "california"), "SPP": ("spp", "southwest power pool")}
CI_TABLE, CI_VARIABLE = "carbon_intensity_hourly", "intensity_demand"
FLOOR = 0.95          # a grid is kept when it holds what is asked in this share of the period's hours
CSV_NAME = "erw_2026_research_flat_load_dollars_tons.csv"
# session 23040 (hc01): "which was cheaper for day-ahead energy" asks for the dollars, and was read as asking for the CO2 alone
USD_WORDS = ("paid", " pay", "cost", "dollar", " bill", "spend", "price", "usd", "cheap", " dearer ", " dearest ", "expensive", " pricie")
CO2_WORDS = (" tons", "tonnes", "co2", "carbon", "emission")
HELD_WORDS = {"price": "a day-ahead price", "co2": "an hourly CO2 rate", "both": "a day-ahead price and an hourly CO2 rate in the same hour"}
# chain 910 (session 23027, the fourth thirty's fc01 and fc02): the marginal rate beside the average, where EPA AVERT's hourly table holds
# the grid's region (ERCOT, CAISO); "co2m" is that measure, and it is in the answer only when the question asks for it
AVERAGE_WORDS = (" average ", " both rates ", " two rates ", " each rate ")


def _words(question):
    return " " + re.sub(r"[^a-z0-9$]+", " ", (question or "").lower()) + " "


def _asked(question):
    """The measures the question asks for: "price", "co2" (tons at the average rate), "co2m" (tons at the marginal rate). A question that
    names neither dollars nor CO2 gets dollars and the average rate; one that asks for the marginal rate gets it, and the average rate
    beside it only when it asks for the average or for both rates."""
    w = _words(question)
    out = [m for m, keys in (("price", USD_WORDS), ("co2", CO2_WORDS)) if any(k in w for k in keys)] or ["price", "co2"]
    if rm.asked(question):
        if "co2" in out and not any(k in w for k in AVERAGE_WORDS):
            out.remove("co2")
        out.append("co2m")
    return out


def _mw(question):
    m = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*(?:-\s*)?(mw|megawatts?|gw|gigawatts?)\b", (question or "").lower())
    if not m:
        return 1.0, False
    v = float(m.group(1).replace(",", ""))
    return (v * 1000 if m.group(2).startswith("g") else v), True


def _grids(question):
    w = _words(question)
    named = [g for g, keys in NAMED.items() if any(f" {k} " in w for k in keys)]
    return named or list(NAMED)


# session 23040: a clock hour as a question writes it: "10 a.m.", "4 pm", "10:00 a.m.", "16:00", "noon", "midnight". A bare number is not one
_CLOCK = re.compile(r"(?<![a-z0-9:.])(?:(\d{1,2})(?::(\d\d))?\s*(a\.?\s?m\.?|p\.?\s?m\.?)(?![a-z])|(\d{1,2}):(\d\d)(?![0-9:])|(noon|midnight)(?![a-z]))")
_BARE = re.compile(r"\b(?:from|between)\s+\d{1,2}\s+(?:to|and)\s+\d{1,2}\b(?!\s*(?:mw|megawatt|gw|gigawatt|percent|%|\$|usd|dollar|month|year|day|week))")
WINDOW_READS = ('it reads a daily window between two whole clock hours, each with a.m. or p.m. or written as 16:00, such as "from 10 a.m. to 4 p.m."')


def _clock_said(h):
    h = h % 24
    return "midnight" if h == 0 else "noon" if h == 12 else f"{h} a.m." if h < 12 else f"{h - 12} p.m."


def _window(question):
    """The daily window a question names, or None: {"start", "end" (clock hours, the load runs from start up to end), "hours" (the hours of
    the day it runs in), "words"}. Two clock hours joined by "to", "until", "till", "through" or a hyphen, or by "and" after "between"; a
    window whose end is not after its start runs through midnight. Clock words that are not such a pair are NoData by name."""
    q = (question or "").lower()
    found = list(_CLOCK.finditer(q))
    if not found:
        bare = _BARE.search(q)
        if bare:
            raise NoData(f"the question names hours of the day this answer cannot read as clock hours ({bare.group(0)}); {WINDOW_READS}")
        return None
    hours = []
    for m in found:
        if m.group(6):
            hours.append(12 if m.group(6) == "noon" else 0)
            continue
        twelve = m.group(3) is not None
        h, minutes = int(m.group(1) if twelve else m.group(4)), (m.group(2) if twelve else m.group(5))
        if minutes not in (None, "00"):
            raise NoData(f"the question names a clock time that is not a whole hour ({m.group(0).strip()}); {WINDOW_READS}")
        if (twelve and not 1 <= h <= 12) or h > 24:
            raise NoData(f"the question names a clock hour that does not exist ({m.group(0).strip()}); {WINDOW_READS}")
        hours.append((h % 12 + (12 if m.group(3).startswith("p") else 0)) if twelve else h % 24)
    said = ", ".join(m.group(0).strip() for m in found)
    if len(found) != 2:
        raise NoData(f"the question names {'one clock hour' if len(found) == 1 else 'more than two clock hours'} ({said}); {WINDOW_READS}")
    between = q[found[0].end():found[1].start()].strip()
    after_between = re.search(r"\bbetween\s*$", q[:found[0].start()]) is not None
    if not (between in ("to", "until", "till", "through", "-") or (between == "and" and after_between)):
        raise NoData(f"the question names two clock hours this answer cannot read as one daily window ({said}); {WINDOW_READS}")
    start, end = hours
    if start == end:
        raise NoData(f"the question names a window that begins and ends at the same clock hour ({said}); {WINDOW_READS}")
    inside = list(range(start, end)) if start < end else list(range(start, 24)) + list(range(0, end))
    return {"start": start, "end": end, "hours": inside, "words": f"from {_clock_said(start)} to {_clock_said(end)}"}


def _standard(ts, grid):
    """UTC hours ('YYYY-MM-DDTHH:00:00Z') as hours of the grid's standard time: a DatetimeIndex with no zone."""
    return pd.to_datetime(pd.Index(ts), format="%Y-%m-%dT%H:%M:%SZ") + pd.Timedelta(hours=CLOCK[grid][0])


def _in_window(s, grid, hours):
    """A series indexed by UTC hours, cut to the hours of the day of a window and indexed by the grid's standard-time hour (SLOT)."""
    t = _standard(s.index, grid)
    keep = t.hour.isin(hours)
    out = s[keep]
    out.index = t[keep].strftime(SLOT)
    return out


def _clocks_said(grids):
    names = sorted({CLOCK[g][1] for g in grids})
    if len(names) == 1:
        return f"{names[0]} all year"
    return "each grid's own standard time all year: " + "; ".join(f"{g} on {CLOCK[g][1]}" for g in grids)


def _hub_rows(grid, market, node, in_dir, lo=None, hi=None, cols=("ts_utc", "value", "retrieved_at")):
    """One hub's day-ahead rows: the history first, the daily table only where the history lacks the hour."""
    def keep(c):
        k = (c["market"] == market) & (c["node"] == node)
        if lo is not None:
            k = k & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi)
        return k
    hist = "ercot_all_hub_prices_history" if grid == "ERCOT" else "iso_hub_prices_history"
    use = ["ts_utc", "value", "market", "node", "retrieved_at"]
    got = [read_table(hist, in_dir, usecols=use, keep=keep)[list(cols)].assign(table=hist),
           read_table("iso_dam_hub_prices", in_dir, usecols=use, keep=keep)[list(cols)].assign(table="iso_dam_hub_prices")]
    d = pd.concat(got).drop_duplicates("ts_utc", keep="first")
    return d[d["ts_utc"].str.endswith(":00:00Z")]


def _prices(grid, in_dir, a, b, hours=None):
    """({hour: the grid's day-ahead price, the plain mean of its hubs}, the newest read of the rows by table, hub-hours by table).
    `hours` (session 23040): the hours of the day of a daily window, on the grid's standard time; only those are kept and counted."""
    lo, hi = a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ")
    per_hub, reads, counts = [], {}, {}
    for market, node in HUBS[grid]:
        d = _hub_rows(grid, market, node, in_dir, lo, hi)
        if hours is not None:
            d = d[_standard(d["ts_utc"], grid).hour.isin(hours)]
        for t, g in d.groupby("table"):
            reads[t] = max(reads.get(t, ""), g["retrieved_at"].max())
            counts[t] = counts.get(t, 0) + len(g)
        per_hub.append(d.set_index("ts_utc")["value"].astype(float))
    p = pd.concat(per_hub, axis=1).dropna()      # an hour every hub of the grid holds
    return p.mean(axis=1), reads, counts


def _rate_rows(grid, in_dir, lo=None, hi=None):
    def keep(c):
        k = (c["entity"] == BA[grid]) & (c["variable"] == CI_VARIABLE) & (c["value"] != "")
        if lo is not None:
            k = k & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi)
        return k
    return read_table(CI_TABLE, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"], keep=keep).drop_duplicates("ts_utc", keep="last")


def _rates(grid, in_dir, a, b):
    d = _rate_rows(grid, in_dir, a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ"))
    return d.set_index("ts_utc")["value"].astype(float), (d["retrieved_at"].max() if len(d) else "")


def _period(question, in_dir, grids, asked):
    """(start, end, words): a calendar year named, else the twelve whole months to the latest whole month every series asked for holds."""
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year, or the last twelve whole months")
    if years:
        a = pd.Timestamp(f"{years[0]}-01-01", tz="UTC")
        return a, a + pd.DateOffset(years=1), f"in {years[0]}"
    last = []
    for g in grids:
        if "co2" in asked or asked == ["co2m"]:      # the marginal rate alone has no latest hour of its own: the average series bounds the months
            d = _rate_rows(g, in_dir)
            if d.empty:
                raise NoData(f"no hourly CO2 rate is held for {g} ({BA[g]})")
            last.append(d["ts_utc"].max())
        if "price" in asked:
            for market, node in HUBS[g]:
                d = _hub_rows(g, market, node, in_dir, cols=("ts_utc",))
                if d.empty:
                    raise NoData(f"no day-ahead price is held for {node}")
                last.append(d["ts_utc"].max())
    newest = pd.Timestamp(min(last))      # the newest hour every series asked for holds
    end = (newest + pd.Timedelta(hours=1)).to_period("M").to_timestamp().tz_localize("UTC")      # the start of the month after the last whole one
    a = end - pd.DateOffset(months=12)
    return a, end, f"in the twelve months from {a.strftime('%Y-%m')} to {(end - pd.Timedelta(days=1)).strftime('%Y-%m')}"


def compute(in_dir=None, question=None, _co2_out=None):
    w = _words(question)
    # session 23040 (the fifth thirty's gc03): a daily window between two clock hours, read before anything else; beside a window, "each
    # day" and "daily" say how the load runs and name no span
    window = _window(question)
    # session 23052: "16 hours per day" and "half of each day" count the load's hours and name no span either; what they lack is the
    # two clock hours, and the refusal below says so (they were refused as the span "per day")
    w_span = re.sub(r" hours (?:a|per|each|every) day | (?:half|part) of (?:each|the) day ", " ", w)
    span = SPAN_NOT_READ.search(re.sub(r" (?:each day|every day|daily) ", " ", w_span) if window else w_span)
    if span:
        raise NoData(f"the question names a span this answer does not read ({span.group(1)}); it reads a calendar year named, or the last twelve whole months"
                     ", each month of them when asked by month, and a load that runs only between two clock hours every day")
    as_engine = " " + re.sub(r"[^a-z0-9%-]+", " ", (question or "").lower()) + " "      # the words as engine.pick matched them
    # chain 910 (session 23065, the seventh thirty's ic03): a window set "against a load in every hour" was given the window alone. The
    # dollars of the two are read by window_against_flat; a question this answer gets with both (its tons, or no word of dollars) is
    # refused by name, and not answered with the window alone
    if window is not None and any(k in as_engine for k in AGAINST_EVERY_HOUR):
        raise NoData("the question sets a load in a daily window against the same load in every hour; this answer reads one of the two, and "
                     "the window's day-ahead dollars against every hour's are read by window_against_flat (it gives no CO2)")
    if window is None and any(k in as_engine for k in ONLY_WORDS) and not any(k in as_engine for k in FLAT_WORDS):
        raise NoData(f"the question asks for a load that runs only part of the time, and names no two clock hours; {WINDOW_READS}, and a load "
                     "in every hour")
    unsaid = window is None and draw_unsaid(question)      # session 23093: a data center that does not say when it draws, read as flat
    by_month = BY_MONTH.search(w) is not None      # session 23040 (gc02): the months of the period, each grid's ranked on its own
    # chain 910 (session 23017, the third twenty's k10): "real-time energy" was given day-ahead dollars
    rt = re.search(r" (real time|realtime|rtm|rt|spot|15 minute|five minute|5 minute) ", " " + re.sub(r"[^a-z0-9]+", " ", (question or "").lower()) + " ")
    if rt:
        raise NoData(f"the question asks for {rt.group(1)} prices; this answer prices the load at each grid's day-ahead hourly prices and reads no "
                     "real-time price")
    mw, stated = _mw(question)
    grids = _grids(question)
    asked = _asked(question)
    if _co2_out is not None:      # session 23101: asked again for the dollars alone, the CO2 not held named on the card
        asked = [m for m in asked if m != "co2"]
    # session 23027: the marginal rate (the twenty's n03 refused it by name until the table was read here). A grid with no AVERT region held
    # is left out by name; the table is opened before any large table, so that a machine without it refuses at once and names it
    no_marginal = []
    if "co2m" in asked:
        no_marginal = [g for g in grids if g not in rm.REGION]
        grids = [g for g in grids if g in rm.REGION]
        if not grids:
            raise NoData(rm.not_held(", ".join(no_marginal)))
        for g in grids:
            rm.profile(g, in_dir)
    limited = [m for m in asked if m != "co2m"]      # the measures an hour can lack: the marginal profile holds every hour
    what = HELD_WORDS["both" if len(limited) == 2 else limited[0]] if limited else "an hourly CO2 rate"
    a, b, words = _period(question, in_dir, grids, asked)
    total = int((b - a) / pd.Timedelta(hours=1))
    every = pd.Index(pd.date_range(a, b - pd.Timedelta(hours=1), freq="h").strftime("%Y-%m-%dT%H:%M:%SZ"))
    in_day = window["hours"] if window else None
    if window:
        # session 23040: the period's days are each grid's own standard-time days, and an hour is named by that clock (SLOT), so that two
        # grids are compared over the same clock hours of the same days; the floor is of the window's own hours in the period
        every = pd.Index([t.strftime(SLOT) for t in pd.date_range(a, b - pd.Timedelta(hours=1), freq="h") if t.hour in in_day])
        total = len(every)
        period_said = f"the window's hours {words}"
    else:
        period_said = f"the hours {words}"
    held, left = {}, []
    for g in grids:
        shift = pd.Timedelta(hours=-CLOCK[g][0] if window else 0)      # the UTC hours of the grid's standard-time period
        price, preads, pcounts = _prices(g, in_dir, a + shift, b + shift, in_day) if "price" in asked else (None, {}, {})
        rate, cread = _rates(g, in_dir, a + shift, b + shift) if "co2" in asked else (None, "")
        if window:
            price = None if price is None else _in_window(price, g, in_day)
            rate = None if rate is None else _in_window(rate, g, in_day)
        own = (every if price is None and rate is None else price.index if rate is None else rate.index if price is None
               else price.index.intersection(rate.index))
        if len(own) < FLOOR * total:
            left.append({"grid": g, "hours_price": None if price is None else int(len(price)), "hours_rate": None if rate is None else int(len(rate)),
                         "hours_held": int(len(own)), "hours_period": total})
            continue
        held[g] = (price, rate, preads, pcounts, cread, own)
    if not held and _co2_out is None and "price" in asked and "co2" in asked and "co2m" not in asked and left and all(
            (x["hours_price"] or 0) >= FLOOR * x["hours_period"] for x in left):
        # chain 910 (session 23101, the eleventh thirty's mc01, a flat 250 MW load in SPP in 2025, its bill and its CO2): no grid named holds an
        # hourly CO2 rate in 95 percent of the hours, and each holds its price. The dollars are given, and the CO2 is named as not held with
        # its counts; no missing hour is filled, and the year's mean rate is not set on the hours that lack one
        return compute(in_dir, question, _co2_out=left)
    if not held:
        raise NoData(f"no grid named holds {what} in at least 95 percent of {period_said}: "
                     + "; ".join(f"{x['grid']} {x['hours_held']:,} of {x['hours_period']:,} hours" for x in left))
    joint = None
    for g, v in held.items():
        joint = v[5] if joint is None else joint.intersection(v[5])
    if len(joint) < FLOOR * total:
        raise NoData(f"the grids named hold {what} together in {len(joint):,} of the {total:,} {'window ' if window else ''}hours {words}, under 95 percent")
    joint = sorted(joint)
    months = pd.Series([h[:7] for h in joint], index=joint)
    a_day = len(in_day) if window else 24
    by = {m: list(hrs) for m, hrs in months.groupby(months).groups.items()}
    whole = {m: len(hrs) >= 0.99 * pd.Period(m, "M").days_in_month * a_day for m, hrs in by.items()}
    if by_month and sum(whole.values()) < 2:
        # session 23040: the months are ranked only when at least two hold 99 percent of their hours; a short month is never ranked
        raise NoData(f"the question asks for the months, and {sum(whole.values())} of the {len(by)} months {words} "
                     f"hold{'s' if sum(whole.values()) == 1 else ''} 99 percent of {'the window' + chr(39) + 's' if window else 'its'} hours in the "
                     "comparison; a month under that is not ranked against a whole one, and fewer than two are left to rank")

    def more(g, m=None):
        """session 23040: the columns of the two new readings, on every row of an answer that takes one (an older answer's file is as before)."""
        x = {}
        if by_month:
            x["ranked"] = "" if m is None else "yes" if whole[m] else "no"
        if window:
            x.update({"window_start": window["start"], "window_end": window["end"], "clock": CLOCK[g][1]})
        return x
    rows = []
    for g, (price, rate, preads, pcounts, cread, _own) in held.items():
        ptable = "ercot_all_hub_prices_history" if g == "ERCOT" else "iso_hub_prices_history"
        marginal, mread = None, ""
        if "co2m" in asked and window:      # the marginal rate's reader takes UTC hours: the window's hours go to it as UTC and come back by the clock
            utc = (pd.to_datetime(pd.Index(joint)) - pd.Timedelta(hours=CLOCK[g][0])).strftime("%Y-%m-%dT%H:00:00Z")
            marginal, mread = rm.rates(g, list(utc), in_dir)
            marginal.index = joint
        elif "co2m" in asked:
            marginal, mread = rm.rates(g, joint, in_dir)
        for m, hrs in by.items():
            in_month = pd.Period(m, "M").days_in_month * a_day
            if price is not None:
                rows.append({"grid": g, "measure": "price", "month": m, "mw": mw, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(price.loc[hrs].sum()), 4), "unit": "USD per MWh summed over the hours", "table": ptable,
                             "tables": "; ".join(f"{t} {n} hub-hours" for t, n in sorted(pcounts.items())), "read": preads.get(ptable) or max(preads.values()),
                             **more(g, m)})
            if rate is not None:
                rows.append({"grid": g, "measure": "co2", "month": m, "mw": mw, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(rate.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours", "table": CI_TABLE,
                             "tables": f"{CI_TABLE} {BA[g]} {CI_VARIABLE}", "read": cread, **more(g, m)})
            if marginal is not None:
                rows.append({"grid": g, "measure": "co2_marginal", "month": m, "mw": mw, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(marginal.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours (the marginal rate)",
                             "table": rm.TABLE, "tables": f"{rm.TABLE} {rm.REGION[g]} {rm.VARIABLE}", "read": mread, **more(g, m)})
    for x in left:      # a grid named and not kept: its counts, so that the card can say why (no figure of it is in the CSV)
        rows.append({"grid": x["grid"], "measure": "left out", "month": "", "mw": mw, "hours": x["hours_held"], "hours_in_month": x["hours_period"], "sum": "",
                     "unit": f"hours with a price {x['hours_price']}; with a rate {x['hours_rate']}; with what is asked {x['hours_held']}; in the period {x['hours_period']}",
                     "table": CI_TABLE if "co2" in asked else "iso_hub_prices_history", "tables": "", "read": "", **more(x["grid"])})
    for g in no_marginal:      # a grid named with no marginal rate held: named in the CSV too, with no figure
        rows.append({"grid": g, "measure": "left out", "month": "", "mw": mw, "hours": 0, "hours_in_month": total, "sum": "",
                     "unit": "no marginal CO2 rate is held for this grid (EPA AVERT's hourly table holds Texas and California only)",
                     "table": rm.TABLE, "tables": "", "read": "", **more(g)})
    co2_words = {("co2",): "how much CO2 did it carry at each grid's average hourly rate",
                 ("co2m",): "how much CO2 did it carry at EPA AVERT's marginal rate",
                 ("co2", "co2m"): "how much CO2 did it carry at each grid's average hourly rate and at EPA AVERT's marginal rate"}
    carbon = tuple(m for m in asked if m != "price")
    load = (f"a {{mw}} MW load running only {window['words']} each day ({_clocks_said(list(held))})" if window else "a flat {mw} MW load")
    thing = ("What did " + load + " pay for day-ahead energy" + (", and " + co2_words[carbon] if carbon else "")) if "price" in asked else \
        ("H" + co2_words[carbon][1:]).replace("did it carry", "did " + load + " carry")
    asks = (thing.format(mw=fmt(mw, 0)) + f", {words}, on {', '.join(held)}?"
            + (" (By month: on each grid the month with the highest and the month with the lowest figure are named, and the file holds every month.)"
               if by_month else "")
            + ("" if stated else " (No size was named: the figures are for 1 MW.)")
            + (f" ({DRAW_UNSAID_ASKS})" if unsaid else "")      # session 23093
            + "".join(f" (Its CO2 is not given: {x['grid']} holds an hourly CO2 rate in {x['hours_rate']:,} of the {x['hours_period']:,} hours.)"
                      for x in (_co2_out or []))      # session 23101
            + "".join(f" ({x['grid']} was named and is left out: it holds {what} in under 95 percent of the hours.)" for x in left)
            + "".join(f" ({g} was named and is left out: no marginal rate is held for it.)" for g in no_marginal))
    priced = [t for t in TABLES if t not in (CI_TABLE, rm.TABLE)]
    used = [t for t in TABLES if (t == CI_TABLE and "co2" in asked) or (t == rm.TABLE and "co2m" in asked)
            or (t in priced and "price" in asked and (t != "ercot_all_hub_prices_history" or "ERCOT" in held)
                and (t != "iso_hub_prices_history" or set(held) - {"ERCOT"}))]
    return rows, {"tables": [table_line(t, in_dir) for t in used], "asks": asks, "words": words, "first": joint[0], "last": joint[-1],
                  "hours_period": total, "left": left, "no_marginal": no_marginal, "stated": stated, "asked": asked, "what": what,
                  "window": window, "by_month": by_month, "clock": _clocks_said(list(held)) if window else "", "draw_unsaid": unsaid,
                  "co2_out": list(_co2_out or [])}


MEASURES = ("price", "co2", "co2_marginal")
# session 23040: a month's figure by measure: (the rows' measure, its name in the numbers, the scale of MW x the summed rate, decimals)
BY_MEASURE = (("price", "usd", 1.0, 2), ("co2", "t", 0.001, 3), ("co2_marginal", "t_marginal", 0.001, 3))


def numbers(rows):
    kept = sorted({r["grid"] for r in rows if r["measure"] in MEASURES})
    mw = float(rows[0]["mw"])
    n = {"mw": mw, "grids": len(kept)}
    usd, t, tm = {}, {}, {}
    for g in kept:
        k = g.lower()
        p = [r for r in rows if r["grid"] == g and r["measure"] == "price"]
        c = [r for r in rows if r["grid"] == g and r["measure"] == "co2"]
        m = [r for r in rows if r["grid"] == g and r["measure"] == "co2_marginal"]
        h = sum(int(r["hours"]) for r in (p or c or m))
        n["hours"] = h
        n["hours_period"] = sum(int(r["hours_in_month"]) for r in (p or c or m))
        if p:
            sp = sum(float(r["sum"]) for r in p)
            usd[g] = n[f"{k}_usd"] = round(mw * sp, 2)
            n[f"{k}_usd_mwh"] = round(sp / h, 4)
        if c:
            sc = sum(float(r["sum"]) for r in c)
            t[g] = n[f"{k}_t"] = round(mw * sc / 1000, 3)
            n[f"{k}_kg_mwh"] = round(sc / h, 4)
        if m:      # session 23027: the same hours at EPA AVERT's marginal rate
            sm = sum(float(r["sum"]) for r in m)
            tm[g] = n[f"{k}_t_marginal"] = round(mw * sm / 1000, 3)
            n[f"{k}_kg_mwh_marginal"] = round(sm / h, 4)
            if c:
                n[f"{k}_marginal_over_average"] = round(sm / sc, 4)
    n["mwh"] = round(mw * n["hours"], 3)
    if len(kept) > 1 and usd:
        n["lowest_cost_grid"], n["highest_cost_grid"] = min(usd, key=usd.get), max(usd, key=usd.get)
        n["usd_apart"] = round(max(usd.values()) - min(usd.values()), 2)
    if len(kept) > 1 and t:
        n["lowest_co2_grid"], n["highest_co2_grid"] = min(t, key=t.get), max(t, key=t.get)
        n["t_apart"] = round(max(t.values()) - min(t.values()), 3)
    if len(kept) > 1 and tm:
        n["lowest_co2_marginal_grid"], n["highest_co2_marginal_grid"] = min(tm, key=tm.get), max(tm, key=tm.get)
        n["t_apart_marginal"] = round(max(tm.values()) - min(tm.values()), 3)
    figures = [r for r in rows if r["measure"] in MEASURES]
    if figures and str(figures[0].get("window_start", "")) != "":      # session 23040: a daily window, as its rows name it
        n["window_start"], n["window_end"] = int(figures[0]["window_start"]), int(figures[0]["window_end"])
        n["window_hours_a_day"] = (n["window_end"] - n["window_start"]) % 24
    if any(r.get("ranked") == "yes" for r in figures):      # session 23040: by month, each grid's months ranked on their own
        n["months_ranked"] = len({r["month"] for r in figures if r.get("ranked") == "yes"})
        n["months_not_ranked"] = len({r["month"] for r in figures if r.get("ranked") != "yes"})
        for g in kept:
            for measure, key, scale, nd in BY_MEASURE:
                ranked = sorted((r for r in figures if r["grid"] == g and r["measure"] == measure and r.get("ranked") == "yes"), key=lambda r: r["month"])
                if not ranked:
                    continue
                # of two months level, the earlier: max and min keep the first they meet
                for word, r in (("top", max(ranked, key=lambda r: float(r["sum"]))), ("low", min(ranked, key=lambda r: float(r["sum"])))):
                    k = f"{g.lower()}_{key}_{word}_month"
                    n[k] = r["month"]
                    n[k + "_value"] = round(mw * float(r["sum"]) * scale, nd)
                    n[k + "_hours"] = int(r["hours"])
                    n[k + "_per_mwh"] = round(float(r["sum"]) / int(r["hours"]), 4)
    return n


def _list(parts):
    parts = [x for x in parts if x]
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def card(rows, meta, n):
    has_usd, has_t = any(r["measure"] == "price" for r in rows), any(r["measure"] == "co2" for r in rows)
    has_m = any(r["measure"] == "co2_marginal" for r in rows)      # session 23027: tons at the marginal rate
    kept = sorted({r["grid"] for r in rows if r["measure"] in MEASURES},
                  key=lambda g: n[g.lower() + ("_usd" if has_usd else "_t" if has_t else "_t_marginal")])
    mw = n["mw"]
    share = n["hours"] / meta["hours_period"] * 100
    limited = has_usd or has_t      # the marginal profile holds every hour: asked alone, the hours are the period's own
    win, by_month = meta.get("window"), bool(meta.get("by_month"))      # session 23040: the two readings; neither is in an older meta
    if win:      # the first sentence says the window and the hours counted
        over = (f"over the {'same ' if len(kept) > 1 else ''}{fmt(n['hours'], 0)} hours of that window {'every grid compared' if len(kept) > 1 else 'it'} "
                f"holds ({fmt(share, 1)}% of the window's {fmt(meta['hours_period'], 0)} hours in the period)") if limited else \
            f"over the window's {fmt(n['hours'], 0)} hours in the period"
        load = f"A {fmt(mw, 0)} MW load running only {win['words']} each day, on {meta['clock']},"
    else:
        over = (f"over the {'same ' if len(kept) > 1 else ''}{fmt(n['hours'], 0)} hours {'every grid compared' if len(kept) > 1 else 'it'} holds "
                f"({fmt(share, 1)}% of the period's {fmt(meta['hours_period'], 0)})") if limited else f"over the period's {fmt(n['hours'], 0)} hours"
        load = f"A flat {fmt(mw, 0)} MW load"
        if meta.get("draw_unsaid"):      # session 23093: said in the first sentence, before any figure, with how to ask for another draw
            load = (f"The question does not say when the data center draws its power, so it is read as flat, the same {fmt(mw, 0)} MW in every "
                    f"hour ({DRAW_ANOTHER}). A flat {fmt(mw, 0)} MW load")
    avg = " at the average rate" if has_m else ""

    def of(g, per=False):
        k = g.lower()
        if per:
            return _list([(f"USD {fmt(n[k + '_usd_mwh'], 2)}" if has_usd else ""), (f"{fmt(n[k + '_kg_mwh'], 1)} kg of CO2{avg}" if has_t else ""),
                          (f"{fmt(n[k + '_kg_mwh_marginal'], 1)} kg of CO2 at the marginal rate" if has_m else "")])
        return _list([(f"USD {fmt(n[k + '_usd'] / 1e6, 1)} million" if has_usd else ""), (f"{fmt(n[k + '_t'], 0)} t of CO2{avg}" if has_t else ""),
                      (f"{fmt(n[k + '_t_marginal'], 0)} t of CO2 at the marginal rate" if has_m else "")])
    # session 23017: the first sentence names the price whenever it gives dollars. Session 23027 (the fourth thirty's fc06): a grid named
    # and left out is named in the first sentence too, where before only the paragraph said so
    out_first = "".join(f". {x['grid']} was named and is left out: it holds {meta['what']} in {fmt(x['hours_held'], 0)} of the period's "
                        f"{fmt(x['hours_period'], 0)} hours"
                        + (f" (asked for dollars alone it is compared: {fmt(x['hours_price'], 0)} of those hours hold its price)"
                           if has_usd and has_t and (x.get("hours_price") or 0) >= FLOOR * x["hours_period"] else "") for x in meta["left"])
    out_first += "".join(f". {g} was named and is left out: no marginal rate is held for it" for g in meta.get("no_marginal", []))
    # session 23101: the CO2 asked and not held, said in the first sentence with its counts
    co2_out = meta.get("co2_out", [])
    if co2_out:
        out_first += (f". Its CO2 is not given: {co2_out[0]['grid']}'s hourly CO2 rate is held in {fmt(co2_out[0]['hours_rate'], 0)} of the "
                      f"period's {fmt(co2_out[0]['hours_period'], 0)} hours"
                      + "".join(f", {x['grid']}'s in {fmt(x['hours_rate'], 0)}" for x in co2_out[1:])
                      + ", under the 95 percent this answer needs, and no missing hour is filled")
    head = f"{load} {meta['words']}" + (", at day-ahead prices" if has_usd else "")
    whole = "; ".join(f"{g} {of(g)}" for g in kept) + f", {over}"
    first = "price" if has_usd else "co2" if has_t else "co2_marginal"
    why = ""
    if by_month:
        # session 23040 (the fifth thirty's gc02): the months, each grid's own. A month under 99 percent of its hours is named and not ranked
        def named(m):
            return pd.Period(m, "M").strftime("%B %Y")

        def months_of(g, long=False):
            parts = []
            for key, verb, said, per in (
                    ("usd", "cost the most", lambda v: f"USD {fmt(v / 1e6, 2)} million", lambda v: f"USD {fmt(v, 2)} per MWh"),
                    ("t", f"carried the most CO2{avg}", lambda v: f"{fmt(v, 0)} t", lambda v: f"{fmt(v, 1)} kg per MWh"),
                    ("t_marginal", "carried the most CO2 at the marginal rate", lambda v: f"{fmt(v, 0)} t", lambda v: f"{fmt(v, 1)} kg per MWh")):
                top, low = f"{g.lower()}_{key}_top_month", f"{g.lower()}_{key}_low_month"
                if top not in n:
                    continue
                if long:
                    parts.append(f"it {verb} in {named(n[top])}, {said(n[top + '_value'])} over the {fmt(n[top + '_hours'], 0)} hours counted in it "
                                 f"({per(n[top + '_per_mwh'])}), and the least in {named(n[low])}, {said(n[low + '_value'])} over "
                                 f"{fmt(n[low + '_hours'], 0)} hours ({per(n[low + '_per_mwh'])})")
                else:
                    parts.append(f"it {verb} in {named(n[top])} ({said(n[top + '_value'])}) and the least in {named(n[low])} ({said(n[low + '_value'])})")
            return "; ".join(parts)
        short = sorted({(r["month"], int(r["hours"]), int(r["hours_in_month"])) for r in rows if r["measure"] == first and r.get("ranked") == "no"})
        short_said = ", ".join(f"{named(m)} ({fmt(h, 0)} of {fmt(of_, 0)} hours)" for m, h, of_ in short)
        their = "their" if len(short) > 1 else "its"
        sub = (head + ", by month: " + "; ".join(f"on {g} {months_of(g)}" for g in kept) + f", of the {n['months_ranked']} months ranked"
               + (f"; not ranked, under 99 percent of {their} hours in the comparison: {short_said}" if short else "")
               + (f", {over}" if win else "") + out_first)
        why = ("By month, each month's figure is of the hours counted in it, a month ranks on its total (a month with fewer days has fewer hours), "
               "and of two months level the earlier is named; the months of one grid are not set against another's. "
               + " ".join(f"On {g} {months_of(g, True)}." for g in kept) + " "
               + (f"Not ranked, because under 99 percent of {their} hours are in the comparison and a short month is not set against a whole one: "
                  f"{short_said}. " if short else "")
               + f"The whole period: {whole}. ")
    else:
        sub = head + ": " + whole + out_first
    if has_t and cc.applies(kept):      # session 23047 (find C910-F9): the first sentence points to the caution on CAISO's average rate
        sub += ". " + cc.SHORT
    per_words = _list([("day-ahead energy" if has_usd else ""), ("CO2 at the grid's average rate in each hour" if has_t else ""),
                       ("CO2 at EPA AVERT's marginal rate for the hour" if has_m else "")])
    if win:
        # session 23040 (gc03): the window and its clock, said before any figure
        later = f"from {_clock_said(win['start'] + 1)} to {_clock_said(win['end'] + 1)}"
        why += (f"The load takes {fmt(mw, 0)} MW in the {n['window_hours_a_day']} hours of each day {win['words']} and none in the others: "
                f"{fmt(n['mwh'], 0)} MWh over the hours counted. The hours of the day are on {meta['clock']}, with no daylight saving shift, as the "
                f"ERW's curtailment answers count theirs: while daylight time is in force the same hours read {later} on a clock set to it. The "
                "period's days and months are on that standard clock too, and the share of hours held is of the window's own hours. ")
    else:
        why += f"A flat load takes {fmt(mw, 0)} MW in every hour: {fmt(n['mwh'], 0)} MWh over those hours. "
        if meta.get("draw_unsaid"):      # session 23093
            why += ("The question names a data center and not when it draws its power, so the ERW reads it as flat; a data center that draws "
                    "more in some hours than others pays and carries what its own hours do, which a window of clock hours asks for. ")
    why += f"Per MWh, {per_words}: " + "; ".join(f"{g} {of(g, True)}" for g in kept) + ". "
    if len(kept) > 1 and has_usd:
        why += f"The lowest cost was on {n['lowest_cost_grid']} and the highest on {n['highest_cost_grid']}, USD {fmt(n['usd_apart'] / 1e6, 2)} million apart. "
    if len(kept) > 1 and has_t:
        why += f"The least CO2{avg} was on {n['lowest_co2_grid']} and the most on {n['highest_co2_grid']}, {fmt(n['t_apart'], 0)} t apart. "
    if len(kept) > 1 and has_m:
        why += (f"At the marginal rate the least CO2 was on {n['lowest_co2_marginal_grid']} and the most on {n['highest_co2_marginal_grid']}, "
                f"{fmt(n['t_apart_marginal'], 0)} t apart. ")
    if has_t and has_m:
        why += ("The tons at the marginal rate are " + _list([f"{fmt(n[g.lower() + '_marginal_over_average'], 2)} times those at the average rate on {g}"
                                                             for g in kept]) + ". ")
    if len(kept) > 1 and has_usd and has_t and n["lowest_cost_grid"] != n["lowest_co2_grid"]:
        why += "The grid with the lowest cost is not the grid with the least CO2. "
    for x in meta["left"]:
        why += (f"{x['grid']} was named and is not in it: it holds {meta['what']} in {fmt(x['hours_held'], 0)} of the period's "
                f"{fmt(x['hours_period'], 0)} hours, under 95 percent. ")
    for g in meta.get("no_marginal", []):
        why += f"{g} was named and is not in it: {rm.not_held(g)}. "
    for x in meta.get("co2_out", []):      # session 23101
        why += (f"The CO2 was asked and is not given: {x['grid']}'s hourly CO2 rate (EIA-930, carbon_intensity_hourly) is held in "
                f"{fmt(x['hours_rate'], 0)} of the period's {fmt(x['hours_period'], 0)} hours. The tons over the hours held would leave out the "
                "others, and the year's mean rate set on the hours that lack one would be a figure the ERW does not hold, so neither is given. ")
    lacking = sorted({r["month"] for r in rows if r["measure"] == first and int(r["hours"]) < 0.99 * int(r["hours_in_month"])})
    if lacking and not by_month:      # by month they are named above, with their counts
        why += "Months with under 99 percent of their hours in the comparison: " + ", ".join(lacking) + ". "
    if has_usd:
        why += ("The price is the day-ahead hourly price at each grid's main hubs (ERCOT's hub average; the plain mean of CAISO's SP15 and NP15; of SPP's "
                "North and South hubs). Energy only: no transmission, capacity, delivery or ancillary charge. ")
    if has_t:
        why += ("The rate is EIA-930's CO2 of the electricity consumed over demand, by balancing authority (carbon_intensity_hourly, intensity_demand). "
                "An average rate is not the marginal plant's: these tons are what the grid's average MWh carried in those hours, not what adding the load "
                "would add. ")
        if cc.applies(kept):      # session 23047
            why += cc.caution(meta.get("first"), meta.get("last"))
    if has_m:
        why += (f"The marginal rate of an hour is {rm.WORDS}. {rm.CAVEAT} A marginal rate reads what a small change in load adds; a load of "
                f"{fmt(mw, 0)} MW in every hour is not a small change, and what such a load would add over years is not in these figures. ")
    why += ("The figures are of the hours counted, not of the whole period; no missing hour is filled. NYISO, ISO-NE and MISO are held under a license "
            "the ERW does not have; PJM's prices are not in the warehouse.")
    series = []
    if has_usd:
        series.append({"name": "Day-ahead energy, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [round(n[g.lower() + "_usd_mwh"], 2) for g in kept]})
    if has_t:
        series.append({"name": "CO2 at the average rate, kg per MWh, divided by 10", "type": "bar", "unit": "10 kg/MWh",
                       "values": [round(n[g.lower() + "_kg_mwh"] / 10, 2) for g in kept]})
    if has_m:
        series.append({"name": "CO2 at the marginal rate, kg per MWh, divided by 10", "type": "bar", "unit": "10 kg/MWh",
                       "values": [round(n[g.lower() + "_kg_mwh_marginal"] / 10, 2) for g in kept]})
    chart = {"kind": "bars_free", "x": kept, "x_label": "Grid", "series": series,
             "y_left_label": " ; ".join(x for x in (("USD per MWh" if has_usd else ""), ("kg CO2 per MWh divided by 10" if has_t or has_m else "")) if x),
             "decimals": 2}
    lo, hi = kept[0], kept[-1]
    outs = []
    if by_month:
        # session 23040: the months ranked, one bar a grid, on the first measure asked for (a month not ranked is not drawn)
        unit, scale, name = (("USD million", 1e-6, "Day-ahead energy, USD million") if has_usd else
                             ("thousand t", 1e-3, "CO2 at the average rate, thousand t") if has_t else
                             ("thousand t", 1e-3, "CO2 at the marginal rate, thousand t"))
        per = 1.0 if has_usd else 0.001      # MW x the summed rate is USD, or kg: tons are a thousandth
        drawn = sorted({r["month"] for r in rows if r["measure"] == first and r.get("ranked") == "yes"})
        chart = {"kind": "bars_free", "x": drawn, "x_label": f"Month ({'the months ranked' if n['months_not_ranked'] else 'every month of the period'})",
                 "series": [{"name": f"{g}: {name}", "type": "bar", "unit": unit,
                             "values": [round(mw * per * scale * sum(float(r["sum"]) for r in rows if r["grid"] == g and r["measure"] == first and r["month"] == m), 3)
                                        for m in drawn]} for g in kept],
                 "y_left_label": unit, "decimals": 2}
        for g in kept:
            for k2, label, said in (("usd", "day-ahead energy by month", lambda v: f"USD {fmt(v / 1e6, 2)} million"),
                                    ("t", "CO2 at the average rate by month", lambda v: f"{fmt(v, 0)} t"),
                                    ("t_marginal", "CO2 at the marginal rate by month", lambda v: f"{fmt(v, 0)} t")):
                top, low = f"{g.lower()}_{k2}_top_month", f"{g.lower()}_{k2}_low_month"
                if top in n:
                    outs.append(callout(f"{g}: {label}", n[low], said(n[low + "_value"]), n[top], said(n[top + "_value"]), ""))
    if has_usd:
        outs.append(callout("Day-ahead energy over the hours counted", lo, f"USD {fmt(n[lo.lower() + '_usd'] / 1e6, 2)} million", hi,
                            f"USD {fmt(n[hi.lower() + '_usd'] / 1e6, 2)} million", ""))
    if has_t:
        outs.append(callout("CO2 at the average hourly rate", lo, f"{fmt(n[lo.lower() + '_t'], 0)} t", hi, f"{fmt(n[hi.lower() + '_t'], 0)} t", ""))
    if has_m:
        outs.append(callout("CO2 at EPA AVERT's marginal rate", lo, f"{fmt(n[lo.lower() + '_t_marginal'], 0)} t", hi,
                            f"{fmt(n[hi.lower() + '_t_marginal'], 0)} t", ""))
    outs.append(callout("Hours counted", "of the window in the period" if win else "of the period", fmt(meta["hours_period"], 0), "counted",
                        fmt(n["hours"], 0), ""))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, flat_load_dollars_tons). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d = d[d["measure"].isin(["price", "co2", "co2_marginal"])]
mw = float(d["mw"].iloc[0])
usd, t, tm = {}, {}, {}
for g, x in d.groupby("grid"):
    p, c, m = x[x["measure"] == "price"], x[x["measure"] == "co2"], x[x["measure"] == "co2_marginal"]
    h = int((p if len(p) else c if len(c) else m)["hours"].sum())
    k = g.lower()
    if len(p):
        usd[g] = mw * p["sum"].astype(float).sum()
        print("%%s_usd=%%.2f" %% (k, usd[g]))
        print("%%s_usd_mwh=%%.4f" %% (k, p["sum"].astype(float).sum() / h))
    if len(c):
        t[g] = mw * c["sum"].astype(float).sum() / 1000
        print("%%s_t=%%.3f" %% (k, t[g]))
        print("%%s_kg_mwh=%%.4f" %% (k, c["sum"].astype(float).sum() / h))
    if len(m):
        tm[g] = mw * m["sum"].astype(float).sum() / 1000
        print("%%s_t_marginal=%%.3f" %% (k, tm[g]))
        print("%%s_kg_mwh_marginal=%%.4f" %% (k, m["sum"].astype(float).sum() / h))
        if len(c):
            print("%%s_marginal_over_average=%%.4f" %% (k, m["sum"].astype(float).sum() / c["sum"].astype(float).sum()))
print("hours=%%d" %% h)
print("mwh=%%.3f" %% (mw * h))
if len(usd) > 1:
    print("usd_apart=%%.2f" %% (max(usd.values()) - min(usd.values())))
if len(t) > 1:
    print("t_apart=%%.3f" %% (max(t.values()) - min(t.values())))
if len(tm) > 1:
    print("t_apart_marginal=%%.3f" %% (max(tm.values()) - min(tm.values())))
if "window_start" in d.columns:      # a load that runs only in a daily window: its two clock hours, on the grid's standard time
    a, b = int(d["window_start"].iloc[0]), int(d["window_end"].iloc[0])
    print("window_start=%%d" %% a)
    print("window_end=%%d" %% b)
    print("window_hours_a_day=%%d" %% ((b - a) %% 24))
if "ranked" in d.columns and (d["ranked"] == "yes").any():      # by month: each grid's months ranked on their own; of two level, the earlier
    r = d[d["ranked"] == "yes"].sort_values("month")
    print("months_ranked=%%d" %% r["month"].nunique())
    print("months_not_ranked=%%d" %% (d["month"].nunique() - r["month"].nunique()))
    for (g, measure), x in r.groupby(["grid", "measure"]):
        key = {"price": "usd", "co2": "t", "co2_marginal": "t_marginal"}[measure]
        s = x["sum"].astype(float)
        for word, i in (("top", s.idxmax()), ("low", s.idxmin())):
            k = "%%s_%%s_%%s_month" %% (g.lower(), key, word)
            print("%%s=%%s" %% (k, x.loc[i, "month"]))
            print(("%%s_value=%%.2f" if measure == "price" else "%%s_value=%%.3f") %% (k, mw * s[i] * (1.0 if measure == "price" else 0.001)))
            print("%%s_hours=%%d" %% (k, x.loc[i, "hours"]))
            print("%%s_per_mwh=%%.4f" %% (k, s[i] / x.loc[i, "hours"]))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, flat_load_dollars_tons: reproduces the card's numbers from its CSV",
        "* a measure the question did not ask for has no rows: its columns then print as missing",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        'keep if measure == "price" | measure == "co2" | measure == "co2_marginal"',
        "destring mw hours sum, replace force",
        "* by month (session 23040): a file whose rows carry the column ranked lists each grid's highest and lowest month of each measure,",
        "* dollars for price and tons for the two CO2 measures; a file without the column lists nothing here",
        "* a daily window (session 23040): the columns window_start, window_end and clock name it; the hours are already the window's own",
        'capture gen ranked = ""',
        "preserve",
        'keep if ranked == "yes"',
        "gen double figure = mw * sum",
        'replace figure = figure / 1000 if measure != "price"',
        "gen double fewer = -figure",
        "bysort grid measure (fewer month): gen byte top = _n == 1",
        "bysort grid measure (figure month): gen byte low = _n == 1",
        "format figure %15.3f",
        "list grid measure month figure hours top low if top == 1 | low == 1, noobs",
        "restore",
        'gen double usd = mw * sum if measure == "price"',
        'gen double t = mw * sum / 1000 if measure == "co2"',
        'gen double t_marginal = mw * sum / 1000 if measure == "co2_marginal"',
        "bysort grid measure: egen double h = total(hours)",
        "collapse (sum) usd t t_marginal (max) h (first) mw (count) n_usd = usd n_t = t n_tm = t_marginal, by(grid)",
        "replace usd = . if n_usd == 0",
        "replace t = . if n_t == 0",
        "replace t_marginal = . if n_tm == 0",
        "gen double usd_mwh = usd / (mw * h)",
        "gen double kg_mwh = t * 1000 / (mw * h)",
        "gen double kg_mwh_marginal = t_marginal * 1000 / (mw * h)",
        "gen double marginal_over_average = t_marginal / t",
        "format usd %15.2f",
        "format t t_marginal %15.3f",
        "list grid usd t t_marginal usd_mwh kg_mwh kg_mwh_marginal marginal_over_average h, noobs",
        "quietly summarize usd",
        'display "usd_apart=" %15.2f r(max) - r(min)',
        "quietly summarize t",
        'display "t_apart=" %15.3f r(max) - r(min)',
        "quietly summarize t_marginal",
        'display "t_apart_marginal=" %15.3f r(max) - r(min)',
        'display "hours=" h[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23018): a condition the engine's list (engine.CONDITION) holds since the fourth twenty, which this answer reads
CONDITIONS_READ = (r"summers?", r"winters?", r"springs?", r"autumns?")      # refused by name in compute (SPAN_NOT_READ)


# chain 910 (session 23127, the thirteenth thirty's of01, a data center developer's "A 50 MW campus at SP15 drawing the same power every hour
# of 2024: what was its day-ahead energy bill, and its tons of CO2 at CAISO's average rate?", given no answer: "campus" was not a load word
# and SP15 did not name CAISO). "Campus" and "facility" are load words; SP15 or NP15 names CAISO, and one of the two named alone is the price
# read (in place of the plain mean of both), said in the first sentence and in the method. The CO2 rate stays CAISO's balancing authority's
MATCH = [MATCH[0], tuple(MATCH[1]) + (" campus", " campuses", " facility", " facilities")] + list(MATCH[2:])
NAMED = dict(NAMED, CAISO=tuple(NAMED["CAISO"]) + ("sp15", "np15"))
_CAISO_HUBS_127 = {"sp15": ("caiso_dam", "TH_SP15_GEN-APND"), "np15": ("caiso_dam", "TH_NP15_GEN-APND")}
_compute_127 = compute
_card_127 = card


def compute(in_dir=None, question=None, _co2_out=None):      # noqa: F811
    w = _words(question)
    named = [h for h in _CAISO_HUBS_127 if f" {h} " in w]
    if len(named) != 1:
        return _compute_127(in_dir, question, _co2_out) if _co2_out is not None else _compute_127(in_dir, question)
    keep = HUBS["CAISO"]
    HUBS["CAISO"] = [_CAISO_HUBS_127[named[0]]]
    try:
        rows, meta = _compute_127(in_dir, question, _co2_out) if _co2_out is not None else _compute_127(in_dir, question)
    finally:
        HUBS["CAISO"] = keep
    meta["caiso_hub"] = named[0].upper()
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_127(rows, meta, n)
    h = meta.get("caiso_hub")
    if not h:
        return out
    out["subtitle"] = re.sub(r"\bCAISO (USD|\d)", rf"CAISO at its {h} hub \1", out["subtitle"], count=1)
    out["why"] = out["why"].replace("the plain mean of CAISO's SP15 and NP15", f"CAISO's {h} hub alone, the hub the question names")
    return out


# chain 910 (session 23147, the fourteenth thirty's pb04, a buyer's "For a flat 100 MW load at ERCOT's North hub through 2025, how far apart
# were its day-ahead and real-time energy bills in dollars, and how many tons of CO2 did it carry at the grid's average rate?", refused for
# asking real time). Two mends, for ERCOT alone. One of ERCOT's hubs named (North, Houston, South, West, or the hub average) is the price read,
# as SP15 or NP15 is for CAISO (session 23127): the hub average was read for "ERCOT's North hub" and the card did not say so. And real time
# asked for ERCOT is read beside day-ahead: the same hours the day-ahead answer counts are priced at the hub's real-time 15-minute
# intervals, each hour the mean of its four (what a flat load pays for the hour's MWh), and every one of those hours must hold its four
# intervals, or the count is said. The real-time bill and the day-ahead bill are set one against the other. Real time is not read for CAISO
# or SPP here, in a daily window, or by month: those stay refused by name
_ERCOT_HUBS_147 = {"HB_NORTH": ("north hub", "North hub"), "HB_HOUSTON": ("houston hub", "Houston hub"), "HB_SOUTH": ("south hub", "South hub"),
                   "HB_WEST": ("west hub", "West hub"), "HB_HUBAVG": ("hub average", "hub average")}
_RT_147 = re.compile(r"\b(?:real[- ]?time|realtime|rtm)\b", re.IGNORECASE)
_compute_147 = compute
_numbers_147 = numbers
_card_147 = card


def _ercot_hub_147(question):
    if _grids(question) != ["ERCOT"]:
        return None
    ql = (question or "").lower()
    named = [h for h, (w, _) in _ERCOT_HUBS_147.items() if re.search(rf"\b{w}\b", ql)]
    if len(named) > 1:
        raise NoData("the question names more than one of ERCOT's hubs; this answer prices a load at one")
    return named[0] if named else None


def compute(in_dir=None, question=None, _co2_out=None):      # noqa: F811
    hub = _ercot_hub_147(question)
    rt = _RT_147.search(question or "") is not None and _grids(question) == ["ERCOT"]
    if hub is None and not rt:
        return _compute_147(in_dir, question, _co2_out) if _co2_out is not None else _compute_147(in_dir, question)
    node = hub or "HB_HUBAVG"
    # session 23172 (the fifteenth thirty's qf01, "A 75 MW load in ERCOT drawing only from 8 p.m. to 6 a.m. Central through 2025: what did its
    # real-time energy cost at the North hub, and its tons of CO2 at the grid's average rate?"): real time in a daily window is read, over the
    # window's own hours the day-ahead answer counts (on Central standard time, as that answer names them), each priced at the mean of its
    # four real-time intervals. By month stays refused by name
    if rt and BY_MONTH.search(_words(question)):
        raise NoData("the question asks for real-time prices by month; this answer prices the months at the day-ahead hourly prices only, and "
                     "reads real time beside day-ahead over the period as a whole")
    q2 = _RT_147.sub(" ", question) if rt else question
    keep = HUBS["ERCOT"]
    HUBS["ERCOT"] = [("ercot_dam", node)]
    win = None
    try:
        rows, meta = _compute_147(in_dir, q2, _co2_out) if _co2_out is not None else _compute_147(in_dir, q2)
        if rt:
            if meta.get("by_month"):
                raise NoData("the question asks for real-time prices by month; this answer reads real time beside day-ahead over the period as a whole")
            if "price" not in meta["asked"]:
                raise NoData("the question asks for real time and for no dollars; this answer sets a real-time bill beside the day-ahead one")
            win = meta.get("window")
            # session 23172: a window's hours are named on the grid's standard time (SLOT); the tables' hours are UTC
            shift = pd.Timedelta(hours=-CLOCK["ERCOT"][0]) if win else pd.Timedelta(0)
            a = _naive_172(meta["first"]) + shift
            b = _naive_172(meta["last"]) + shift + pd.Timedelta(hours=1)
            price, _r, _c = _prices("ERCOT", in_dir, a, b, win["hours"] if win else None)
            if win:
                price = _in_window(price, "ERCOT", win["hours"])
            own = price.index
            if "co2" in meta["asked"] and not meta.get("co2_out"):
                rate, _cr = _rates("ERCOT", in_dir, a, b)
                if win:
                    rate = _in_window(rate, "ERCOT", win["hours"])
                own = own.intersection(rate.index)
    finally:
        HUBS["ERCOT"] = keep
    meta["ercot_hub"] = node
    if not rt:
        return rows, meta
    z = "%Y-%m-%dT%H:%M:%SZ"
    lo, hi = a.strftime(z), b.strftime(z)
    d = read_table("ercot_all_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node", "retrieved_at"],
                   keep=lambda c: (c["market"] == "ercot_rtm") & (c["node"] == node) & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi))
    d["value"] = d["value"].astype(float)
    d["hour"] = d["ts_utc"].str[:13] + ":00:00Z"
    g = d.groupby("hour")["value"].agg(["count", "sum"])
    hours = sorted(own)
    # session 23172: each hour counted, as the real-time table names it (UTC); a window's hours are on Central standard time
    utc = {h: ((pd.Timestamp(h) + shift).strftime("%Y-%m-%dT%H:00:00Z") if win else h) for h in hours}
    short = [h for h in hours if utc[h] not in g.index or g.loc[utc[h], "count"] != 4]
    figured = sum(int(r["hours"]) for r in rows if r["measure"] == "price")
    if len(hours) != figured:
        raise NoData(f"the day-ahead hours read again ({len(hours):,}) are not the {figured:,} the answer counts; real time is not set beside them")
    if short:
        raise NoData(f"{len(short):,} of the {len(hours):,} hours the day-ahead answer counts lack one of their four real-time 15-minute intervals "
                     f"at {_ERCOT_HUBS_147[node][1]}; this answer sets real time beside day-ahead over the same hours only, and fills none")
    months = {}
    for h in hours:
        months.setdefault(h[:7], []).append(h)
    mw = rows[0]["mw"]
    read = d["retrieved_at"].max()
    for m, hs in sorted(months.items()):
        base = next(r for r in rows if r["measure"] == "price" and r["month"] == m)
        rows.append({"grid": "ERCOT", "measure": "price_rt", "month": m, "mw": mw, "hours": len(hs), "hours_in_month": base["hours_in_month"],
                     "sum": round(float(sum(g.loc[utc[h], "sum"] / 4 for h in hs)), 4),
                     "unit": "USD per MWh summed over the hours, each hour the mean of its four real-time 15-minute prices",
                     "table": "ercot_all_hub_prices_history", "tables": f"ercot_all_hub_prices_history {node} {4 * len(hs)} real-time intervals",
                     "read": read})
    meta["rt"] = True
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_147([r for r in rows if r["measure"] != "price_rt"])
    rt = [r for r in rows if r["measure"] == "price_rt"]
    if rt:
        s = sum(float(r["sum"]) for r in rt)
        h = sum(int(r["hours"]) for r in rt)
        out["ercot_usd_rt"] = round(out["mw"] * s, 2)
        out["ercot_usd_mwh_rt"] = round(s / h, 4)
        out["usd_rt_less_dam"] = round(out["ercot_usd_rt"] - out["ercot_usd"], 2)
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_147([r for r in rows if r["measure"] != "price_rt"], meta, n)
    node = meta.get("ercot_hub")
    if not node:
        return out
    name = _ERCOT_HUBS_147[node][1]
    if node != "HB_HUBAVG":
        out["subtitle"] = re.sub(r"\bERCOT (USD|\d)", rf"ERCOT at its {name} \1", out["subtitle"], count=1)
        out["why"] = out["why"].replace("(ERCOT's hub average;", f"(ERCOT's {name} ({node}) alone, the hub the question names;", 1)
    if meta.get("rt"):
        d = n["usd_rt_less_dam"]
        way = "more" if d > 0 else "less" if d < 0 else "the same"
        out["subtitle"] += (f". At real-time prices over the same hours it paid USD {fmt(n['ercot_usd_rt'] / 1e6, 1)} million, USD "
                            f"{fmt(abs(d) / 1e6, 2)} million {way} than day-ahead (USD {fmt(n['ercot_usd_mwh_rt'], 2)} per MWh against "
                            f"{fmt(n['ercot_usd_mwh'], 2)})")
        out["why"] += (f" Real time: each of the same hours is priced at the mean of its four real-time 15-minute settlement point prices at "
                       f"ERCOT's {name} ({node}, ercot_all_hub_prices_history), what a load drawing the same MW through the hour pays for its MWh; "
                       "every hour counted holds its four intervals.")
    return out


PY = PY + '''r = pd.read_csv(path, skiprows=skip)      # session 23147: real time over the same hours
r = r[r["measure"] == "price_rt"]
if len(r):
    s = r["sum"].astype(float).sum()
    print("ercot_usd_rt=%.2f" % (mw * s))
    print("ercot_usd_mwh_rt=%.4f" % (s / r["hours"].astype(int).sum()))
    print("usd_rt_less_dam=%.2f" % (mw * s - usd["ERCOT"]))
'''


def _naive_172(t):
    """Session 23172: an hour the day-ahead answer names, UTC ("...Z") or a window's standard-time hour (SLOT), as a timestamp with no zone."""
    t = pd.Timestamp(t)
    return t.tz_convert(None) if t.tzinfo is not None else t


# session 23172 (the fifteenth thirty's qf01, "A 75 MW load in ERCOT drawing only from 8 p.m. to 6 a.m. Central through 2025 ...", taken by no
# answer): a load "drawing only" in a window says it runs part of the time, as "ran only" does. With two clock hours beside it the window is
# read; with none compute refuses by name, as for the other words of ONLY_WORDS
DRAW_ONLY_172 = (" drawing only ", " draws only ", " drew only ", " draw only ", " only drawing ", " only draws ", " only drew ", " only draw ",
                 " drawing power only ", " draws power only ", " drew power only ")
ONLY_WORDS = ONLY_WORDS + DRAW_ONLY_172
MATCH[0] = tuple(MATCH[0]) + DRAW_ONLY_172


# chain 910 (session 23186, the sixteenth thirty's rb04, "Running around the clock at ERCOT's Houston hub over the first half of 2025, what did
# a 60 MW load pay at real-time prices, and how many tons of CO2 came with it?", refused for naming Houston). Two mends. Houston is a place
# this answer reads since session 23147 (one of ERCOT's hubs named is the price read), so the engine no longer refuses the word. And the
# first or the second half of a year named is a period: January to June, or July to December, on the UTC hours as a year is read, answered
# only once it is over; every other part of a year stays refused (a quarter, a season, a month alone)
PLACES = PLACES | {"houston"}
HALF_186 = re.compile(r"\b(first|second|1st|2nd|latter) half of (?:the year )?((?:19|20)\d\d)\b", re.IGNORECASE)
_period_186 = _period


def _period(question, in_dir, grids, asked):      # noqa: F811
    m = HALF_186.search(question or "")
    if not m:
        return _period_186(question, in_dir, grids, asked)
    year, first = int(m.group(2)), m.group(1).lower() in ("first", "1st")
    a = pd.Timestamp(f"{year}-{'01' if first else '07'}-01", tz="UTC")
    b = a + pd.DateOffset(months=6)
    if b > pd.Timestamp.now(tz="UTC"):
        raise NoData(f"the {'first' if first else 'second'} half of {year} is not over; this answer reads a half of a year once it is over")
    return a, b, f"in the {'first' if first else 'second'} half of {year}"


# chain 910 (session 23205, the seventeenth thirty's sb04, "What would a 40 MW load running every hour have paid for day-ahead energy at NP15
# in 2025, with its tons of CO2 at CAISO's average rate?", taken by no answer: no flat word). A load that runs (draws, operates) every hour,
# each hour or all hours is a flat load
RUN_EVERY_205 = tuple(f" {v} {e} hour{s} " for v in ("running", "runs", "ran", "run", "drawing", "draws", "drew", "operating", "operates",
                                                       "operated", "on")
                      for e, s in (("every", ""), ("each", ""), ("all", "s"), ("in every", ""), ("for every", "")))
FLAT_WORDS = FLAT_WORDS + RUN_EVERY_205
MATCH[0] = tuple(MATCH[0]) + RUN_EVERY_205
