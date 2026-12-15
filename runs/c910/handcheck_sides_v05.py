"""Chain 910, builder 4 (session 23014): hand check of the side-by-side card for the thirty's v05, by another route.

    python runs/c910/handcheck_sides_v05.py

"How many MWh of wind and solar did SPP curtail in 2025, against CAISO?" The card asks curtailment_year once a grid.
Here, with the csv module only and no code of the answer or the engine: the monthly curtailment table
(iso_curtailment_monthly), the rows of spp:SPP and caiso:ISO whose variable is curtailed_solar_mwh or
curtailed_wind_mwh and whose month is in 2025 (and in 2024, for the year before), summed as decimals; the months of 2025
are counted, since a year is answered only when all twelve are held. Printed beside the card's numbers
(docs/state/c910/modules/sides/v05_card.json). Exit 1 when a figure does not match.
"""
import csv
import json
import os
import sys
from decimal import Decimal

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
TABLE = "C:/Users/lossa/Documents/erw/runs/c910/in/iso_curtailment_monthly.csv"
GRIDS = {"spp": "spp:SPP", "caiso": "caiso:ISO"}
FUELS = {"curtailed_solar_mwh": "solar", "curtailed_wind_mwh": "wind"}

with open(os.path.join(WT, "docs", "state", "c910", "modules", "sides", "v05_card.json"), encoding="utf-8") as f:
    card = json.load(f)
want = {v: k for k, v in GRIDS.items()}
cell = {}
with open(TABLE, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    i_e, i_v, i_t, i_x = head.index("entity"), head.index("variable"), head.index("ts_utc"), head.index("value")
    for r in rows:
        if r[i_e] in want and r[i_v] in FUELS and r[i_t][:4] in ("2024", "2025"):
            k = (want[r[i_e]], FUELS[r[i_v]], r[i_t][:7])
            assert k not in cell, k      # one row a grid, fuel and month
            cell[k] = Decimal(r[i_x])
ok = True
total = {}
for side in GRIDS:
    months = sorted({m for (s, fuel, m) in cell if s == side and m[:4] == "2025"})
    both = [m for m in months if (side, "solar", m) in cell and (side, "wind", m) in cell]
    got = {"months": len(both), "solar_mwh": sum(v for (s, fuel, m), v in cell.items() if s == side and fuel == "solar" and m[:4] == "2025"),
           "wind_mwh": sum(v for (s, fuel, m), v in cell.items() if s == side and fuel == "wind" and m[:4] == "2025"),
           "mwh_year_before": sum(v for (s, fuel, m), v in cell.items() if s == side and m[:4] == "2024")}
    got["mwh"] = got["solar_mwh"] + got["wind_mwh"]
    total[side] = got["mwh"]
    print(f"{side} ({GRIDS[side]}), 2025:")
    for k in ("months", "mwh", "solar_mwh", "wind_mwh", "mwh_year_before"):
        c = card["numbers"][f"{side}_{k}"]
        same = abs(float(got[k]) - c) < 0.0006
        ok = ok and same
        print(f"   {k}: by hand {got[k]} | card {c} | {'match' if same else 'DIFFER'}")
apart = max(total.values()) - min(total.values())
same = abs(float(apart) - card["numbers"]["sides_apart"]) < 0.0006
ok = ok and same
print(f"largest less smallest: by hand {apart} MWh ({max(total, key=total.get)} less {min(total, key=total.get)}) | card sides_apart "
      f"{card['numbers']['sides_apart']} MWh | {'match' if same else 'DIFFER'}")
print("the card's sentence:", card["subtitle"])
print("the card's paragraph begins:", card["why"].split("\n\n")[0])
print("RESULT:", "every figure matches" if ok else "A FIGURE DIFFERS")
sys.exit(0 if ok else 1)
