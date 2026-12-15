"""Research answer: CAISO's battery fleet over a year: its highest hour of discharge and of charge, the day of each, and the energy
discharged and charged.

Chain 910 (session 23133, the thirteenth thirty's oc01, a battery operator's "What was the most MW CAISO's batteries discharged at one
time in 2025, and on what day?", given no answer: ERCOT's battery answer reads one ERCOT month, and no answer read CAISO's fleet). CAISO's
Today's Outlook gives the fleet's output by fuel every five minutes; the warehouse holds it as each hour's mean of its twelve 5-minute
values, batteries positive when discharging (caiso_fuel_supply_history to 31 May 2025, caiso_fuel_supply from 1 June 2025; where both
hold an hour the newer table's row is read). "At one time" is read as the highest hour: an hour's mean MW is also its MWh, and a single
5-minute value inside it can be higher (CAISO's 5-minute storage table, caiso_battery_storage, is held only from 24 August 2025, so no
whole year of 5-minute values is held). The year is a calendar year named, or the latest past year held, in Pacific standard time
(UTC-8) all year, as the CAISO price answers read it; in the months of daylight saving time the wall clock reads one hour later. A year
is answered when 99 percent of its hours are held; the days lacking hours are named, and no hour is filled. A tie goes to the earlier
hour. When charging alone is asked, the charge leads; when energy (MWh, a total) is asked, the year's MWh lead.
"""

import calendar
import datetime as dt
import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "caiso_battery_year"
TITLE = "CAISO'S BATTERIES OVER A YEAR"
ASKS = ("What was the highest hour of discharge (and of charge) of CAISO's battery fleet over a calendar year, on what day, and how much "
        "energy did it discharge and charge (CAISO's Today's Outlook, hourly means)?")
EXAMPLE = "What was the most MW CAISO's batteries discharged at one time in 2025, and on what day?"
MATCH = [("batter", "storage"), ("caiso", "california"), ("discharg", "charg", "output", "dispatch", "at one time", "at once", " supplied")]
AVOID = ("earn", "revenue", "price", "premium", "capacity", "installed", "how many batter", "carbon", "co2", "emission", "forecast", "dollar",
         "usd", "spread", "which month", "each month", "by month", "every month", "county", "counties", "state", "queue", "curtail")
PLACES = {"caiso", "california"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["caiso_fuel_supply_history", "caiso_fuel_supply"]
OFFSET = -8
FLOOR = 0.99
CSV_NAME = "erw_2026_research_caiso_battery_year.csv"


def _lead(question):
    q = (question or "").lower()
    if re.search(r"\bmwh\b|\bgwh\b|\btwh\b|\benergy\b|\bin all\b|\bin total\b|\btotal\b", q):
        return "energy"
    if re.search(r"\bcharg", q) and not re.search(r"discharg", q):
        return "charge"
    return "discharge"


def compute(in_dir=None, question=None):
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData(f"the question names {' and '.join(years)}; this answer reads one calendar year, asked one year at a time")
    parts = []
    for t_ in TABLES:      # the newer table last, so its row is kept where both hold an hour
        p = read_table(t_, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                       keep=lambda c: (c["entity"] == "caiso:ISO") & (c["variable"] == "batteries_mw"))
        parts.append(p.assign(table=t_))
    d = pd.concat(parts, ignore_index=True).drop_duplicates("ts_utc", keep="last")
    if d.empty:
        raise NoData("no CAISO battery output rows")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ")
    d = d.assign(local=t + pd.Timedelta(hours=OFFSET))
    d["year"] = d["local"].dt.year.astype(str)
    held = d.groupby("year")["ts_utc"].nunique().to_dict()

    def need(y):
        return (366 if calendar.isleap(int(y)) else 365) * 24
    if years:
        year, kind = years[0], "the year named"
        if held.get(year, 0) < FLOOR * need(year):
            raise NoData(f"the tables hold {held.get(year, 0):,} of the {need(year):,} hours of {year} of CAISO's battery output, under 99 percent")
    else:
        now = dt.datetime.now(dt.timezone.utc).year
        past = sorted(y for y, c in held.items() if int(y) < now and c >= FLOOR * need(y))
        if not past:
            raise NoData("no past year holds 99 percent of its hours of CAISO's battery output")
        year, kind = past[-1], "no year was named: the latest past year held"
    g = d[d["year"] == year].sort_values("ts_utc")
    rows = [{"hour_utc": r["ts_utc"], "hour_pst": r["local"].strftime("%Y-%m-%d %H:00"), "batteries_mw": float(r["value"]),
             "table": r["table"], "read": r["retrieved_at"]} for _, r in g.iterrows()]
    per_day = g["local"].dt.strftime("%Y-%m-%d").value_counts().to_dict()
    days = pd.date_range(f"{year}-01-01", f"{year}-12-31", freq="D").strftime("%Y-%m-%d")
    lacking = [x for x in days if per_day.get(x, 0) < 24]
    lead = _lead(question)
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "year": year, "kind": kind, "hours_in_year": need(year),
                  "lacking": lacking, "lead": lead,
                  "asks": f"What was the highest hour of discharge (and of charge) of CAISO's battery fleet in {year}, on what day, and how much "
                          f"energy did it discharge and charge? ({kind})"}


def numbers(rows):
    hi = min(rows, key=lambda r: (-r["batteries_mw"], r["hour_utc"]))
    lo = min(rows, key=lambda r: (r["batteries_mw"], r["hour_utc"]))
    return {"hours": len(rows), "max_discharge_mw": hi["batteries_mw"], "max_discharge_hour_utc": hi["hour_utc"],
            "max_charge_mw": round(-lo["batteries_mw"], 6), "max_charge_hour_utc": lo["hour_utc"],
            "discharged_mwh": round(sum(r["batteries_mw"] for r in rows if r["batteries_mw"] > 0), 4),
            "charged_mwh": round(sum(-r["batteries_mw"] for r in rows if r["batteries_mw"] < 0), 4)}


def _when(hour_utc):
    t = pd.Timestamp(hour_utc[:19].replace("Z", "")) + pd.Timedelta(hours=OFFSET)
    h = t.hour
    clock = "midnight" if h == 0 else "noon" if h == 12 else f"{h} a.m." if h < 12 else f"{h - 12} p.m."
    return t.strftime("%d %B %Y").lstrip("0"), clock


def card(rows, meta, n):
    year, total = meta["year"], meta["hours_in_year"]
    dd, dc = _when(n["max_discharge_hour_utc"])
    cd, cc_ = _when(n["max_charge_hour_utc"])
    dis = (f"CAISO's batteries discharged most in the hour beginning {dc} on {dd}, {fmt(n['max_discharge_mw'], 0)} MW on average over the hour")
    chg = f"they charged most in the hour beginning {cc_} on {cd}, {fmt(n['max_charge_mw'], 0)} MW"
    energy = (f"over the year they discharged {fmt(n['discharged_mwh'] / 1e6, 2)} million MWh and charged {fmt(n['charged_mwh'] / 1e6, 2)} "
              "million MWh")
    span = f"all {fmt(total, 0)} hours" if n["hours"] == total else f"the {fmt(n['hours'], 0)} of {fmt(total, 0)} hours held"
    dis_they = dis.replace("CAISO's batteries", "they")
    if meta["lead"] == "energy":
        sub =f"In {year}, CAISO's batteries discharged {fmt(n['discharged_mwh'] / 1e6, 2)} million MWh and charged {fmt(n['charged_mwh'] / 1e6, 2)} million MWh over {span}; {dis_they}; {chg}"
    elif meta["lead"] == "charge":
        sub = (f"In {year}, CAISO's batteries charged most in the hour beginning {cc_} on {cd}, {fmt(n['max_charge_mw'], 0)} MW on average over "
               f"the hour; they discharged most in the hour beginning {dc} on {dd}, {fmt(n['max_discharge_mw'], 0)} MW; {energy}")
    else:
        sub = f"In {year}, {dis}; {chg}; {energy}"
    gap = "" if n["hours"] == total else (f" The tables lack {fmt(total - n['hours'], 0)} hours of {year}, on "
                                         f"{', '.join(pd.Timestamp(x).strftime('%d %B').lstrip('0') for x in meta['lacking'][:8])}"
                                         f"{' and other days' if len(meta['lacking']) > 8 else ''}; an hour not held is not filled.")
    why = ("CAISO's Today's Outlook, supply by fuel source: the battery fleet's output, each hour the mean of its twelve 5-minute values "
           "(caiso_fuel_supply_history to 31 May 2025, caiso_fuel_supply from 1 June 2025), positive when discharging. An hour's mean MW is also "
           "its MWh; a single 5-minute value inside the hour can be higher, and CAISO's 5-minute storage table is held only from 24 August 2025. "
           f"Hours of {year} ({meta['kind']}) in Pacific standard time (UTC-8) all year; in the months of daylight saving time the wall clock "
           f"reads one hour later. Over {span}; a tie goes to the earlier hour." + gap)
    months = sorted({r["hour_pst"][:7] for r in rows})
    chart = {"kind": "bars_free", "x": months, "x_label": f"Month of {year} (Pacific standard time)",
             "series": [{"name": "Highest hour of discharge in the month, MW", "type": "bar", "unit": "MW",
                         "values": [round(max(r["batteries_mw"] for r in rows if r["hour_pst"][:7] == m), 1) for m in months]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("CAISO batteries, highest hour", f"discharge, {dd}", f"{fmt(n['max_discharge_mw'], 0)} MW",
                                 f"charge, {cd}", f"{fmt(n['max_charge_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, caiso_battery_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
v = d["batteries_mw"]
print("hours=%%d" %% len(v))
print("max_discharge_mw=%%.4f" %% v.max())
print("max_charge_mw=%%.4f" %% -v.min())
print("discharged_mwh=%%.4f" %% v[v > 0].sum())
print("charged_mwh=%%.4f" %% -v[v < 0].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, caiso_battery_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring batteries_mw, replace force",
        "gen double dis = cond(batteries_mw > 0, batteries_mw, 0)",
        "gen double chg = cond(batteries_mw < 0, -batteries_mw, 0)",
        "collapse (count) hours=batteries_mw (max) max_discharge_mw=batteries_mw (min) min_mw=batteries_mw (sum) discharged_mwh=dis charged_mwh=chg",
        "gen double max_charge_mw = -min_mw",
        "format *_mw *_mwh %20.4f",
        "list hours max_discharge_mw max_charge_mw discharged_mwh charged_mwh, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
