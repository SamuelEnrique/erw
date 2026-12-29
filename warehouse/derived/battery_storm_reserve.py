#!/usr/bin/env python3
"""ERCOT's day-ahead reserve prices in the storm week of February 2021, beside the offer cap of the time (chain 1010,
item BAT-04, session 49100; chain 1003's row C1003-24).

Energy Research Warehouse (ERW). The battery tab (/cost-of-power/battery, ERCOT) said of 2021 that reserve prices "stood
near the cap for days". They did not stand near it: in the five ERCOT operating days 15 to 19 February 2021 (Central
time, 06:00 UTC on the 15th to 06:00 UTC on the 20th, 120 hours) the day-ahead price of Responsive Reserve cleared
above the system-wide offer cap of the time, USD 9,000 per MWh, in most hours, and reached several times the cap. This
script counts those hours in the table, so that the page prints the table's count and no typed figure.

    hours(service)        the delivery hours of the window the table holds for the service (120 when whole)
    above_cap(service)    the hours whose day-ahead clearing price for capacity (mcpc_dam, USD per MW an hour) is above
                          9,000, strictly
    highest(service)      the highest price of the window and the hour it stands in

The cap of the time and the cap since are publishers' figures, typed with their documents and counted by nothing here:
USD 9,000 per MWh in February 2021 (EIA, Today in Energy, 7 May 2021) and USD 5,000 per MWh from 1 January 2022
(Potomac Economics, ERCOT's Independent Market Monitor, 2021 State of the Market Report, page 18; ERCOT's market notice
M-A120721-01 of 7 December 2021 gives the same day). The script does not say what a week like it would pay under
today's rules: that needs the battery model solved again on capped prices, which this script does not do.

A service whose window is not whole (fewer than 120 hours) stops the run: nothing is written.

Written (no data lock: nothing under warehouse/output):

    site/data/battery_storm_reserve.json     the four services of 2021, each with its hours, hours above the cap and
                                             highest price; the table's own source and retrieval lines

    python warehouse/derived/battery_storm_reserve.py --in-dir C:/.../warehouse/output [--site-dir site]

Method: docs/methods/battery_stack.md, section "The storm week's reserve prices and the offer cap".
"""

import argparse
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TABLE = "ercot_as_prices"
VARIABLE = "mcpc_dam"
START = "2021-02-15T06:00:00Z"    # 00:00 Central on 15 February 2021
END = "2021-02-20T06:00:00Z"      # 00:00 Central on 20 February 2021, not included
HOURS = 120
CAP_2021 = 9000
CAP_SINCE = 5000
CAP_SINCE_DAY = "2022-01-01"
NAMES = {"ercot:RRS": "Responsive Reserve", "ercot:REGUP": "Regulation Up", "ercot:REGDN": "Regulation Down",
         "ercot:NSPIN": "Non-Spin"}
EIA_URL = "https://www.eia.gov/todayinenergy/detail.php?id=47876"
MONITOR_URL = "https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf"


def count(path):
    """The window's rows of the table, by service: hours, hours above the cap, the highest price and its hour.

    Also returns the table's own "# Source" and "# Retrieved" lines. The header's comment lines are skipped by their
    first character at the top of the file only, never by a "#" inside a row."""
    by = {}
    said = []
    with open(path, encoding="utf-8") as f:
        cols = None
        for line in f:
            if cols is None:
                if line.startswith("#"):
                    text = line[1:].strip()
                    if text.startswith(("Source:", "Retrieved:", "Rebuilt from")):
                        said.append(text)
                    continue
                cols = line.rstrip("\r\n").split(",")
                e, v, t, x = (cols.index(c) for c in ("entity", "variable", "ts_utc", "value"))
                continue
            if ",2021-02-" not in line:
                continue
            p = line.rstrip("\r\n").split(",")
            if p[v] != VARIABLE or p[e] not in NAMES or not (START <= p[t] < END):
                continue
            by.setdefault(p[e], []).append((p[t], float(p[x])))
    return by, said


def build(path):
    by, said = count(path)
    services = {}
    for entity, name in NAMES.items():
        rows = sorted(by.get(entity, []))
        if len(rows) != HOURS or len({t for t, _ in rows}) != HOURS:
            raise RuntimeError(f"{TABLE}: {entity} holds {len(rows)} hours of {START} to {END}, not {HOURS}; nothing written")
        top = max(rows, key=lambda r: r[1])
        services[entity] = {"name": name, "hours": len(rows), "above_cap": sum(1 for _, x in rows if x > CAP_2021),
                            "highest": top[1], "highest_at": top[0]}
    return {
        "what": "ERW: ERCOT's day-ahead clearing prices for capacity (USD per MW an hour) in the five operating days 15 to "
                "19 February 2021 (Central time), Winter Storm Uri: for each reserve service, the hours held, the hours "
                "whose price stood above the system-wide offer cap of the time, and the highest price. Counted from the "
                "table by warehouse/derived/battery_storm_reserve.py; the caps are publishers' figures.",
        "table": TABLE, "variable": VARIABLE, "unit": "USD/MW-hour", "from": START, "to_excluded": END,
        "days": "15 to 19 February 2021", "hours": HOURS,
        "cap_2021_usd_per_mwh": CAP_2021, "cap_2021_source": "EIA, Today in Energy, 7 May 2021", "cap_2021_url": EIA_URL,
        "cap_since_usd_per_mwh": CAP_SINCE, "cap_since_day": CAP_SINCE_DAY,
        "cap_since_source": "Potomac Economics, 2021 State of the Market Report for the ERCOT Electricity Markets, page 18",
        "cap_since_url": MONITOR_URL,
        "services": services,
        "table_said": said,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds ercot_as_prices.csv")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    path = os.path.join(args.in_dir, TABLE + ".csv")
    if not os.path.exists(path):
        print(f"{TABLE}.csv is not in {args.in_dir}; nothing written", file=sys.stderr)
        return 1
    out = build(path)
    target = os.path.join(args.site_dir, "data", "battery_storm_reserve.json")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    for entity, s in out["services"].items():
        print(f"{entity}: {s['above_cap']} of {s['hours']} hours above {CAP_2021:,}, highest {s['highest']:,.2f} at {s['highest_at']}")
    print(f"written {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
