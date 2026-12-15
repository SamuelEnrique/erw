"""Chain 910 (session 23093): a flat load's day-ahead dollars in ERCOT over a UTC calendar year, counted with the csv module alone (no
pandas, no code of the answer): HB_HUBAVG's ercot_dam rows of the yearly history, one value an hour (the first row of an hour kept, whole
hours only), the hours of the year held, their plain mean, and that mean times the MW and the hours.

    <python> runs/c910/handcheck_dc_ercot_dollars.py <folder of the tables> <year> <MW>
"""
import csv
import os
import sys

folder, year, mw = sys.argv[1], sys.argv[2], float(sys.argv[3])
seen = {}
with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["market"] != "ercot_dam" or r["node"] != "HB_HUBAVG" or r["value"] == "":
            continue
        t = r["ts_utc"]
        if t.startswith(year + "-") and t.endswith(":00:00Z") and t not in seen:
            seen[t] = float(r["value"])
total = sum(seen.values())
print(f"ERCOT HB_HUBAVG day-ahead {year}: {len(seen)} hours held, mean USD {total / len(seen):.4f} per MWh")
print(f"a flat {mw:g} MW load: {mw * len(seen):,.0f} MWh, USD {mw * total:,.2f}")
