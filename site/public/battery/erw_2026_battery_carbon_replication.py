#!/usr/bin/env python3
"""ERW, What a battery earns (/cost-of-power/battery): the CO2 row of the default case, rebuilt from
erw_2026_battery_carbon.csv. The Python mirror of erw_2026_battery_carbon_replication.do, step for step. Standard
library only.

    python erw_2026_battery_carbon_replication.py [erw_2026_battery_carbon.csv]

The default case: ERCOT, a 4-hour battery, perfect foresight, round trip 86 percent, one cycle a day, 100 MW. For each
hour, energy discharged times the grid's carbon intensity in that hour, less energy charged times the intensity of the
hour it charged; days marked day_left_out (the battery moves energy in an hour with no intensity) are left out whole.
Average rate, not marginal. Method: docs/methods/battery_carbon.md (chain 820, session 15001).
"""

import csv
import os
import sys

CSV_NAME = "erw_2026_battery_carbon.csv"
HEADER_LINES = 12            # the do-file: varnames(13) rowrange(14)
MW = 100


def main(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().splitlines()[HEADER_LINES:]
    rows = list(csv.DictReader(lines))
    kept = [r for r in rows if r["day_left_out"] == "0"]
    days_all = sorted({r["local_day"] for r in rows})
    days_kept = sorted({r["local_day"] for r in kept})
    if any(r["intensity_kg_per_mwh"] == "" and (float(r["charge_mw"]) > 1e-9 or float(r["discharge_mw"]) > 1e-9) for r in kept):
        raise SystemExit("a kept hour moves energy with no intensity: the file is not as built")
    kg_dis = sum(float(r["discharge_mw"]) * float(r["intensity_kg_per_mwh"] or 0) for r in kept)
    kg_ch = sum(float(r["charge_mw"]) * float(r["intensity_kg_per_mwh"] or 0) for r in kept)
    mwh_dis = sum(float(r["discharge_mw"]) for r in kept)
    mwh_ch = sum(float(r["charge_mw"]) for r in kept)
    per_mw = (kg_dis - kg_ch) / 1000
    print(f"days solved {len(days_all)}, kept {len(days_kept)}, left out {len(days_all) - len(days_kept)}")
    print(f"per MW: charged {mwh_ch:.4f} MWh at {kg_ch / mwh_ch:.2f} kg/MWh; discharged {mwh_dis:.4f} MWh at {kg_dis / mwh_dis:.2f} kg/MWh")
    print(f"t CO2 avoided per MW: {per_mw:.4f}")
    print(f"t CO2 avoided for {MW} MW (the page's row, scenario A at the defaults): {per_mw * MW:,.0f}")
    by_month = {}
    for r in kept:
        m = by_month.setdefault(r["local_month"], [0.0, 0.0])
        iv = float(r["intensity_kg_per_mwh"] or 0)
        m[0] += float(r["discharge_mw"]) * iv
        m[1] += float(r["charge_mw"]) * iv
    for mo, (d, c) in sorted(by_month.items()):
        print(f"  {mo}: {(d - c) / 1000:.4f} t per MW")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, CSV_NAME))
