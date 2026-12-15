#!/usr/bin/env python3
"""ERW, What a battery earns (/cost-of-power/battery, ERCOT): the battery's ancillary income between two bounds, rebuilt
from erw_2026_battery_as_bounds.csv. The Python mirror of erw_2026_battery_as_bounds_replication.do, step for step.
Standard library only.

    python erw_2026_battery_as_bounds_replication.py [erw_2026_battery_as_bounds.csv] [strategy] [hours]

The default case: ERCOT, a 4-hour battery, perfect foresight. Upper bound: the ERW's model, which sells reserves at each
hour's day-ahead clearing price as far as its MW allow, every MW it offers cleared (battery_stack_monthly). Lower bound:
what ERCOT's storage fleet was awarded day-ahead for the same services, per MW of every storage resource, one with no
award included (ercot_storage_dam_awards_monthly). Only the months both tables hold whole are summed (whole = 1). The
duration class (2 hours: resources of 2 to 4 hours; 4 and 8 hours: 4 hours and over, by each resource's highest state of
charge over its highest output in real time) is summed over the whole months in which it holds MW, with the model and the
fleet over those same months. Method: docs/methods/battery_stack.md, "Ancillary income between two bounds" (chain 900).
"""

import csv
import os
import sys

CSV_NAME = "erw_2026_battery_as_bounds.csv"
HEADER_LINES = 4             # the do-file: varnames(5) rowrange(6)
SERVICES = ("regup", "regdn", "rrs", "ecrs", "nspin", "ancillary")


def num(x):
    return None if x == "" else float(x)


def main(argv):
    path = argv[1] if len(argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), CSV_NAME)
    strategy = argv[2] if len(argv) > 2 else "foresight"
    hours = argv[3] if len(argv) > 3 else "4"
    with open(path, encoding="utf-8", newline="") as f:
        for _ in range(HEADER_LINES):
            next(f)
        rows = [r for r in csv.DictReader(f) if r["strategy"] == strategy and r["hours"] == hours]
    if not rows:
        print(f"no rows for {strategy}, {hours} hours")
        return 1
    whole = [r for r in rows if r["whole"] == "1"]
    months = sorted({r["month"] for r in whole})
    print(f"case: {strategy}, {hours} hours; months held whole by both tables: {len(months)}, {months[0]} to {months[-1]}")
    print("USD per kW over those months (USD per MW over 1,000):")
    print(f"  {'service':<10}{'upper (model)':>15}{'lower (fleet)':>15}{'lower/upper':>13}")
    for s in SERVICES:
        sel = [r for r in whole if r["service"] == s]
        up = sum(num(r["upper_usd_per_mw"]) for r in sel)
        lo = sum(num(r["fleet_usd_per_mw"]) for r in sel)
        share = f"{100 * lo / up:.1f}%" if up else "-"
        print(f"  {s:<10}{up / 1000:>15.2f}{lo / 1000:>15.2f}{share:>13}")
    cls = rows[0]["class"]
    cm = sorted({r["month"] for r in whole if r["service"] == "ancillary" and r["class_usd_per_mw"] != "" and num(r["class_mw"] or "0") > 0})
    sel = [r for r in whole if r["service"] == "ancillary" and r["month"] in cm]
    if sel:
        mw = [num(r["class_mw"]) for r in sel]
        print(f"the class {cls}, the whole months it holds MW: {len(cm)}, {cm[0]} to {cm[-1]}, {min(mw):,.1f} to {max(mw):,.1f} MW")
        print(f"  ancillary, USD per kW: model {sum(num(r['upper_usd_per_mw']) for r in sel) / 1000:.2f}, "
              f"fleet {sum(num(r['fleet_usd_per_mw']) for r in sel) / 1000:.2f}, class {sum(num(r['class_usd_per_mw']) for r in sel) / 1000:.2f}")
    else:
        print(f"the class {cls} holds no MW in a whole month")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
