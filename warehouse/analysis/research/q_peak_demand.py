"""Research answer: a grid's highest hourly demand in a year, and its day.

Chain 840 (part D2, the twenty's p07). EIA's Hourly Electric Grid Monitor (Form EIA-930), as the warehouse holds it
(eia930_ba_demand_hourly): each balancing authority's demand, MW over the hour (EIA's adjusted value), each hour. The
question names the grid: ERCOT (EIA's ERCO), CAISO (CISO) or the Southwest Power Pool (SWPP). The year is the one it names,
or the latest year held, which the card says; a year's hours are those of the grid's local standard time (ERCOT and
SPP UTC-6, CAISO UTC-8), and a year is answered only when at least 99 percent of its hours are held; when some are not, the
card says it is the highest of the hours held and names the days lacking hours. The day of the peak is given in local time. These are EIA's figures; the grid
operator's own peak can differ slightly (CAISO's is in caiso_area_load_hourly).
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, header_retrieved, read_table, table_line

NAME = "peak_demand_year"
TITLE = "THE YEAR'S HIGHEST HOURLY DEMAND"
ASKS = "What was the highest hourly demand on ERCOT, CAISO or the Southwest Power Pool in a year, and on which day?"
MATCH = [("demand", "load"), ("highest", "peak", "maximum", "record", "most", "lowest", "minimum")]      # chain 840 (the sixth twenty's g01): the year's lowest hour too
AVOID = ("large load", "large-load", "data center", "datacenter", "flat", "forecast", "growth", "grew", "weather", "batter", "curtail", "price")
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool"}
COVERS = {"demand", "load"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["eia930_ba_demand_hourly"]
GRIDS = {"ERCO": ("ERCOT", -6, "America/Chicago", ("ercot", "texas")), "CISO": ("CAISO", -8, "America/Los_Angeles", ("caiso", "california")),
         "SWPP": ("the Southwest Power Pool", -6, "America/Chicago", ("spp", "southwest power pool"))}
CSV_NAME = "erw_2026_research_peak_demand_year.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    named = [ba for ba, (_, _, _, words) in GRIDS.items() if any(f" {w} " in q for w in words)]
    if len(named) != 1:
        raise NoData("the question names no grid this answer reads (ERCOT, CAISO or the Southwest Power Pool), or more than one")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one")
    if " this year " in q:
        raise NoData("this year is not whole yet; this answer reads a whole year")
    return named[0], (years[0] if years else None)


def compute(in_dir=None, question=None):
    ba, year = read_question(question)
    name, off, tz, _ = GRIDS[ba]
    ent = f"eia930:{ba}"
    d = read_table("eia930_ba_demand_hourly", in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "demand_mw"))
    if d.empty:
        raise NoData(f"no demand rows for {name}")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    d = d.assign(local=(t + pd.Timedelta(hours=off)).dt.tz_localize(None), utc=t)
    d["year"] = d["local"].dt.year.astype(str)
    # chain 840 (D2, the sixty's d05): a year is answered when at least 99 percent of its hours are held; the card then says it
    # is the highest of the hours held and names the days the table lacks hours of. Fewer: not answered
    need, held = {}, {}
    for y, g in d.groupby("year"):
        need[y] = pd.date_range(f"{y}-01-01", f"{int(y) + 1}-01-01", freq="h", inclusive="left")
        held[y] = g["local"].nunique()
    near = sorted(y for y in held if held[y] >= 0.99 * len(need[y]))
    if year is not None:
        if year not in near:
            raise NoData(f"the table holds {held.get(year, 0):,} of the hours of {year} for {name}, under 99 percent")
        kind = "the year named"
    else:
        past = [y for y in near if int(y) < pd.Timestamp.now(tz="UTC").year]      # a year not yet over is answered only when named
        if not past:
            raise NoData(f"the table holds no past year for {name} with 99 percent of its hours")
        year, kind = past[-1], "no year was named: the latest past year held"
    g = d[d["year"] == year].copy()
    lacking = sorted({h.strftime("%d %B").lstrip("0") for h in need[year].difference(pd.DatetimeIndex(g["local"].unique()))})
    g["mw"] = g["value"].astype(float)
    top = g.loc[g["mw"].idxmax()]
    low = g.loc[g["mw"].idxmin()]
    low_asked = bool(re.search(r"\b(lowest|minimum)\b", (question or "").lower()))
    month = g.assign(m=g["local"].dt.strftime("%Y-%m")).groupby("m")["mw"].max()
    rows = [{"role": "peak", "hour_utc": top["ts_utc"], "mw": float(top["mw"]), "hours_held": len(g), "table": TABLES[0],
             "read": top.get("retrieved_at") or header_retrieved(TABLES[0], in_dir)}]      # the table has no retrieved_at column: its header's day
    rows.append({"role": "low", "hour_utc": low["ts_utc"], "mw": float(low["mw"]), "hours_held": len(g), "table": TABLES[0],
                 "read": low.get("retrieved_at") or header_retrieved(TABLES[0], in_dir)})
    rows += [{"role": "month_max", "hour_utc": None, "month": m, "mw": float(v), "hours_held": None, "table": TABLES[0], "read": None} for m, v in month.items()]
    # chain 840 (D2): the day only, in local clock time. Around CAISO's 2025 peak EIA-930's hours and CAISO's own load table's
    # (caiso_area_load_hourly) differ by about one hour, not yet reconciled, so the card does not name a local hour
    clock = top["utc"].tz_convert(tz).strftime("%d %B %Y").lstrip("0")
    low_clock = low["utc"].tz_convert(tz).strftime("%d %B %Y").lstrip("0")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "ba": ba, "name": name, "year": year, "kind": kind, "clock": clock,
                  "low_asked": low_asked, "low_clock": low_clock,
                  "hours_in_year": len(need[year]), "lacking": lacking,
                  "asks": f"What was the highest hourly demand on {name} in {year}, and on which day? ({kind})"}


def numbers(rows):
    p = next(r for r in rows if r["role"] == "peak")
    lo = next((r for r in rows if r["role"] == "low"), None)
    months = [r for r in rows if r["role"] == "month_max"]
    return {"low_mw": lo["mw"] if lo else None, "low_hour_utc": lo["hour_utc"] if lo else None, "peak_mw": p["mw"], "peak_hour_utc": p["hour_utc"], "hours_held": p["hours_held"], "months": len(months),
            "second_month_mw": sorted((r["mw"] for r in months), reverse=True)[1] if len(months) > 1 else None}


def card(rows, meta, n):
    whole = n["hours_held"] == meta["hours_in_year"]
    sub = (f"In {meta['year']}, demand on {meta['name']} peaked at {fmt(n['peak_mw'], 0)} MW over an hour, on {meta['clock']} (local time)" if whole else
           f"In {meta['year']}, the highest hourly demand on {meta['name']} among the {fmt(n['hours_held'], 0)} of {fmt(meta['hours_in_year'], 0)} hours "
           f"held was {fmt(n['peak_mw'], 0)} MW, on {meta['clock']} (local time)")
    if meta.get("low_asked"):
        sub = (f"In {meta['year']}, the lowest hourly demand on {meta['name']}" + ("" if whole else f" among the {fmt(n['hours_held'], 0)} of "
               f"{fmt(meta['hours_in_year'], 0)} hours held") + f" was {fmt(n['low_mw'], 0)} MW, on {meta['low_clock']} (local time); "
               f"the highest was {fmt(n['peak_mw'], 0)} MW, on {meta['clock']}")
    gap = "" if whole else (f" The table lacks {meta['hours_in_year'] - n['hours_held']} hours of {meta['year']}, on "
                            f"{', '.join(meta['lacking'][:8])}{' and other days' if len(meta['lacking']) > 8 else ''}; an hour not held is not filled.")
    why = (f"EIA-930's hourly demand for {meta['ba']}, EIA's code for {meta['name']}'s balancing authority (EIA's adjusted value), over the "
           f"{fmt(n['hours_held'], 0)} hours of {meta['year']} held, in local standard time ({meta['kind']}).{gap} EIA-930's hour is the one beginning "
           f"{n['peak_hour_utc'][:13].replace('T', ' ')}:00 UTC. The operator's own figures can differ, by some megawatts and, around a peak, "
           "by an hour" + (" (CAISO's own load table, caiso_area_load_hourly, puts its 2025 peak an hour earlier)" if meta["ba"] == "CISO" else "")
           + "; the ERW has not reconciled the two.")
    ms = [r for r in rows if r["role"] == "month_max"]
    chart = {"kind": "bars_free", "x": [r["month"] for r in ms], "x_label": f"Month of {meta['year']}, {meta['name']}",
             "series": [{"name": "Highest hourly demand in the month, MW", "type": "bar", "unit": "MW", "values": [r["mw"] for r in ms]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['name']}'s peak", meta["year"], f"{fmt(n['peak_mw'], 0)} MW", "day", meta["clock"])]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, peak_demand_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
p = d[d["role"] == "peak"].iloc[0]
m = d[d["role"] == "month_max"]
print("peak_mw=%%.3f" %% p["mw"])
lo = d[d["role"] == "low"]
if len(lo):
    print("low_mw=%%.3f" %% lo.iloc[0]["mw"])
print("hours_held=%%d" %% p["hours_held"])
print("months=%%d" %% len(m))
assert abs(m["mw"].max() - p["mw"]) < 1e-9, "the peak is the highest month's highest hour"
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, peak_demand_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mw hours_held, replace force",
        'summarize mw if role == "peak"',
        'display "peak_mw=" %12.3f r(max)',
        'summarize mw if role == "month_max"',
        'display "highest month=" %12.3f r(max)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW53, p12: the card names the day, not the hour)
AVOID = tuple(globals().get("AVOID", ())) + ("what hour", "which hour", "what time", "hour of the day", "time of day")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'What was the highest hourly demand on ERCOT in 2025, and on which day?'
