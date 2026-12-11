"""Research answer: how much electricity a grid sent to and received from each neighbouring grid over a year.

Chain 840 (part D2, the sixty's s07, refused until now). EIA's Hourly Electric Grid Monitor (Form EIA-930) as the
warehouse holds it (eia930_ba_interchange_hourly_<year>, one table a year): the interchange between each pair of directly
connected balancing authorities, MW over the hour, as the reporting authority filed it (positive: it sends power to the
neighbour). The question names the grid (ERCOT, CAISO or the Southwest Power Pool); only that grid's own reports are read
(the neighbour's report of the same tie is its own row, and can differ). The year is the one named, or the latest past year
held; a year's hours are those of the grid's local standard time (ERCOT and SPP UTC-6, CAISO UTC-8), so the next year's
table is read for its first hours; a year is answered only when at least 99 percent of its hours are held for every
neighbour (the card says which days lack hours; an hour not held is not filled). Each hour's MW is its MWh.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, in_dir_of, may_read, read_table, table_line

NAME = "interchange_year"
TITLE = "WHAT A GRID SENT TO AND TOOK FROM ITS NEIGHBOURS"
ASKS = "How much electricity did ERCOT, CAISO or the Southwest Power Pool send to and receive from each neighbouring grid over a year?"
MATCH = [("exchange", "interchange", "import", "export", "sent", " send", "receiv", "flow"), ("ercot", "caiso", "spp", "southwest power pool"),
         ("neighbo", "grids", "other grid", "mexico", "tie", "between")]
AVOID = ("crude", "oil", "lng", "liquefied", "natural gas", "price", "forecast", "capacity", "carbon", "co2", "emission", "queue")
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool", "mexico"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
GRIDS = {"ERCO": ("ERCOT", -6, ("ercot",)), "CISO": ("CAISO", -8, ("caiso",)), "SWPP": ("the Southwest Power Pool", -6, ("spp", "southwest power pool"))}
CSV_NAME = "erw_2026_research_interchange_year.csv"
TABLES = [f"eia930_ba_interchange_hourly_{y}" for y in range(2018, 2027)]      # one a year; the engine checks each one's license


def table_of(year):
    return f"eia930_ba_interchange_hourly_{year}"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    named = [ba for ba, (_, _, words) in GRIDS.items() if any(f" {w} " in q for w in words)]
    if len(named) != 1:
        raise NoData("the question names no grid this answer reads (ERCOT, CAISO or the Southwest Power Pool), or more than one")
    if " this year " in q:
        raise NoData("this year is not over; this answer reads a year named, or the latest past year")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one")
    return named[0], (years[0] if years else None)


def compute(in_dir=None, question=None):
    ba, year = read_question(question)
    name, off, _ = GRIDS[ba]
    here = in_dir_of(in_dir)
    if year is None:
        now = pd.Timestamp.now(tz="UTC").year
        past = [y for y in range(now - 1, 2017, -1) if os.path.exists(os.path.join(here, table_of(y) + ".csv"))]
        if not past:
            raise NoData("no past year's interchange table is on this machine")
        year, kind = str(past[0]), "no year was named: the latest past year held"
    else:
        kind = "the year named"
    tables = [table_of(year)] + ([table_of(int(year) + 1)] if os.path.exists(os.path.join(here, table_of(int(year) + 1) + ".csv")) else [])
    if not os.path.exists(os.path.join(here, tables[0] + ".csv")):
        raise NoData(f"the interchange table for {year} is not on this machine")
    for t_ in tables:      # a year past TABLES' list is checked here
        ok, why_ = may_read(t_, [])
        if not ok:
            raise NoData(why_)
    parts = [read_table(t, in_dir, usecols=["entity", "variable", "ts_utc", "value"],
                        keep=lambda c: c["entity"].str.startswith(f"eia930:{ba}-") & (c["variable"] == "interchange_mw")) for t in tables]
    d = pd.concat(parts, ignore_index=True)
    if d.empty:
        raise NoData(f"no interchange rows of {name} for {year}")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    d = d.assign(local=(t + pd.Timedelta(hours=off)).dt.tz_localize(None))
    d = d[d["local"].dt.year == int(year)].drop_duplicates(["entity", "local"])
    need = pd.date_range(f"{year}-01-01", f"{int(year) + 1}-01-01", freq="h", inclusive="left")
    lacking = set()
    for ent, g in d.groupby("entity"):
        if g["local"].nunique() < 0.99 * len(need):
            raise NoData(f"the table holds {g['local'].nunique():,} of the hours of {year} for {ent.split(':', 1)[1]}, under 99 percent")
        lacking |= {h.strftime("%d %B").lstrip("0") for h in need.difference(pd.DatetimeIndex(g["local"]))}
    rows = [{"grid": name, "entity": r["entity"], "neighbour": r["entity"].split("-", 1)[1], "hour_utc": r["ts_utc"], "mw": float(r["value"]),
             "table": table_of(year) if r["ts_utc"][:4] == year else table_of(int(year) + 1)} for _, r in d.sort_values(["entity", "ts_utc"]).iterrows()]
    return rows, {"tables": [table_line(t_, in_dir) for t_ in tables], "ba": ba, "name": name, "year": year, "kind": kind,
                  "hours_in_year": len(need), "lacking": sorted(lacking, key=lambda s: pd.Timestamp(f"{s} {year}")),
                  "asks": f"How much electricity did {name} send to and receive from each neighbouring grid in {year}? ({kind})"}


def numbers(rows):
    out, nb = {}, sorted({r["neighbour"] for r in rows})
    sent = sum(r["mw"] for r in rows if r["mw"] > 0) / 1000
    took = -sum(r["mw"] for r in rows if r["mw"] < 0) / 1000
    out.update({"neighbours": len(nb), "sent_gwh": round(sent, 6), "received_gwh": round(took, 6), "net_gwh": round(sent - took, 6),
                "hours_min": min(sum(1 for r in rows if r["neighbour"] == x) for x in nb)})
    for x in nb:
        out[f"{x}_sent_gwh"] = round(sum(r["mw"] for r in rows if r["neighbour"] == x and r["mw"] > 0) / 1000, 6)
        out[f"{x}_received_gwh"] = round(-sum(r["mw"] for r in rows if r["neighbour"] == x and r["mw"] < 0) / 1000, 6)
    return out


def card(rows, meta, n):
    nb = sorted({r["neighbour"] for r in rows}, key=lambda x: -(n[f"{x}_sent_gwh"] + n[f"{x}_received_gwh"]))
    way = (f"a net {fmt(abs(n['net_gwh']), 0)} GWh " + ("sent out" if n["net_gwh"] > 0 else "taken in")) if n["net_gwh"] else "no net exchange"
    each = "; ".join(f"{x}: {fmt(n[f'{x}_sent_gwh'], 0)} sent, {fmt(n[f'{x}_received_gwh'], 0)} received" for x in nb[:6])
    sub = (f"In {meta['year']}, {meta['name']} sent {fmt(n['sent_gwh'], 0)} GWh to its {n['neighbours']} neighbouring grids and received "
           f"{fmt(n['received_gwh'], 0)} GWh from them, {way} (GWh: {each})")
    gap = (f" Hours not held, on {', '.join(meta['lacking'][:8])}{' and other days' if len(meta['lacking']) > 8 else ''}, are not filled; "
           "the totals count the hours held.") if meta["lacking"] else ""
    why = (f"EIA-930's hourly interchange as {meta['name']} ({meta['ba']}) reported it, each tie to a directly connected balancing authority (EIA's codes), "
           f"over {meta['year']} in local standard time ({meta['kind']}): an hour's positive MW is power sent, a negative one power received, and each "
           f"hour's MW is its MWh.{gap} The neighbour's own report of the same tie is a separate row and is not read; the two can differ.")
    chart = {"kind": "bars_free", "x": nb, "x_label": f"Neighbouring grid (EIA's code), {meta['year']}",
             "series": [{"name": "Sent, GWh", "type": "bar", "unit": "GWh", "values": [n[f"{x}_sent_gwh"] for x in nb]},
                        {"name": "Received, GWh", "type": "bar", "unit": "GWh", "values": [n[f"{x}_received_gwh"] for x in nb]}],
             "y_left_label": "GWh", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['name']} in {meta['year']}", "sent", f"{fmt(n['sent_gwh'], 0)} GWh", "received", f"{fmt(n['received_gwh'], 0)} GWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, interchange_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("sent_gwh=%%.3f" %% (d.loc[d["mw"] > 0, "mw"].sum() / 1000))
print("received_gwh=%%.3f" %% (-d.loc[d["mw"] < 0, "mw"].sum() / 1000))
print("net_gwh=%%.3f" %% (d["mw"].sum() / 1000))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, interchange_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mw, replace force",
        "summarize mw if mw > 0",
        'display "sent_gwh=" %14.3f r(sum) / 1000',
        "summarize mw if mw < 0",
        'display "received_gwh=" %14.3f -r(sum) / 1000',
        "summarize mw",
        'display "net_gwh=" %14.3f r(sum) / 1000',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How much electricity did CAISO send to and receive from each neighbouring grid in 2025?'
