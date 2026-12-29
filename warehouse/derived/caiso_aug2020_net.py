#!/usr/bin/env python3
"""California, August 2020: each outage day's highest hour of demand, and of demand less wind and solar.

Energy Research Warehouse (ERW), chain 1010 (TEA-03). The problem set "When the grid broke" asks which August day's
peak stood furthest above earlier years (18 August) and sets it beside 14 August, the first day of rotating outages.
Its closing sentence said that the outages came before demand peaked. The fuller fact is in two figures a day: the
highest hour of demand, and the highest hour of demand less wind and solar, which is what every other plant had to
meet. This script works both out for 14, 15 and 18 August 2020 (Pacific days) and writes them, with the 24 hours they
come from, to site/data/caiso_aug2020_net.json, so that the site's sentence is composed from a file and not typed.

Inputs, read only, from --tables:
  eia930_ba_demand_hourly        California ISO's hourly demand (EIA-930, entity eia930:CISO, the hour's start)
  caiso_fuel_supply_history      California ISO's own hourly solar and wind output (Today's Outlook, the hour's start)
When the tables are not on the machine the hours already in the file are kept and said so.

No request, no model, no data lock: the one file written is outside warehouse/output.

    python warehouse/derived/caiso_aug2020_net.py --tables C:/path/to/warehouse/output     # write the file
    python warehouse/derived/caiso_aug2020_net.py --check                                    # exit 1 if it is stale
"""

import argparse
import csv
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "site", "data", "caiso_aug2020_net.json")
DEMAND, SUPPLY = "eia930_ba_demand_hourly", "caiso_fuel_supply_history"
DAYS = ["2020-08-14", "2020-08-15", "2020-08-18"]    # the two days of rotating outages, and the day of the highest demand
UTC_OFFSET_HOURS = 7                                  # Pacific Daylight Time in August


def stamps(day):
    start = dt.datetime.fromisoformat(day) + dt.timedelta(hours=UTC_OFFSET_HOURS)
    return {(start + dt.timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ"): h for h in range(24)}


def read(tables, name, prefixes):
    """{variable: {ts_utc: value}} for the lines of one table that begin with a prefix; None when the table is not there."""
    path = os.path.join(tables, name + ".csv")
    if not os.path.isfile(path):
        return None, None
    got, retrieved = {}, None
    with open(path, encoding="utf-8", newline="") as f:
        for line in f:
            if line.startswith("# Retrieved:"):
                retrieved = line.split(":", 1)[1].strip().split(" ")[0]
            if not line.startswith(prefixes):
                continue
            row = next(csv.reader([line]))
            got.setdefault(row[1], {})[row[2]] = float(row[3])
    return got, retrieved


def table_hours(tables):
    dem, dem_at = read(tables, DEMAND, ("eia930:CISO,demand_mw,2020-08-1",))
    sup, sup_at = read(tables, SUPPLY, ("caiso:ISO,solar_mw,2020-08-1", "caiso:ISO,wind_mw,2020-08-1"))
    if dem is None or sup is None:
        return None, None
    days = {}
    for day in DAYS:
        want = stamps(day)
        one = {}
        for key, src in (("demand_mw", dem.get("demand_mw", {})), ("solar_mw", sup.get("solar_mw", {})), ("wind_mw", sup.get("wind_mw", {}))):
            hours = {want[ts]: v for ts, v in src.items() if ts in want}
            if len(hours) != 24:
                raise SystemExit(f"{key}: {len(hours)} of the 24 hours of {day} are held; nothing written")
            one[key] = [hours[h] for h in range(24)]
        days[day] = one
    src = {"demand_from": f"ERW table {DEMAND}, entity eia930:CISO, variable demand_mw (EIA-930, the hour's start), retrieved {dem_at}",
           "wind_solar_from": f"ERW table {SUPPLY}, entity caiso:ISO, variables solar_mw and wind_mw (California ISO, Today's Outlook, "
                              f"the mean of the hour's twelve 5-minute values), retrieved {sup_at}"}
    return days, src


def facts(days, src):
    out = {}
    for day in DAYS:
        d = days[day]
        net = [d["demand_mw"][h] - d["solar_mw"][h] - d["wind_mw"][h] for h in range(24)]
        top, ntop = max(range(24), key=d["demand_mw"].__getitem__), max(range(24), key=net.__getitem__)
        out[day] = {"peak_demand_mw": d["demand_mw"][top], "peak_demand_hour_local": top,
                    "peak_net_mw": round(net[ntop], 2), "peak_net_hour_local": ntop,
                    "solar_mw_at_peak_net": d["solar_mw"][ntop], "wind_mw_at_peak_net": d["wind_mw"][ntop],
                    "demand_mw": d["demand_mw"], "solar_mw": d["solar_mw"], "wind_mw": d["wind_mw"]}
    return {
        "_about": "Chain 1010 (TEA-03): California ISO, the outage days of August 2020. Each day's highest hour of demand and "
                  "of demand less wind and solar, with the 24 Pacific hours they come from, written by "
                  "warehouse/derived/caiso_aug2020_net.py. Not typed: run the script with --check.",
        "zone": "America/Los_Angeles (UTC-7 in August); a list's place is the local hour the value's hour starts at",
        "outage_days": DAYS[:2],
        **src,
        "days": out,
    }


def text(days, src):
    return json.dumps(facts(days, src), indent=1, ensure_ascii=False) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", default=os.path.join(ROOT, "warehouse", "output"))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    old = None
    if os.path.isfile(OUT):
        with open(OUT, encoding="utf-8") as f:
            old_text = f.read()
        old = json.loads(old_text)
    days, src = table_hours(a.tables)
    if days is None:
        if old is None:
            raise SystemExit(f"{DEMAND} and {SUPPLY} are not both under {a.tables} and there is no file yet; nothing written")
        days = {d: {k: old["days"][d][k] for k in ("demand_mw", "solar_mw", "wind_mw")} for d in DAYS}
        src = {k: old[k] for k in ("demand_from", "wind_solar_from")}
        print("the tables are not on this machine: the file's own hours are kept")
    new = text(days, src)
    if a.check:
        same = old is not None and old_text == new
        print("site/data/caiso_aug2020_net.json " + ("is current" if same else "is stale"))
        return 0 if same else 1
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
    d = json.loads(new)["days"]
    for day in DAYS:
        print(day, "peak demand", d[day]["peak_demand_mw"], "at", d[day]["peak_demand_hour_local"], "| less wind and solar",
              d[day]["peak_net_mw"], "at", d[day]["peak_net_hour_local"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
