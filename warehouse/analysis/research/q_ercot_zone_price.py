"""Research answer: ERCOT's load zones ranked by their mean price over a year.

Chain 910 (session 23110, the twelfth thirty's nf05, a data center developer's "Which ERCOT load zone had the highest average day-ahead price
in 2025?", taken by the hub price answer and refused for the word "load"). ERCOT's load zone settlement point prices as the warehouse holds
them (ercot_zone_prices_history, ERCOT NP4-180-ER and the real-time workbooks: day-ahead each hour for the eight load zones, real-time each
15 minutes for the four competitive zones, Houston, North, South and West). The year is ERCOT's operating year on Central prevailing time
(America/Chicago), named once, or the latest whole year held; a zone is ranked only when the table holds 99 percent of the year's hours
(day-ahead) or intervals (real-time). Each zone's figure is the plain mean of its prices over the year. The market is day-ahead unless the
question says real-time. The first sentence names the zone asked (the highest unless the lowest or cheapest is asked) and the other end;
every zone's mean is in the reasoning and the file.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "ercot_zone_price"
TITLE = "ERCOT'S LOAD ZONES, RANKED BY THEIR MEAN PRICE"
ASKS = "Which ERCOT load zone had the highest (or lowest) mean day-ahead or real-time price over a year?"
EXAMPLE = "Which ERCOT load zone had the highest average day-ahead price in 2025?"
MATCH = [("ercot", "texas"), ("load zone", "load-zone", " zones "), ("price", "usd", "$", "mwh", "day-ahead", "day ahead", "real-time", "real time",
                                                                      "cheap", "dear", "expensive", "costl")]
AVOID = ("forecast", "batter", "carbon", "co2", "emission", "demand", "basis", "spread", "gap", "hour of", "by month", "each month", "monthly")
PLACES = {"ercot", "texas", "houston", "north", "south", "west", "austin", "san antonio"}
COVERS = {"price", "cost", "load"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_zone_prices_history"]
TZ = "America/Chicago"
ZONES = {"LZ_AEN": "Austin Energy (LZ_AEN)", "LZ_CPS": "CPS Energy, San Antonio (LZ_CPS)", "LZ_HOUSTON": "Houston (LZ_HOUSTON)",
         "LZ_LCRA": "LCRA (LZ_LCRA)", "LZ_NORTH": "North (LZ_NORTH)", "LZ_RAYBN": "Rayburn (LZ_RAYBN)", "LZ_SOUTH": "South (LZ_SOUTH)",
         "LZ_WEST": "West (LZ_WEST)"}
FLOOR = 0.99
CSV_NAME = "erw_2026_research_ercot_zone_price.csv"


def compute(in_dir=None, question=None):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", (question or "").lower())) + " "
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer ranks the zones over one year")
    if re.search(r" (?:january|february|march|april|june|july|august|september|october|november|december|summer|winter|spring|autumn) ", q):
        raise NoData("the question names a part of a year; this answer ranks the zones over a whole operating year")
    rt = bool(re.search(r" real ?time | rtm ", q))
    var = "spp_rtm" if rt else "spp_dam"
    d = read_table("ercot_zone_prices_history", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: c["variable"] == var)
    if d.empty:
        raise NoData("no zone prices are held")
    d = d.drop_duplicates(["entity", "ts_utc"])
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True).dt.tz_convert(TZ)
    d = d.assign(local_year=t.dt.year.astype(str))
    newest = t.max()
    if years:
        year = years[0]
    else:
        year = str(newest.year - 1 if newest < pd.Timestamp(f"{newest.year}-12-31 23:00", tz=TZ) else newest.year)
    if pd.Timestamp(f"{int(year) + 1}-01-01", tz=TZ) > newest + pd.Timedelta(hours=1):
        raise NoData(f"{year} is not over in the table (its newest interval held is {newest.strftime('%Y-%m-%d %H:%M')} Central)")
    g = d[d["local_year"] == year]
    hours = (pd.Timestamp(f"{int(year) + 1}-01-01", tz=TZ) - pd.Timestamp(f"{year}-01-01", tz=TZ)) / pd.Timedelta(hours=1)
    need = hours * (4 if rt else 1)
    rows, short = [], []
    for ent, z in g.groupby("entity"):
        node = ent.split(":", 1)[1]
        if node not in ZONES:
            continue
        if len(z) < FLOOR * need:
            short.append(f"{ZONES[node]} ({len(z):,} of {int(need):,})")
            continue
        rows.append({"zone": node, "zone_name": ZONES[node], "year": int(year), "market": "real-time" if rt else "day-ahead",
                     "mean_usd_mwh": float(z["value"].astype(float).mean()), "intervals": len(z), "intervals_in_year": int(need),
                     "table": TABLES[0], "read": z["retrieved_at"].max()})
    if len(rows) < 2:
        raise NoData(f"fewer than two load zones hold 99 percent of {year}'s {'intervals' if rt else 'hours'}")
    rows.sort(key=lambda r: -r["mean_usd_mwh"])
    low = bool(re.search(r" (lowest|cheapest|least expensive|least costly|minimum|smallest) ", q))
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "year": year, "rt": rt, "low": low, "short": short,
                  "asks": f"Which ERCOT load zone had the {'lowest' if low else 'highest'} mean {'real-time' if rt else 'day-ahead'} price in {year}?"}


def numbers(rows):
    hi, lo = rows[0], rows[-1]
    return {"zones": len(rows), "high_zone": hi["zone"], "high_usd": round(hi["mean_usd_mwh"], 6), "low_zone": lo["zone"],
            "low_usd": round(lo["mean_usd_mwh"], 6), "apart_usd": round(hi["mean_usd_mwh"] - lo["mean_usd_mwh"], 6)}


def card(rows, meta, n):
    mk = "real-time" if meta["rt"] else "day-ahead"
    hi, lo = rows[0], rows[-1]
    a = f"highest in {hi['zone_name']}, USD {fmt(n['high_usd'], 2)} per MWh"
    b = f"lowest in {lo['zone_name']}, USD {fmt(n['low_usd'], 2)}"
    if meta["low"]:
        a, b = f"lowest in {lo['zone_name']}, USD {fmt(n['low_usd'], 2)} per MWh", f"highest in {hi['zone_name']}, USD {fmt(n['high_usd'], 2)}"
    sub = (f"Of ERCOT's {n['zones']} load zones held for {meta['year']}, the mean {mk} price was {a}, and {b}, USD {fmt(n['apart_usd'], 2)} apart"
           + (f"; not ranked, short of 99 percent of the year: {', '.join(meta['short'])}" if meta["short"] else ""))
    why = (f"ERCOT's load zone settlement point prices (ercot_zone_prices_history), {mk}, over ERCOT's operating year {meta['year']} on Central "
           "prevailing time: the plain mean of each zone's " + ("15-minute prices" if meta["rt"] else "hourly prices")
           + ". Each zone: " + "; ".join(f"{r['zone_name']} USD {fmt(r['mean_usd_mwh'], 2)}" for r in rows) + "."
           + ("" if meta["rt"] else " The real-time price is held for the four competitive zones (Houston, North, South, West) and is read when asked."))
    chart = {"kind": "bars_free", "x": [r["zone"] for r in rows], "x_label": f"ERCOT load zone, {meta['year']}",
             "series": [{"name": f"Mean {mk} price, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [round(r["mean_usd_mwh"], 2) for r in rows]}],
             "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"Mean {mk} price, {meta['year']}", lo["zone"], f"USD {fmt(n['low_usd'], 2)}", hi["zone"], f"USD {fmt(n['high_usd'], 2)}", "per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, ercot_zone_price). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("zones=%%d" %% len(d))
print("high_usd=%%.6f" %% d["mean_usd_mwh"].max())
print("low_usd=%%.6f" %% d["mean_usd_mwh"].min())
print("apart_usd=%%.6f" %% (d["mean_usd_mwh"].max() - d["mean_usd_mwh"].min()))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, ercot_zone_price: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mean_usd_mwh, replace force",
        'display "zones=" _N',
        "summarize mean_usd_mwh",
        'display "high_usd=" %12.6f r(max)',
        'display "low_usd=" %12.6f r(min)',
        'display "apart_usd=" %12.6f r(max) - r(min)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23178, the sixteenth thirty's rd04, an early-stage venture investor's "How far apart were ERCOT's Houston and West load
# zones in average real-time price over 2025?", given the highest and lowest of the four zones, West and North). Two or more zones named are
# set against each other alone: the file holds those zones only, so its highest and lowest are theirs, and the card names them as asked. A
# zone named that is not ranked (the real-time price is held for the four competitive zones only, or one short of 99 percent) is refused by name
ZONE_WORDS_178 = {"LZ_HOUSTON": r"\bhouston\b", "LZ_NORTH": r"\bnorth\b", "LZ_SOUTH": r"\bsouth\b", "LZ_WEST": r"\bwest\b",
                  "LZ_AEN": r"\baustin\b|\baen\b", "LZ_CPS": r"\bsan antonio\b|\bcps\b", "LZ_LCRA": r"\blcra\b", "LZ_RAYBN": r"\brayburn\b|\braybn\b"}
_compute_178 = compute
_card_178 = card


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_178(in_dir, question)
    q = re.sub(r"[^a-z0-9]+", " ", (question or "").lower())
    asked = [z for z, w in ZONE_WORDS_178.items() if re.search(w, q)]
    if len(asked) < 2:
        return rows, meta
    held = {r["zone"] for r in rows}
    missing = [z for z in asked if z not in held]
    if missing:
        why = ("the real-time price is held for the four competitive zones (Houston, North, South, West) only" if meta["rt"] else
               "a zone is ranked only when the table holds 99 percent of the year's hours")
        raise NoData(f"the question names {', '.join(ZONES[z] for z in missing)}, not ranked for {meta['year']}: {why}")
    others = [r for r in rows if r["zone"] not in asked]
    rows = [r for r in rows if r["zone"] in asked]
    mk = "real-time" if meta["rt"] else "day-ahead"
    meta.update({"pair": asked, "others": others,
                 "asks": f"How far apart were the mean {mk} prices of ERCOT's load zones {' and '.join(ZONES[z] for z in asked)} in {meta['year']}?"})
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_178(rows, meta, n)
    if not meta.get("pair"):
        return out
    mk = "real-time" if meta["rt"] else "day-ahead"
    hi, lo = rows[0], rows[-1]
    each = ", ".join(f"{r['zone_name']} USD {fmt(r['mean_usd_mwh'], 2)}" for r in rows)
    if len(rows) == 2:
        out["subtitle"] = (f"Over ERCOT's operating year {meta['year']}, the mean {mk} price was USD {fmt(hi['mean_usd_mwh'], 2)} per MWh in "
                           f"{hi['zone_name']} and USD {fmt(lo['mean_usd_mwh'], 2)} in {lo['zone_name']}, USD {fmt(n['apart_usd'], 2)} apart, "
                           f"{hi['zone_name'].split(' (')[0]} the higher")
    else:
        out["subtitle"] = (f"Over ERCOT's operating year {meta['year']}, of the {len(rows)} load zones asked the mean {mk} price was highest in "
                           f"{hi['zone_name']}, USD {fmt(hi['mean_usd_mwh'], 2)} per MWh, and lowest in {lo['zone_name']}, USD "
                           f"{fmt(lo['mean_usd_mwh'], 2)}, USD {fmt(n['apart_usd'], 2)} apart ({each})")
    if meta["others"]:
        out["why"] += (" The zones not asked, for comparison: " + "; ".join(f"{r['zone_name']} USD {fmt(r['mean_usd_mwh'], 2)}" for r in meta["others"])
                       + " (not in the file).")
    return out
