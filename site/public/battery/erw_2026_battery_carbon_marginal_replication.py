#!/usr/bin/env python3
"""ERW, What a battery earns (/cost-of-power/battery): both CO2 rows of the default case, at the grid's average rate and
at EPA AVERT's marginal rate, rebuilt from erw_2026_battery_carbon_marginal.csv. The Python mirror of
erw_2026_battery_carbon_marginal_replication.do, step for step. Standard library only.

    python erw_2026_battery_carbon_marginal_replication.py [erw_2026_battery_carbon_marginal.csv]

The default case: ERCOT, a 4-hour battery, perfect foresight, round trip 86 percent, one cycle a day, 100 MW. The same
hours twice, once with each rate: for each hour, energy discharged times the rate, less energy charged times the rate;
days marked day_left_out (an hour of the day that moves energy has no average rate) are left out of both. Each day, the
charge still stored at its end is left out of the charge, at the day's average charging rate (the model's next day
starts empty, so that energy was never used). The average rate is EIA's (carbon_intensity_hourly); the marginal rate is
EPA AVERT's for the hour of day and month, 2023 fleet (epa_avert_marginal_co2_hourly). Method: docs/methods/
battery_carbon.md, section 7 (chain 840, session 15802).
"""

import csv
import os
import sys

CSV_NAME = "erw_2026_battery_carbon_marginal.csv"
HEADER_LINES = 13            # the do-file: varnames(14) rowrange(15)
MW = 100
ETA = 0.86 ** 0.5           # the model's efficiency each way: the round trip's square root


def tons(kept, col):
    by_day = {}
    for r in kept:
        d = by_day.setdefault(r["local_day"], dict(kd=0.0, kc=0.0, ch=0.0, dis=0.0))
        iv = float(r[col] or 0)
        ch, dis = float(r["charge_mw"]), float(r["discharge_mw"])
        d["kd"] += dis * iv
        d["kc"] += ch * iv
        d["ch"] += ch
        d["dis"] += dis
    kg_dis = kg_ch = kg_left = mwh_dis = mwh_ch = 0.0
    for d in by_day.values():
        left = max(0.0, ETA * d["ch"] - d["dis"] / ETA) / ETA
        kg_left += d["kc"] * min(1.0, left / d["ch"]) if d["ch"] > 1e-9 else 0.0
        kg_dis += d["kd"]
        kg_ch += d["kc"]
        mwh_dis += d["dis"]
        mwh_ch += d["ch"]
    return dict(per_mw=(kg_dis - kg_ch + kg_left) / 1000, rate_ch=kg_ch / mwh_ch, rate_dis=kg_dis / mwh_dis, mwh_ch=mwh_ch, mwh_dis=mwh_dis)


def main(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().splitlines()[HEADER_LINES:]
    rows = list(csv.DictReader(lines))
    kept = [r for r in rows if r["day_left_out"] == "0"]
    for col in ("average_kg_per_mwh", "marginal_kg_per_mwh"):
        if any(r[col] == "" and (float(r["charge_mw"]) > 1e-9 or float(r["discharge_mw"]) > 1e-9) for r in kept):
            raise SystemExit(f"a kept hour moves energy with no {col}: the file is not as built")
    days_all = sorted({r["local_day"] for r in rows})
    days_kept = sorted({r["local_day"] for r in kept})
    print(f"days solved {len(days_all)}, kept {len(days_kept)}, left out {len(days_all) - len(days_kept)}")
    for col, words in (("average_kg_per_mwh", "at the grid's average rate in each hour (EIA)"),
                       ("marginal_kg_per_mwh", "at EPA AVERT's marginal rate for the hour of day and month (2023 fleet)")):
        t = tons(kept, col)
        print(f"{words}:")
        print(f"  per MW: charged {t['mwh_ch']:.4f} MWh at {t['rate_ch']:.2f} kg/MWh; discharged {t['mwh_dis']:.4f} MWh at {t['rate_dis']:.2f} kg/MWh")
        print(f"  t CO2 avoided per MW: {t['per_mw']:.4f}; for {MW} MW: {t['per_mw'] * MW:,.0f} (negative: added)")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, CSV_NAME))
