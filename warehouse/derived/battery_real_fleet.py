#!/usr/bin/env python3
"""What Texas's real storage fleet made by month, beside the battery model's figure for the same months (chain 1010,
item BAT-01).

Energy Research Warehouse (ERW). The battery tab (/cost-of-power/battery, ERCOT) said that a battery "earned" what the
model gives it. Under its headline it now sets the model's battery beside ERCOT's real fleet over the same months. This
script copies the monthly figures that sentence is worked out from, so that the page reads a file, makes no new read of
the live set and prints no typed figure. It computes nothing: every value is a row of a table.

    fleet(month)          ercot_storage_rt_monthly, entity ercot:esr_fleet, revenue_market_hub_usd_per_mw: the fleet's
                          day-ahead awards plus what it did in real time beyond its day-ahead position, valued at the
                          hub average's price, in USD per MW of the fleet's power (ERCOT's 60-day disclosures). Only
                          the months the table holds whole (days_held equal to days_in_month); a partial month is
                          listed with its days and carries no figure.
    model(case, month)    battery_stack_monthly, entity ercot:HB_HUBAVG, <strategy>_<N>h_revenue_total_usd_per_mw, for
                          each strategy and duration, for the fleet's whole months, and only where the model holds
                          every day of the month too.

The page adds the months up itself (site/lib/battery/realfleet.ts) and draws the sentence only for a case whose model
figure stands in every one of the fleet's whole months. The fleet's figure is the awards page's own (its real-time
section adds the same rows). It is not what any one battery earned: contracts outside the market, the real-time
ancillary service imbalance and the other charges and credits of a settlement statement are in neither table.

No whole month in the fleet's table stops the run: nothing is written.

Written (no data lock: nothing under warehouse/output):

    site/data/battery_real_fleet.json     the fleet's whole months and each case's model figure for them; the two
                                          tables' own retrieval lines

    python warehouse/derived/battery_real_fleet.py --in-dir C:/.../warehouse/output [--site-dir site]

Method: docs/methods/battery_earns_algorithm.md, section 4.3a.
"""

import argparse
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FLEET_TABLE = "ercot_storage_rt_monthly"
FLEET_ENTITY = "ercot:esr_fleet"
FLEET_VARIABLE = "revenue_market_hub_usd_per_mw"
MODEL_TABLE = "battery_stack_monthly"
MODEL_ENTITY = "ercot:HB_HUBAVG"
CASES = [f"{s}_{d}h" for s in ("foresight", "dayahead") for d in (2, 4, 8)]


def rows_of(path, entity, wanted):
    """The table's rows of one entity for the variables wanted, as {variable: {month: value}}, and its "# Retrieved" line.

    The header's comment lines are skipped by their first character at the top of the file only, never by a "#" inside
    a row."""
    by, said, cols = {}, [], None
    with open(path, encoding="utf-8") as f:
        for line in f:
            if cols is None:
                if line.startswith("#"):
                    text = line[1:].strip()
                    if text.startswith(("Retrieved:", "Rebuilt from", "Operating days:")):
                        said.append(text)
                    continue
                cols = line.rstrip("\r\n").split(",")
                e, v, t, x = (cols.index(c) for c in ("entity", "variable", "ts_utc", "value"))
                continue
            if not line.startswith(entity + ","):
                continue
            p = line.rstrip("\r\n").split(",")
            if p[e] == entity and p[v] in wanted:
                by.setdefault(p[v], {})[p[t][:7]] = float(p[x])
    return by, said


def build(in_dir):
    fleet, fleet_said = rows_of(os.path.join(in_dir, FLEET_TABLE + ".csv"), FLEET_ENTITY, {"days_held", "days_in_month", FLEET_VARIABLE})
    held, days, value = fleet.get("days_held", {}), fleet.get("days_in_month", {}), fleet.get(FLEET_VARIABLE, {})
    months = sorted(m for m in value if m in held and m in days and held[m] == days[m])
    if not months:
        raise RuntimeError(f"{FLEET_TABLE}: no month of {FLEET_ENTITY} is held whole; nothing written")
    partial = {m: f"{int(held[m])} of {int(days[m])} days" for m in sorted(held) if m in days and held[m] != days[m]}
    wanted = {f"{c}_{v}" for c in CASES for v in ("revenue_total_usd_per_mw", "days_held", "days_in_month")}
    model, model_said = rows_of(os.path.join(in_dir, MODEL_TABLE + ".csv"), MODEL_ENTITY, wanted)
    cases = {}
    for c in CASES:
        total, h, d = (model.get(f"{c}_{v}", {}) for v in ("revenue_total_usd_per_mw", "days_held", "days_in_month"))
        cases[c] = {m: total[m] for m in months if m in total and m in h and m in d and h[m] == d[m]}
    return {
        "what": "ERW: what ERCOT's storage fleet made by month in its day-ahead and real-time markets (real time at the hub "
                "average's price), per MW of the fleet's power, for the months its table holds whole; and the battery "
                "model's revenue for the same months, per MW, for each strategy and duration, where the model holds the "
                "month whole. Rows copied from the two tables by warehouse/derived/battery_real_fleet.py; nothing is "
                "computed or filled.",
        "unit": "USD per MW of power and month",
        "fleet_table": FLEET_TABLE, "fleet_entity": FLEET_ENTITY, "fleet_variable": FLEET_VARIABLE,
        "model_table": MODEL_TABLE, "model_entity": MODEL_ENTITY, "model_variable": "<strategy>_<N>h_revenue_total_usd_per_mw",
        "months": months,
        "partial": partial,
        "fleet": {m: value[m] for m in months},
        "model": cases,
        "fleet_said": fleet_said, "model_said": model_said,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds ercot_storage_rt_monthly.csv and battery_stack_monthly.csv")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    for t in (FLEET_TABLE, MODEL_TABLE):
        if not os.path.exists(os.path.join(args.in_dir, t + ".csv")):
            print(f"{t}.csv is not in {args.in_dir}; nothing written", file=sys.stderr)
            return 1
    try:
        out = build(args.in_dir)
    except RuntimeError as err:
        print(str(err), file=sys.stderr)
        return 1
    target = os.path.join(args.site_dir, "data", "battery_real_fleet.json")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"fleet: {out['months'][0]} to {out['months'][-1]}, {len(out['months'])} whole months, {sum(out['fleet'].values()) / 1000:.2f} USD per kW")
    for c, ms in out["model"].items():
        print(f"{c}: {len(ms)} of {len(out['months'])} months, {sum(ms.values()) / 1000:.2f} USD per kW")
    print(f"written {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
