#!/usr/bin/env python3
"""Winter Storm Uri: the lowest hour of 15 February 2021, and the money of the hours after load shed ended.

Energy Research Warehouse (ERW), chain 1010 (TEA-04). Two facts the problem sets and the Uri page print, written to
site/data/uri_after_shed.json so that the site computes them from a file and types neither:

1. The lowest hourly real-time price at ERCOT's hub average on 15 February 2021 (Central day), while customers were
   being cut off: the reason the Public Utility Commission of Texas ordered the price held at the cap that day.
2. Of the money a merchant solar plant at that hub made in the storm's window (7 to 24 February 2021, the window of
   event_window_daily), the share that fell in the hours from the lifting of the last order to cut load (23:55 on
   17 February, taken as the midnight that follows) to the last hour the price stood at the cap (the hour from 08:00
   on 19 February).

Inputs, read only:
  site/data/merchant_snapshot.json        the hub's hourly real-time prices and each storm day's solar money per MW
                                          (warehouse/derived/merchant_revenue.py)
  eia930_region_fuel_hourly               Texas's hourly solar output on 19 February 2021 (EIA-930, the hour's start),
                                          to split that one day's money at 09:00. Read from --tables; when the table
                                          is not on the machine the hours already in the file are kept and said so.

The time load shed ended is ERCOT's Independent Market Monitor's (Potomac Economics, letter to the Public Utility
Commission of Texas of 4 March 2021, Project 51812): "ERCOT recalled the last of the firm load shed instructions at
23:55 on February 17, 2021". It is typed here once, as LIFTED.

No request, no model, no data lock: the one file written is outside warehouse/output.

    python warehouse/derived/uri_after_shed.py --tables C:/path/to/warehouse/output     # write the file
    python warehouse/derived/uri_after_shed.py --check                                    # exit 1 if it is stale
"""

import argparse
import csv
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SNAP = os.path.join(ROOT, "site", "data", "merchant_snapshot.json")
OUT = os.path.join(ROOT, "site", "data", "uri_after_shed.json")
TABLE = "eia930_region_fuel_hourly"
EVENT = "uri_2021"
LOW_DAY = "2021-02-15"       # the first day of rotating outages, and the day of the Commission's order
LIFTED = "2021-02-18"        # the Central day that begins five minutes after the last order to cut load was recalled
SPLIT_DAY = "2021-02-19"     # the day the price left the cap
CAP_FLOOR = 8900.0           # "at the cap": at or above USD 8,900 per MWh, the Uri page's own rule (URI_NEAR_CAP)
UTC_OFFSET_HOURS = 6         # Central Standard Time in February


def table_hours(tables):
    """Texas's solar MW for the 24 Central hours of SPLIT_DAY, from the table's rows; None when the table is not there."""
    path = os.path.join(tables, TABLE + ".csv")
    if not os.path.isfile(path):
        return None, None
    start = dt.datetime.fromisoformat(SPLIT_DAY) + dt.timedelta(hours=UTC_OFFSET_HOURS)
    want = {(start + dt.timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ"): h for h in range(24)}
    got, retrieved = {}, None
    with open(path, encoding="utf-8", newline="") as f:
        for line in f:
            if line.startswith("# Retrieved:"):
                retrieved = line.split(":", 1)[1].strip().split(" ")[0]
            if not line.startswith("eia930:TEX,net_generation_solar_mw,2021-02-"):
                continue
            row = next(csv.reader([line]))
            if row[2] in want:
                got[want[row[2]]] = float(row[3])
    if len(got) != 24:
        raise SystemExit(f"{TABLE}: {len(got)} of the 24 hours of {SPLIT_DAY} are held; nothing written")
    return [got[h] for h in range(24)], retrieved


def facts(solar_mw, solar_from):
    with open(SNAP, encoding="utf-8") as f:
        e = json.load(f)["isos"]["ercot"]
    u = e["stress"][EVENT]
    price = e["price"]
    win = [d for d in u["days"] if d["window"]]
    by = {d["day"]: d for d in win}
    hours = lambda day: price[by[day]["i0"]:by[day]["i1"]]
    p15, p19 = hours(LOW_DAY), hours(SPLIT_DAY)
    if len(p15) != 24 or len(p19) != 24 or any(v is None for v in p15 + p19):
        raise SystemExit("the snapshot does not hold 24 prices for both days; nothing written")
    low = min(p15)
    # the hours of the split day still at the cap, from its first hour on
    at_cap = 0
    while at_cap < 24 and p19[at_cap] >= CAP_FLOOR:
        at_cap += 1
    if any(v < CAP_FLOOR for v in hours(LIFTED)):
        raise SystemExit(f"{LIFTED} has an hour under the cap; the count of hours would not be one run")
    money = [solar_mw[h] * p19[h] for h in range(24)]
    part = sum(money[:at_cap]) / sum(money)
    total = sum(d["solar"] for d in win)
    after = by[LIFTED]["solar"] + part * by[SPLIT_DAY]["solar"]
    return {
        "_about": "Chain 1010 (TEA-04): two facts of Winter Storm Uri at ERCOT's hub average, written by "
                  "warehouse/derived/uri_after_shed.py from site/data/merchant_snapshot.json and Texas's hourly solar "
                  "output of 19 February 2021. Not typed: run the script with --check.",
        "hub": e["hub"],
        "window": [u["start"], u["end"]],
        "low_day": LOW_DAY,
        "low_usd_mwh": low,
        "low_hour_local": p15.index(low),
        "shed_lifted": "2021-02-17T23:55 Central, ERCOT's Independent Market Monitor's letter of 4 March 2021 (Public Utility "
                       "Commission of Texas, Project 51812)",
        "after_from": LIFTED + "T00:00",
        "after_to": f"{SPLIT_DAY}T{at_cap:02d}:00",
        "hours_after": 24 + at_cap,
        "cap_floor_usd_mwh": CAP_FLOOR,
        "solar_window_usd_per_mw": round(total, 4),
        "solar_after_usd_per_mw": round(after, 4),
        "share_after_pct": round(100 * after / total, 2),
        "split_day": SPLIT_DAY,
        "split_day_share_before_cap_left": round(part, 4),
        "split_day_solar_mw_by_local_hour": solar_mw,
        "split_day_solar_from": solar_from,
    }


def text(solar_mw, solar_from):
    return json.dumps(facts(solar_mw, solar_from), indent=1, ensure_ascii=False) + "\n"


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
    solar, retrieved = table_hours(a.tables)
    if solar is None:
        if old is None:
            raise SystemExit(f"{TABLE} is not under {a.tables} and there is no file yet; nothing written")
        solar, solar_from = old["split_day_solar_mw_by_local_hour"], old["split_day_solar_from"]
        print(f"{TABLE} is not on this machine: the file's own 24 hours are kept")
    else:
        solar_from = f"ERW table {TABLE}, entity eia930:TEX, variable net_generation_solar_mw (EIA-930, the hour's start), retrieved {retrieved}"
    new = text(solar, solar_from)
    if a.check:
        same = old is not None and old_text == new
        print("site/data/uri_after_shed.json " + ("is current" if same else "is stale"))
        return 0 if same else 1
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
    d = json.loads(new)
    print("wrote site/data/uri_after_shed.json:", d["low_usd_mwh"], "at hour", d["low_hour_local"], "|", d["hours_after"], "hours,",
          d["share_after_pct"], "percent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
