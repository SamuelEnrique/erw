#!/usr/bin/env python3
"""The battery tab's ancillary income between two bounds (chain 900, part C, session 21010): the model's figure, an upper
bound, beside what ERCOT's storage fleet was actually awarded day-ahead, a lower bound, month by month.

Energy Research Warehouse (ERW). The battery tab (/cost-of-power/battery, ERCOT) gives a battery's ancillary income from
battery_stack_monthly: the model sells reserves at each hour's clearing price, as much as its MW allow, co-optimized
with energy. Every MW it offers clears, so the figure is an upper bound on what a price-taking battery could be paid.
What the fleet was paid is in ercot_storage_dam_awards_monthly: ERCOT's day-ahead awards to its Energy Storage
Resources, valued at the day-ahead prices, over the MW of every resource (one with no award included). That is a lower
bound: day-ahead awards only, no real-time ancillary money, and resources that sold energy instead or offered nothing
count in the MW.

    energy(month)          battery_stack_monthly, <strategy>_<hours>h_revenue_energy_usd_per_mw: the model's energy income,
                           set beside each bound to give the income in total; it is the same figure in both totals
    upper(month, service)  battery_stack_monthly, entity ercot:HB_HUBAVG, <strategy>_<hours>h_revenue_<service>_usd_per_mw
    lower(month, service)  ercot_storage_dam_awards_monthly, revenue_<service>_usd_per_mw, entity ercot:esr_fleet (every
                           resource) and the duration class of the battery's hours (2 hours: ercot:esr_class_2_to_4h;
                           4 and 8 hours: ercot:esr_class_4h_and_over), each with its MW and resources that month

A month is compared only when both tables hold it whole (days_held equal to days_in_month in each); a month either holds
in part is listed and left out of the sums. Nothing is filled or scaled. The services are the five both tables name:
regulation up and down, responsive reserve (RRS), ERCOT contingency reserve (ECRS) and non-spinning reserve; "ancillary"
is each table's own total.

Written (no data lock: nothing under warehouse/output):

    site/data/battery_as_bounds.json                       every case the tab offers (strategy and hours), every month
    site/public/battery/erw_2026_battery_as_bounds.csv     the same, one row a case, month, service and source
                                                           (erw_2026_battery_as_bounds_replication.py and .do print the
                                                           sums of the default case from it)

    python warehouse/derived/battery_as_bounds.py --in-dir C:/.../warehouse/output [--site-dir site]

Method: docs/methods/battery_stack.md, section "Ancillary income between two bounds".
"""

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MODEL = "battery_stack_monthly"
AWARDS = "ercot_storage_dam_awards_monthly"
HUB = "ercot:HB_HUBAVG"
FLEET = "ercot:esr_fleet"
CLASS_OF = {2: "ercot:esr_class_2_to_4h", 4: "ercot:esr_class_4h_and_over", 8: "ercot:esr_class_4h_and_over"}
SERVICES = ("regup", "regdn", "rrs", "ecrs", "nspin", "ancillary")
STRATEGIES = ("foresight", "dayahead")
HOURS = (2, 4, 8)
DEFAULT = ("foresight", 4)
CSV_NAME = "erw_2026_battery_as_bounds.csv"


def header_rows(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def retrieved(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            m = re.search(r"Retrieved: (\d{8}T\d{6}Z)", line)
            if m:
                return m.group(1)
    return ""


def read(in_dir, table):
    path = os.path.join(in_dir, table + ".csv")
    df = pd.read_csv(path, skiprows=header_rows(path), low_memory=False)  # the provenance lines skipped by their count
    df["month"] = df.ts_utc.str[:7]
    return df, retrieved(path)


def model_var(service, strategy, hours, names):
    """The model's variable for a service; non-spinning reserve is 'nspin' in the newer columns, 'nonspin' in older."""
    if service == "ancillary":
        return f"{strategy}_{hours}h_revenue_ancillary_usd_per_mw"
    if service == "nspin":
        for v in (f"{strategy}_{hours}h_revenue_nspin_usd_per_mw", f"{strategy}_{hours}h_revenue_nonspin_usd_per_mw"):
            if v in names:
                return v
    return f"{strategy}_{hours}h_revenue_{service}_usd_per_mw"


def build(in_dir):
    m, m_ret = read(in_dir, MODEL)
    a, a_ret = read(in_dir, AWARDS)
    m = m[m.entity == HUB]
    names = set(m.variable)
    mv = m.pivot_table(index="month", columns="variable", values="value", aggfunc="first")
    av = {e: g.pivot_table(index="month", columns="variable", values="value", aggfunc="first") for e, g in a.groupby("entity")}
    cases = {}
    for strategy in STRATEGIES:
        for hours in HOURS:
            held = f"{strategy}_{hours}h_days_held"
            inm = f"{strategy}_{hours}h_days_in_month"
            if held not in mv.columns:
                continue
            cls = CLASS_OF[hours]
            months = []
            for month in sorted(set(mv.index) & set(av[FLEET].index)):
                mrow, frow = mv.loc[month], av[FLEET].loc[month]
                crow = av[cls].loc[month] if cls in av and month in av[cls].index else None
                model_whole = bool(mrow.get(held) == mrow.get(inm) and pd.notna(mrow.get(held)))
                awards_whole = bool(frow.get("days_held") == frow.get("days_in_month"))
                rec = {"month": month, "whole": model_whole and awards_whole,
                       "model_days": [int(mrow.get(held, 0) or 0), int(mrow.get(inm, 0) or 0)],
                       "awards_days": [int(frow.get("days_held", 0) or 0), int(frow.get("days_in_month", 0) or 0)],
                       "fleet_mw": round(float(frow.get("mw", 0) or 0), 1), "fleet_resources": int(frow.get("resources", 0) or 0),
                       "class_mw": round(float(crow.get("mw", 0) or 0), 1) if crow is not None else None,
                       "class_resources": int(crow.get("resources", 0) or 0) if crow is not None else None,
                       "upper": {}, "fleet": {}, "cls": {}}
                e = mrow.get(f"{strategy}_{hours}h_revenue_energy_usd_per_mw")
                rec["energy"] = None if pd.isna(e) else round(float(e), 4)  # the model's energy income, the same in both totals
                for s in SERVICES:
                    v = mrow.get(model_var(s, strategy, hours, names))
                    rec["upper"][s] = None if pd.isna(v) else round(float(v), 4)
                    f = frow.get(f"revenue_{s}_usd_per_mw")
                    rec["fleet"][s] = None if pd.isna(f) else round(float(f), 4)
                    c = crow.get(f"revenue_{s}_usd_per_mw") if crow is not None else None
                    rec["cls"][s] = None if c is None or pd.isna(c) else round(float(c), 4)
                months.append(rec)
            whole = [r for r in months if r["whole"]]
            sums = {}
            ev = [r["energy"] for r in whole]
            sums["energy"] = None if not whole or any(v is None for v in ev) else round(sum(ev), 4)
            for side in ("upper", "fleet"):
                sums[side] = {}
                for s in SERVICES:
                    vals = [r[side][s] for r in whole]
                    sums[side][s] = None if not whole or any(v is None for v in vals) else round(sum(vals), 4)
            # the class: only the whole months in which it holds MW and a figure, those months named, and the model and
            # the fleet summed over the same months beside it, so the three are over one span
            cm = [r for r in whole if (r["class_mw"] or 0) > 0 and r["cls"]["ancillary"] is not None]
            same = {}
            for side in ("upper", "fleet", "cls"):
                same[side] = {s: (round(sum(r[side][s] for r in cm), 4) if cm and all(r[side][s] is not None for r in cm) else None)
                              for s in SERVICES}
            cases[f"{strategy}|{hours}"] = {"class": cls, "months": months,
                                            "whole_months": [r["month"] for r in whole], "sums": sums,
                                            "class_months": [r["month"] for r in cm],
                                            "class_mw_range": [min(r["class_mw"] for r in cm), max(r["class_mw"] for r in cm)] if cm else None,
                                            "class_sums": same}
    tables = {MODEL: {"publishers": "ERCOT (the ERW's model)", "license": "public", "retrieved": m_ret},
              AWARDS: {"publishers": "ERCOT", "license": "public", "retrieved": a_ret}}
    return cases, tables


def write_csv(cases, path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("# Energy Research Warehouse (ERW): a battery's ancillary income in ERCOT between two bounds, by month and service (chain 900)\n")
        f.write("# upper: battery_stack_monthly (the ERW's model, ercot:HB_HUBAVG); fleet and class: ercot_storage_dam_awards_monthly (ERCOT's day-ahead awards to storage, per MW of the fleet or of the duration class)\n")
        f.write("# USD per MW of the battery's rated power (upper) or of the fleet's or class's MW (fleet, class). whole: 1 when both tables hold the month whole; only those months are summed\n")
        f.write("# Method: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_stack.md\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["strategy", "hours", "month", "whole", "service", "upper_usd_per_mw", "fleet_usd_per_mw", "class_usd_per_mw", "class", "fleet_mw", "class_mw"])
        for key, c in cases.items():
            strategy, hours = key.split("|")
            for r in c["months"]:
                for s in SERVICES:
                    w.writerow([strategy, hours, r["month"], int(r["whole"]), s,
                                "" if r["upper"][s] is None else r["upper"][s], "" if r["fleet"][s] is None else r["fleet"][s],
                                "" if r["cls"][s] is None else r["cls"][s], c["class"], r["fleet_mw"], "" if r["class_mw"] is None else r["class_mw"]])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    cases, tables = build(args.in_dir)
    if f"{DEFAULT[0]}|{DEFAULT[1]}" not in cases:
        print(f"FAILED: the default case {DEFAULT} is not in {MODEL}; nothing written", file=sys.stderr)
        return 1
    out = {"what": "ERW: a battery's ancillary income in ERCOT between two bounds, the model's (upper) and ERCOT's storage fleet's day-ahead awards (lower), by month and service (chain 900, part C)",
           "built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "built_by": "warehouse/derived/battery_as_bounds.py",
           "method": "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_stack.md",
           "tables": tables, "services": list(SERVICES), "default": f"{DEFAULT[0]}|{DEFAULT[1]}", "cases": cases}
    with open(os.path.join(args.site_dir, "data", "battery_as_bounds.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    write_csv(cases, os.path.join(args.site_dir, "public", "battery", CSV_NAME))
    d = cases[out["default"]]
    s = d["sums"]
    print(f"battery_as_bounds: {len(cases)} cases; default {out['default']}, whole months {d['whole_months'][0] if d['whole_months'] else '-'} to "
          f"{d['whole_months'][-1] if d['whole_months'] else '-'} ({len(d['whole_months'])}): ancillary per MW, model {s['upper']['ancillary']}, "
          f"fleet {s['fleet']['ancillary']}; class {d['class']} over {len(d['class_months'])} months, MW {d['class_mw_range']}: "
          f"model {d['class_sums']['upper']['ancillary']}, fleet {d['class_sums']['fleet']['ancillary']}, class {d['class_sums']['cls']['ancillary']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
