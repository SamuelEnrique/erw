"""Chain 910 (session 23101): a flat 250 MW load in SPP over 2025 (UTC hours), its day-ahead dollars at the plain mean of SPP's North and
South hubs, and the hours of 2025 that hold SWPP's hourly CO2 rate, with the csv module alone (no pandas, no code of the answer). As the
answer: iso_hub_prices_history first, iso_dam_hub_prices only for an hour the history lacks; whole hours only; an hour both hubs hold.

    <python> runs/c910/handcheck_spp_flat.py <tables folder>
"""
import csv
import os
import sys

HUBS = ("SPPNORTH_HUB", "SPPSOUTH_HUB")
prices = {h: {} for h in HUBS}
for table in ("iso_hub_prices_history", "iso_dam_hub_prices"):      # the history first: an hour already held is kept
    with open(os.path.join(sys.argv[1], table + ".csv"), encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            t = r["ts_utc"]
            if r["market"] != "spp_dam" or r["node"] not in HUBS or not ("2025-01-01" <= t < "2026-01-01") or not t.endswith(":00:00Z"):
                continue
            prices[r["node"]].setdefault(t, float(r["value"]))
both = sorted(set(prices[HUBS[0]]) & set(prices[HUBS[1]]))
usd = sum((prices[HUBS[0]][t] + prices[HUBS[1]][t]) / 2 for t in both) * 250
print(f"hours both hubs hold in 2025: {len(both)}; dollars of a flat 250 MW load: {usd:,.2f}")
rate = set()
with open(os.path.join(sys.argv[1], "carbon_intensity_hourly.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "eia930:SWPP" and r["variable"] == "intensity_demand" and r["value"] != "" and "2025-01-01" <= r["ts_utc"] < "2026-01-01":
            rate.add(r["ts_utc"])
print(f"hours of 2025 holding SWPP's intensity_demand: {len(rate)}; with a price too: {len(rate & set(both))}")
