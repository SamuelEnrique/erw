#!/usr/bin/env python3
"""ERW, What a battery earns (/cost-of-power/battery): the CO2 row of the default case, rebuilt from
erw_2026_battery_carbon.csv. The Python mirror of erw_2026_battery_carbon_replication.do, step for step. Standard
library only.

    python erw_2026_battery_carbon_replication.py [erw_2026_battery_carbon.csv]

The default case: ERCOT, a 4-hour battery, perfect foresight, round trip 86 percent, one cycle a day, 100 MW. For each
hour, energy discharged times the grid's carbon intensity in that hour, less energy charged times the intensity of the
hour it charged; days marked day_left_out (the battery moves energy in an hour with no intensity) are left out whole.
Each day, the charge still stored at its end is left out of the charge, at the day's average charging intensity: the
model's next day starts empty, so that energy was never used (the state of charge at the day's end is the sum of
sqrt(0.86) x charge less discharge / sqrt(0.86); over sqrt(0.86) it is the grid energy that charged it).
Average rate, not marginal. Method: docs/methods/battery_carbon.md (chain 820, session 15001).
"""

import csv
import os
import sys

CSV_NAME = "erw_2026_battery_carbon.csv"
HEADER_LINES = 12            # the do-file: varnames(13) rowrange(14)
MW = 100
ETA = 0.86 ** 0.5           # the model's efficiency each way: the round trip's square root


def main(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().splitlines()[HEADER_LINES:]
    rows = list(csv.DictReader(lines))
    kept = [r for r in rows if r["day_left_out"] == "0"]
    days_all = sorted({r["local_day"] for r in rows})
    days_kept = sorted({r["local_day"] for r in kept})
    if any(r["intensity_kg_per_mwh"] == "" and (float(r["charge_mw"]) > 1e-9 or float(r["discharge_mw"]) > 1e-9) for r in kept):
        raise SystemExit("a kept hour moves energy with no intensity: the file is not as built")
    # each kept day: kg discharged, kg charged, and the charge still stored at the day's end (session 15005)
    by_day = {}
    for r in kept:
        d = by_day.setdefault(r["local_day"], dict(month=r["local_month"], kd=0.0, kc=0.0, ch=0.0, dis=0.0))
        iv = float(r["intensity_kg_per_mwh"] or 0)
        ch, dis = float(r["charge_mw"]), float(r["discharge_mw"])
        d["kd"] += dis * iv
        d["kc"] += ch * iv
        d["ch"] += ch
        d["dis"] += dis
    kg_dis = kg_ch = kg_left = mwh_dis = mwh_ch = mwh_left = 0.0
    by_month = {}
    for d in by_day.values():
        stored = max(0.0, ETA * d["ch"] - d["dis"] / ETA)       # MWh in the battery at the day's end
        left = stored / ETA                                     # the grid MWh that charged it
        kl = d["kc"] * min(1.0, left / d["ch"]) if d["ch"] > 1e-9 else 0.0
        kg_dis += d["kd"]
        kg_ch += d["kc"]
        kg_left += kl
        mwh_dis += d["dis"]
        mwh_ch += d["ch"]
        mwh_left += left
        by_month[d["month"]] = by_month.get(d["month"], 0.0) + d["kd"] - d["kc"] + kl
    per_mw = (kg_dis - kg_ch + kg_left) / 1000
    print(f"days solved {len(days_all)}, kept {len(days_kept)}, left out {len(days_all) - len(days_kept)}")
    print(f"per MW: charged {mwh_ch:.4f} MWh at {kg_ch / mwh_ch:.2f} kg/MWh; discharged {mwh_dis:.4f} MWh at {kg_dis / mwh_dis:.2f} kg/MWh")
    print(f"per MW: {mwh_left:.4f} MWh charged and still stored at the days' ends, {kg_left / 1000:.4f} t, left out of the charge")
    print(f"t CO2 avoided per MW: {per_mw:.4f}")
    print(f"t CO2 avoided for {MW} MW (the page's row, scenario A at the defaults): {per_mw * MW:,.0f}")
    for mo, kg in sorted(by_month.items()):
        print(f"  {mo}: {kg / 1000:.4f} t per MW")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, CSV_NAME))
