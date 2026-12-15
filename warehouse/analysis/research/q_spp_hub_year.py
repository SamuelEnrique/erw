"""Research answer: the Southwest Power Pool's day-ahead price at its North or South hub over a year: the mean, the highest
and lowest hour, and the hours below zero.

Chain 840 (part D2, the sixty's i09, refused until now). SPP's day-ahead locational marginal prices at its two trading hubs,
as the warehouse holds them (iso_hub_prices_history, variable lmp_dam, USD per MWh, each hour): SPPNORTH_HUB (from
September 2024) and SPPSOUTH_HUB (from July 2023). Only SPP's rows of the table are read (READS): its ISO-NE, MISO and NYISO
rows are held under a license the ERW does not have. The question names the hub (with none, the South hub, which the card
says) and a year (with none, the latest past year held). A year's hours are those of SPP's local standard time (UTC-6), and
a year is answered only when at least 99 percent of its hours are held (the card says which days lack hours; an hour not
held is not filled). The mean is of the hours, not weighted by load. Real-time prices are not read here.
"""

import os
import re

import pandas as pd

from q_hub_price_year import numbers  # noqa: F401  the same figures as CAISO's hubs: mean, highest, lowest, hours below zero
from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, read_table, table_line

NAME = "spp_hub_year"
TITLE = "AN SPP HUB'S DAY-AHEAD PRICE OVER A YEAR"
ASKS = "What was the day-ahead price at the Southwest Power Pool's North or South hub over a year: its mean, its highest and lowest hour, its hours below zero?"
MATCH = [("spp", "southwest power pool"), ("price", "lmp"), ("day ahead", "hub", "hour", "negative", "below zero", "highest", "lowest", "average", "mean")]
AVOID = ("real time", "realtime", "premium", "spread", "batter", "earn", "revenue", "forecast", "carbon", "co2", "emission", "gas price", "retail",
         "bill", "residential", "commercial", "industrial", "peak demand", "load", "wind", "solar") + HOUR_OF_DAY + ("real-time",)      # chain 840 (BW31, BW33): real-time with its hyphen, and an hour of the day, are not its day-ahead year
PLACES = {"spp", "southwest power pool", "north", "south"}
COVERS = {"price"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["iso_hub_prices_history"]
READS = {"iso_hub_prices_history": ["SPP"]}      # only SPP's rows; ISO-NE, MISO and NYISO are held under a license the ERW does not have and are not read
HUBS = {"north": "spp:SPPNORTH_HUB", "south": "spp:SPPSOUTH_HUB"}
OFFSET = -6
CSV_NAME = "erw_2026_research_spp_hub_year.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    hubs = [h for h in HUBS if f" {h} " in q]
    if len(hubs) > 1:
        raise NoData("the question names more than one hub; this answer reads one")
    if " this year " in q:
        raise NoData("this year is not over; this answer reads a year named, or the latest past year")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one")
    return (hubs[0] if hubs else "south"), bool(hubs), (years[0] if years else None)


def compute(in_dir=None, question=None):
    hub, named, year = read_question(question)
    ent = HUBS[hub]
    d = read_table("iso_hub_prices_history", in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "lmp_dam"))
    if d.empty:
        raise NoData(f"no day-ahead prices are held for SPP's {hub.title()} hub")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    d = d.assign(local=(t + pd.Timedelta(hours=OFFSET)).dt.tz_localize(None)).drop_duplicates("local")
    d["year"] = d["local"].dt.year.astype(str)
    need = {y: pd.date_range(f"{y}-01-01", f"{int(y) + 1}-01-01", freq="h", inclusive="left") for y in d["year"].unique()}
    held = d.groupby("year")["local"].nunique().to_dict()
    near = sorted(y for y in held if held[y] >= 0.99 * len(need[y]))
    if year is not None:
        if year not in near:
            raise NoData(f"the table holds {held.get(year, 0):,} of the hours of {year} at SPP's {hub.title()} hub, under 99 percent")
        kind = "the year named"
    else:
        past = [y for y in near if int(y) < pd.Timestamp.now(tz="UTC").year]
        if not past:
            raise NoData(f"the table holds no past year at SPP's {hub.title()} hub with 99 percent of its hours")
        year, kind = past[-1], "no year was named: the latest past year held"
    g = d[d["year"] == year]
    lacking = sorted({h.strftime("%d %B").lstrip("0") for h in need[year].difference(pd.DatetimeIndex(g["local"]))})
    rows = [{"hub": hub.title(), "entity": ent, "hour_utc": r["ts_utc"], "usd_per_mwh": float(r["value"]), "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in g.sort_values("ts_utc").iterrows()]
    words = f"SPP's {hub.title()} hub" + ("" if named else " (the question names no hub: the South hub is read)")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "hub": hub.title(), "words": words, "year": year, "kind": kind,
                  "hours_in_year": len(need[year]), "lacking": lacking,
                  "asks": f"What was the day-ahead price at SPP's {hub.title()} hub in {year}: its mean, its highest and lowest hour, its hours below zero? ({kind})"}


def local_day(hour_utc):
    return (pd.Timestamp(hour_utc) + pd.Timedelta(hours=OFFSET)).strftime("%d %B %Y").lstrip("0")


def card(rows, meta, n):
    whole = n["hours"] == meta["hours_in_year"]
    span = f"all {fmt(n['hours'], 0)} hours" if whole else f"the {fmt(n['hours'], 0)} of {fmt(meta['hours_in_year'], 0)} hours held"
    sub = (f"In {meta['year']}, the day-ahead price at SPP's {meta['hub']} hub averaged USD {fmt(n['mean_usd'], 2)} per MWh over {span}; its highest hour "
           f"was USD {fmt(n['max_usd'], 2)}, on {local_day(n['max_hour_utc'])}, its lowest USD {fmt(n['min_usd'], 2)}, and it was below zero in "
           f"{fmt(n['negative_hours'], 0)} hours")
    gap = "" if whole else (f" The table lacks {meta['hours_in_year'] - n['hours']} hours of {meta['year']}, on {', '.join(meta['lacking'][:8])}"
                            f"{' and other days' if len(meta['lacking']) > 8 else ''}; an hour not held is not filled.")
    why = (f"SPP's day-ahead locational marginal price at {meta['words']}, each hour of {meta['year']} in SPP's local standard time, UTC-6 "
           f"({meta['kind']}).{gap} The highest hour is the one beginning {n['max_hour_utc'][:13].replace('T', ' ')}:00 UTC. The mean is of the hours, not "
           "weighted by load. Only SPP's rows of the table are read.")
    month = {}
    for r in rows:
        m = (pd.Timestamp(r["hour_utc"]) + pd.Timedelta(hours=OFFSET)).strftime("%Y-%m")
        s, c = month.get(m, (0.0, 0))
        month[m] = (s + r["usd_per_mwh"], c + 1)
    ms = sorted(month)
    chart = {"kind": "bars_free", "x": ms, "x_label": f"Month of {meta['year']}, SPP {meta['hub']} hub",
             "series": [{"name": "Mean day-ahead price, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [round(month[m][0] / month[m][1], 2) for m in ms]}],
             "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"SPP {meta['hub']} hub, day-ahead", meta["year"], f"USD {fmt(n['mean_usd'], 2)} the mean", "below zero", f"{fmt(n['negative_hours'], 0)} hours")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, spp_hub_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
v = d["usd_per_mwh"]
print("hours=%%d" %% len(v))
print("mean_usd=%%.4f" %% v.mean())
print("max_usd=%%.4f" %% v.max())
print("min_usd=%%.4f" %% v.min())
print("negative_hours=%%d" %% (v < 0).sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, spp_hub_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring usd_per_mwh, replace force",
        "summarize usd_per_mwh",
        'display "hours=" r(N)',
        'display "mean_usd=" %12.4f r(mean)',
        'display "max_usd=" %12.4f r(max)',
        'display "min_usd=" %12.4f r(min)',
        "count if usd_per_mwh < 0",
        'display "negative_hours=" r(N)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (the sixth twenty): a median, or a size threshold, is not the card's figure
AVOID = tuple(globals().get("AVOID", ())) + ("median", "percentile", "quartile")
# chain 910 (session 23061, the seventh thirty's id06): "which grid" sets grids against each other; this answer reads SPP's hubs alone
AVOID = AVOID + ("which grid", "what grid", "which market", "what market")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = "What was the day-ahead price at the Southwest Power Pool's North hub over 2025: its mean, its highest and lowest hour?"


# chain 910 (session 23014): side by side (engine.side_by_side). The two hubs are this answer's interchangeable entities;
# the one number the hubs are compared on is the figure the question asks for: the mean unless it asks for the hours below
# zero, the highest hour or the lowest hour, and no card when it asks for more than one of them
SIDES = ("north", "south")


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    y = meta["year"]
    asked = [k for k, rx in (("negative_hours", r" below zero | negative | under zero | less than zero "), ("max_usd", r" (highest|maximum|max|dearest) "),
                             ("min_usd", r" (lowest|minimum|min|cheapest) "), ("mean_usd", r" (average|mean|averaged) ")) if re.search(rx, q)]
    if len(asked) > 1:
        raise NoData("the question asks for more than one figure of the hub's year (its mean, its highest hour, its lowest hour, its hours below zero); "
                     "side by side sets one figure against the other")
    key = asked[0] if asked else "mean_usd"
    return {"negative_hours": (key, f"Hours of {y} with a day-ahead price below zero", "hours", 0),
            "max_usd": (key, f"Highest hourly day-ahead price of {y}", "USD {} per MWh", 2),
            "min_usd": (key, f"Lowest hourly day-ahead price of {y}", "USD {} per MWh", 2),
            "mean_usd": (key, f"Mean day-ahead price over {y}", "USD {} per MWh", 2)}[key]


# chain 910 (session 23024): this answer reads one year at a time, so a question that sets one year against another ("in 2025, against
# 2024") is asked once a year and given one card (engine.sides_named, after the entity sides)
YEAR_SIDES = True
