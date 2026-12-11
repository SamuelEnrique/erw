"""Research answer: a grid's wind or solar generation in a month: the mean over its hours, the month's total and its
highest hour.

Chain 840 (part D2, the sixty's s14, not asked until now). EIA's Hourly Electric Grid Monitor (Form EIA-930) as the
warehouse holds it (eia930_ba_wind_solar_hourly): each balancing authority's net generation from wind and from solar, MW
over the hour, each hour, July 2018 on. The question names the grid (ERCOT, CAISO or the Southwest Power Pool), the source
(wind or solar) and the month with its year, or no month (the latest whole month held, which the card says). A month's
hours are those of the grid's local standard time (ERCOT and SPP UTC-6, CAISO UTC-8), and a month is answered only when at
least 99 percent of its hours are held (the card then says which days lack hours; an hour not held is not filled). EIA's
hours of CAISO before 3 December 2025 run an hour late against CAISO's own (docs/state/note_2026-12-10_data_c840.md,
finding 28): a month's mean and total do not depend on it, the hour of the highest does, and the card gives the day only.
"""

import os
import re

import pandas as pd

from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, named_month, read_table, table_line

NAME = "wind_solar_month"
TITLE = "A GRID'S WIND OR SOLAR IN A MONTH"
ASKS = "How much electricity did wind or solar generate on ERCOT, CAISO or the Southwest Power Pool in a month: the mean over its hours, the total, the highest hour?"
MATCH = [("wind", "solar"), ("ercot", "caiso", "spp", "southwest power pool"), ("hourly", "average", "mean", "generat", "output", "produc")]
AVOID = ("capacity", "curtail", "forecast", "price", "share", "percent", "carbon", "co2", "emission", "turbine", "installed", "batter", "year") + HOUR_OF_DAY      # chain 840 (BW33): an hour of the day is not the period's figure
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool"}
COVERS = set()
TAKES_QUESTION = True
ANY_MONTH = True
TABLES = ["eia930_ba_wind_solar_hourly"]
GRIDS = {"ERCO": ("ERCOT", -6, ("ercot",)), "CISO": ("CAISO", -8, ("caiso",)), "SWPP": ("the Southwest Power Pool", -6, ("spp", "southwest power pool"))}
CSV_NAME = "erw_2026_research_wind_solar_month.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    named = [ba for ba, (_, _, words) in GRIDS.items() if any(f" {w} " in q for w in words)]
    if len(named) != 1:
        raise NoData("the question names no grid this answer reads (ERCOT, CAISO or the Southwest Power Pool), or more than one")
    src = [s for s in ("wind", "solar") if f" {s} " in q]
    if len(src) != 1:
        raise NoData("the question names neither wind nor solar, or both; this answer reads one")
    if " this month " in q:
        raise NoData("this month is not over; this answer reads a month named, or the latest whole month held")
    return named[0], src[0], named_month(question)


def compute(in_dir=None, question=None):
    ba, src, month = read_question(question)
    name, off, _ = GRIDS[ba]
    var = f"net_generation_{src}_mw"
    d = read_table("eia930_ba_wind_solar_hourly", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == f"eia930:{ba}") & (c["variable"] == var))
    if d.empty:
        raise NoData(f"no {src} generation is held for {name}")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    d = d.assign(local=(t + pd.Timedelta(hours=off)).dt.tz_localize(None)).drop_duplicates("local")
    d["month"] = d["local"].dt.strftime("%Y-%m")
    need = lambda m: pd.date_range(f"{m}-01", pd.Period(m, "M").end_time.normalize() + pd.Timedelta(days=1), freq="h", inclusive="left")   # noqa: E731
    held = d.groupby("month")["local"].nunique().to_dict()
    if month is not None:
        if held.get(month, 0) < 0.99 * len(need(month)):
            raise NoData(f"the table holds {held.get(month, 0):,} of the hours of {pd.Period(month, 'M').strftime('%B %Y')} for {name}, under 99 percent")
        kind = "the month named"
    else:
        now = pd.Timestamp.now(tz="UTC").strftime("%Y-%m")
        whole = [m for m in sorted(held) if m < now and held[m] >= 0.99 * len(need(m))]
        if not whole:
            raise NoData(f"the table holds no whole month for {name}")
        month, kind = whole[-1], "no month was named: the latest whole month held"
    g = d[d["month"] == month].sort_values("ts_utc")
    hours = need(month)
    lacking = sorted({h.strftime("%d %B").lstrip("0") for h in hours.difference(pd.DatetimeIndex(g["local"]))})
    rows = [{"grid": name, "entity": f"eia930:{ba}", "source": src, "hour_utc": r["ts_utc"], "mw": float(r["value"]), "table": TABLES[0],
             "read": r["retrieved_at"]} for _, r in g.iterrows()]
    label = pd.Period(month, "M").strftime("%B %Y")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "ba": ba, "name": name, "src": src, "label": label, "kind": kind,
                  "off": off, "hours_in_month": len(hours), "lacking": lacking,
                  "asks": f"How much electricity did {src} generate on {name} in {label}: the mean over its hours, the total, the highest hour? ({kind})"}


def numbers(rows):
    v = [r["mw"] for r in rows]
    hi = max(rows, key=lambda r: r["mw"])
    return {"hours": len(v), "mean_mw": round(sum(v) / len(v), 6), "total_gwh": round(sum(v) / 1000, 6), "max_mw": hi["mw"], "max_hour_utc": hi["hour_utc"]}


def card(rows, meta, n):
    whole = n["hours"] == meta["hours_in_month"]
    day = (pd.Timestamp(n["max_hour_utc"]) + pd.Timedelta(hours=meta["off"])).strftime("%d %B").lstrip("0")
    span = "its hours" if whole else f"the {fmt(n['hours'], 0)} of its {fmt(meta['hours_in_month'], 0)} hours held"
    sub = (f"In {meta['label']}, {meta['src']} on {meta['name']} generated {fmt(n['mean_mw'], 0)} MW on average over {span}, "
           f"{fmt(n['total_gwh'], 0)} GWh in all; its highest hour was {fmt(n['max_mw'], 0)} MW, on {day}")
    gap = "" if whole else (f" The table lacks {meta['hours_in_month'] - n['hours']} hours of {meta['label']}, on {', '.join(meta['lacking'][:8])}"
                            f"{' and other days' if len(meta['lacking']) > 8 else ''}; an hour not held is not filled, and the total counts the hours held.")
    why = (f"EIA-930's hourly net generation from {meta['src']} for {meta['ba']}, EIA's code for {meta['name']}'s balancing authority, over the "
           f"{fmt(n['hours'], 0)} hours of {meta['label']} held, in local standard time ({meta['kind']}).{gap} The total is the hours' MW summed "
           "(MWh), in GWh. The day of the highest hour is given, not its hour: EIA's hours and the operator's own can differ by one.")
    by = {}
    for r in rows:
        k = (pd.Timestamp(r["hour_utc"]) + pd.Timedelta(hours=meta["off"])).strftime("%Y-%m-%d")
        by.setdefault(k, []).append(r["mw"])
    days = sorted(by)
    chart = {"kind": "bars_free", "x": days, "x_label": f"Day of {meta['label']}, {meta['name']}",
             "series": [{"name": f"Mean {meta['src']} generation over the day's hours, MW", "type": "bar", "unit": "MW",
                         "values": [round(sum(by[k]) / len(by[k]), 1) for k in days]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['name']} {meta['src']}", meta["label"], f"{fmt(n['mean_mw'], 0)} MW on average", "in all", f"{fmt(n['total_gwh'], 0)} GWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, wind_solar_month). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("hours=%%d" %% len(d))
print("mean_mw=%%.3f" %% d["mw"].mean())
print("total_gwh=%%.3f" %% (d["mw"].sum() / 1000))
print("max_mw=%%.3f" %% d["mw"].max())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, wind_solar_month: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mw, replace force",
        'display "hours=" _N',
        "summarize mw",
        'display "mean_mw=" %12.3f r(mean)',
        'display "total_gwh=" %12.3f r(sum) / 1000',
        'display "max_mw=" %12.3f r(max)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW39: the highest hour, not the lowest
AVOID = tuple(globals().get("AVOID", ())) + ("lowest", "least", "minimum", "weakest")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How much electricity did wind generate on ERCOT in March 2026: the mean over its hours, the total and the highest hour?'
