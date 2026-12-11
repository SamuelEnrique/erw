"""Research answer: ERCOT's battery fleet in a month: its highest hour of net discharge, its highest hour of net charge,
and the month's energy discharged and charged.

Chain 840 (part D2, the sixty's d03, refused until now). ERCOT's 60-Day SCED Disclosure Reports, the file
60d_ESR_Data_in_SCED, as the warehouse holds it (ercot_sced_esr_hourly): each Energy Storage Resource's telemetered net
output integrated over each hour (MWh; positive is discharge). The fleet's hour is the sum over the resources reported in
that hour. The month is the one named with its year, or the latest whole month held (ERCOT publishes these reports about 60
days late); its hours are those of Central standard time (UTC-6), and a month is answered only when at least 99 percent of
its hours are held (the card then says which days lack hours). An hour's MWh is its average MW.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, named_month, read_table, table_line

NAME = "ercot_battery_month"
TITLE = "ERCOT'S BATTERIES IN A MONTH"
ASKS = "What was the highest hourly discharge (and charge) of ERCOT's battery fleet in a month, and how much energy did it discharge and charge?"
MATCH = [("batter", "storage"), ("ercot", "texas"), ("discharg", "charg", "output", "dispatch")]
AVOID = ("earn", "revenue", "price", "premium", "capacity", "installed", "operating", "mw of", "how many", "carbon", "co2", "forecast", "year")
PLACES = {"ercot", "texas"}
COVERS = set()
TAKES_QUESTION = True
ANY_MONTH = True
TABLES = ["ercot_sced_esr_hourly"]
OFFSET = -6
CSV_NAME = "erw_2026_research_ercot_battery_month.csv"


def compute(in_dir=None, question=None):
    if " this month " in " " + re.sub(r"[^a-z ]+", " ", (question or "").lower()) + " ":
        raise NoData("this month is not over, and ERCOT publishes these reports about 60 days late")
    month = named_month(question)
    d = read_table("ercot_sced_esr_hourly", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: c["variable"] == "net_output_mwh")
    if d.empty:
        raise NoData("no battery output rows")
    d["v"] = d["value"].astype(float)
    h = d.groupby("ts_utc").agg(net_mwh=("v", "sum"), resources=("entity", "nunique"), read=("retrieved_at", "max")).reset_index()
    t = pd.to_datetime(h["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    h["local"] = (t + pd.Timedelta(hours=OFFSET)).dt.tz_localize(None)
    h["month"] = h["local"].dt.strftime("%Y-%m")
    need = lambda m: pd.date_range(f"{m}-01", pd.Period(m, "M").end_time.normalize() + pd.Timedelta(days=1), freq="h", inclusive="left")   # noqa: E731
    held = h.groupby("month")["local"].nunique().to_dict()
    if month:
        label = pd.Period(month, "M").strftime("%B %Y")
        if held.get(month, 0) < 0.99 * len(need(month)):
            last = h["local"].max().strftime("%d %B %Y").lstrip("0")
            raise NoData(f"the table holds {held.get(month, 0):,} of the {len(need(month)):,} hours of {label} (ERCOT's reports are held to {last}), under 99 percent")
        kind = "the month named"
    else:
        whole = [m for m in sorted(held) if held[m] >= 0.99 * len(need(m))]
        if not whole:
            raise NoData("the table holds no whole month")
        month, kind = whole[-1], "no month was named: the latest whole month held"
        label = pd.Period(month, "M").strftime("%B %Y")
    g = h[h["month"] == month].sort_values("ts_utc")
    lacking = sorted({x.strftime("%d %B").lstrip("0") for x in need(month).difference(pd.DatetimeIndex(g["local"]))})
    rows = [{"hour_utc": r["ts_utc"], "fleet_net_mwh": round(float(r["net_mwh"]), 6), "resources": int(r["resources"]), "table": TABLES[0], "read": r["read"]}
            for _, r in g.iterrows()]
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "label": label, "kind": kind, "hours_in_month": len(need(month)), "lacking": lacking,
                  "asks": f"What was the highest hourly discharge (and charge) of ERCOT's battery fleet in {label}, and how much energy did it discharge and charge? ({kind})"}


def day(hour_utc):
    return (pd.Timestamp(hour_utc) + pd.Timedelta(hours=OFFSET)).strftime("%d %B").lstrip("0")


def numbers(rows):
    hi = max(rows, key=lambda r: r["fleet_net_mwh"])
    lo = min(rows, key=lambda r: r["fleet_net_mwh"])
    v = [r["fleet_net_mwh"] for r in rows]
    return {"hours": len(rows), "max_discharge_mw": round(hi["fleet_net_mwh"], 6), "max_discharge_hour_utc": hi["hour_utc"],
            "max_charge_mw": round(-lo["fleet_net_mwh"], 6), "max_charge_hour_utc": lo["hour_utc"],
            "discharged_gwh": round(sum(x for x in v if x > 0) / 1000, 6), "charged_gwh": round(-sum(x for x in v if x < 0) / 1000, 6),
            "resources_max": max(r["resources"] for r in rows),
            # chain 840 (D2, the fourth twenty's b09): the month's charging and discharging spread over every hour held
            "avg_charge_mw": round(-sum(x for x in v if x < 0) / len(v), 6), "avg_discharge_mw": round(sum(x for x in v if x > 0) / len(v), 6)}


def card(rows, meta, n):
    whole = n["hours"] == meta["hours_in_month"]
    sub = (f"In {meta['label']}, ERCOT's battery fleet discharged at most {fmt(n['max_discharge_mw'], 0)} MW over an hour (net, on {day(n['max_discharge_hour_utc'])}) "
           f"and charged at most {fmt(n['max_charge_mw'], 0)} MW (on {day(n['max_charge_hour_utc'])}); over the month it discharged {fmt(n['discharged_gwh'], 0)} GWh net "
           f"in its discharging hours and charged {fmt(n['charged_gwh'], 0)} GWh in its charging hours; spread over all {fmt(n['hours'], 0)} hours held, "
           f"an average of {fmt(n['avg_charge_mw'], 0)} MW charging and {fmt(n['avg_discharge_mw'], 0)} MW discharging")
    gap = "" if whole else (f" The table lacks {meta['hours_in_month'] - n['hours']} hours of {meta['label']}, on {', '.join(meta['lacking'][:8])}"
                            f"{' and other days' if len(meta['lacking']) > 8 else ''}; an hour not held is not filled.")
    why = (f"ERCOT's 60-Day SCED Disclosure, Energy Storage Resources: each resource's telemetered net output over the hour, summed over the fleet "
           f"(up to {fmt(n['resources_max'], 0)} resources), each hour of {meta['label']} in Central standard time ({meta['kind']}).{gap} The highest discharge "
           f"is the hour beginning {n['max_discharge_hour_utc'][:13].replace('T', ' ')}:00 UTC. An hour is the fleet's net: some batteries can charge while others "
           "discharge, so the energy figures are the sums over the hours in which the fleet as a whole discharged or charged.")
    by = {}
    for r in rows:
        k = (pd.Timestamp(r["hour_utc"]) + pd.Timedelta(hours=OFFSET)).strftime("%Y-%m-%d")
        by[k] = max(by.get(k, float("-inf")), r["fleet_net_mwh"])
    days = sorted(by)
    chart = {"kind": "bars_free", "x": days, "x_label": f"Day of {meta['label']}, ERCOT",
             "series": [{"name": "The day's highest hour of fleet net discharge, MW", "type": "bar", "unit": "MW", "values": [round(by[k], 0) for k in days]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("ERCOT batteries", meta["label"], f"{fmt(n['max_discharge_mw'], 0)} MW, the highest hour", "discharged", f"{fmt(n['discharged_gwh'], 0)} GWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, ercot_battery_month). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
v = d["fleet_net_mwh"]
print("hours=%%d" %% len(d))
print("max_discharge_mw=%%.3f" %% v.max())
print("max_charge_mw=%%.3f" %% -v.min())
print("discharged_gwh=%%.3f" %% (v[v > 0].sum() / 1000))
print("charged_gwh=%%.3f" %% (-v[v < 0].sum() / 1000))
print("avg_charge_mw=%%.3f" %% (-v[v < 0].sum() / len(v)))
print("avg_discharge_mw=%%.3f" %% (v[v > 0].sum() / len(v)))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, ercot_battery_month: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring fleet_net_mwh, replace force",
        'display "hours=" _N',
        "summarize fleet_net_mwh",
        'display "max_discharge_mw=" %12.3f r(max)',
        'display "max_charge_mw=" %12.3f -r(min)',
        "summarize fleet_net_mwh if fleet_net_mwh > 0",
        'display "discharged_gwh=" %12.3f r(sum) / 1000',
        "summarize fleet_net_mwh if fleet_net_mwh < 0",
        'display "charged_gwh=" %12.3f -r(sum) / 1000',
    ])


SOURCE_PATH = os.path.abspath(__file__)
