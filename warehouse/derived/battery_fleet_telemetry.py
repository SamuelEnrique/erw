#!/usr/bin/env python3
"""What ERCOT's real storage resources did with the energy they took in, and how far regulation moved them (chain 1010,
items BAT-11 and BAT-13).

Energy Research Warehouse (ERW). The battery tab (/cost-of-power/battery) runs a battery that is always available,
returns 86 percent of what it takes in, and is paid for reserves it is never asked to deliver. Beside those words the
page now sets two figures of ERCOT's real fleet, both worked out here from ERCOT's own telemetry of its Energy Storage
Resources, so that the page reads a file and prints no typed figure:

    round_trip     the energy every resource put out over the energy every resource took in, over every resource-hour the
                   table holds: sum of x_discharge_mwh over sum of x_charge_mwh (charge as a positive quantity). Not a
                   test of any one battery: charge still held at the end, and charge that was held at the start, are in
                   it (over seven months both are small against the energy moved).
    regulation     in the resource-hours in which a resource held regulation and no other reserve (Reg Up or Reg Down
                   above 0.5 MWh; RRS in its three kinds, ECRS and Non-Spin all zero; twelve or more SCED runs in the
                   hour), how far its output moved off its base point for each MWh of award: least squares of
                   (net output less base point) on the Reg Up award and on minus the Reg Down award, no constant. The
                   audit of the battery model (session 9840, finding 1) measured it this way; this is that measure made
                   again from the table.

Nothing is filled, scaled or assumed. A table with no resource-hour stops the run: nothing is written.

Read: ercot_sced_esr_hourly (ERCOT, 60-Day SCED Disclosure Reports, the file 60d_ESR_Data_in_SCED, by resource and
hour; license public).

Written (no data lock: nothing under warehouse/output):

    site/data/battery_fleet_telemetry.json     the sums, the two ratios, the days and resources they cover, and the
                                               table's own retrieval line

    python warehouse/derived/battery_fleet_telemetry.py --in-dir C:/.../warehouse/output [--site-dir site]

Method: docs/methods/battery_earns_algorithm.md, section 6 ("What the model cannot see"), the line on the real fleet.
"""

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
TABLE = "ercot_sced_esr_hourly"
OUT_NAME = "battery_fleet_telemetry.json"
OTHER = ("x_as_rrspfr_mwh", "x_as_rrsffr_mwh", "x_as_rrsufr_mwh", "x_as_ecrs_mwh", "x_as_nspin_mwh")
MIN_RUNS = 12          # an hour of SCED runs: the audit's rule for an hour that is whole
MIN_AWARD = 0.5        # MWh of regulation held in the hour


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def build(in_dir):
    path = os.path.join(in_dir, TABLE + ".csv")
    if not os.path.exists(path):
        raise SystemExit(f"{TABLE}.csv is not in {in_dir}: nothing written")
    said = {"days": None, "retrieved": None, "source": None}
    resources = set()
    hours = 0
    dis = chg = 0.0
    first = last = None
    # the normal equations of the least squares, two unknowns and no constant
    n = 0
    suu = sdd = sud = suy = sdy = 0.0
    with open(path, encoding="utf-8", newline="") as f:
        def body():
            for ln in f:
                if ln.startswith("#"):
                    m = re.match(r"# Operating days held: (\d+), (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2})", ln)
                    if m:
                        said["days"] = (int(m.group(1)), m.group(2), m.group(3))
                    m = re.match(r"# Retrieved: (\S+)", ln)
                    if m:
                        said["retrieved"] = m.group(1)
                    if ln.startswith("# Source: "):
                        said["source"] = ln[len("# Source: "):].strip()
                    continue
                yield ln
        for r in csv.DictReader(body()):
            if r["variable"] != "net_output_mwh":
                continue
            hours += 1
            resources.add(r["entity"])
            ts = r["ts_utc"]
            first = ts if first is None or ts < first else first
            last = ts if last is None or ts > last else last
            dis += num(r["x_discharge_mwh"]) or 0.0
            chg += abs(num(r["x_charge_mwh"]) or 0.0)
            runs, up, dn = num(r["x_sced_runs"]), num(r["x_as_regup_mwh"]) or 0.0, num(r["x_as_regdn_mwh"]) or 0.0
            if runs is None or runs < MIN_RUNS or not (up > MIN_AWARD or dn > MIN_AWARD):
                continue
            if sum(abs(num(r[c]) or 0.0) for c in OTHER) >= 1e-9:
                continue
            net, base = num(r["value"]), num(r["x_base_point_mwh"])
            if net is None or base is None:
                continue
            y, a, b = net - base, up, -dn
            n += 1
            suu += a * a
            sdd += b * b
            sud += a * b
            suy += a * y
            sdy += b * y
    if not hours or chg <= 0:
        raise SystemExit(f"{TABLE} holds no resource-hour with energy taken in: nothing written")
    if said["days"] is None:
        raise SystemExit(f"{TABLE}'s header does not say which operating days it holds: nothing written")
    det = suu * sdd - sud * sud
    reg = None
    if n and abs(det) > 1e-12:
        reg = {"resource_hours": n, "up": round((suy * sdd - sdy * sud) / det, 4), "down": round((sdy * suu - suy * sud) / det, 4),
               "rule": f"resource-hours with {MIN_RUNS} or more SCED runs, Reg Up or Reg Down above {MIN_AWARD} MWh and no other reserve; least squares of net output less base point on the Reg Up award and on minus the Reg Down award, no constant"}
    return {
        "what": "ERW: what ERCOT's storage resources put out over what they took in, and how far their output moved off the base point for each MWh of regulation held, from ERCOT's telemetry by resource and hour (chain 1010, items BAT-11 and BAT-13)",
        "built_by": "warehouse/derived/battery_fleet_telemetry.py",
        "table": TABLE, "table_retrieved": said["retrieved"], "source": said["source"],
        "operating_days": said["days"][0], "first_day": said["days"][1], "last_day": said["days"][2],
        "first_hour_utc": first, "last_hour_utc": last,
        "resources": len(resources), "resource_hours": hours,
        "discharge_mwh": round(dis, 1), "charge_mwh": round(chg, 1), "round_trip": round(dis / chg, 4),
        "regulation": reg,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds ercot_sced_esr_hourly.csv")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    out = build(args.in_dir)
    out["built"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    target = os.path.join(args.site_dir, "data", OUT_NAME)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    reg = out["regulation"]
    print(f"{out['resource_hours']:,} resource-hours of {out['resources']} resources, {out['first_day']} to {out['last_day']}: "
          f"{out['discharge_mwh']:,.1f} MWh out over {out['charge_mwh']:,.1f} in, {out['round_trip']:.4f}; "
          + (f"regulation moved {reg['up']:.4f} of Reg Up and {reg['down']:.4f} of Reg Down over {reg['resource_hours']:,} resource-hours" if reg else "no regulation hours")
          + f" -> {os.path.relpath(target, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
