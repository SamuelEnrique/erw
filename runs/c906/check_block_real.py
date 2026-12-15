"""Chain 906, session 22114: check a large-load run's fixed block on the real hub table, apart from erw.private.

    python runs/c906/check_block_real.py OUTPUT_FOLDER RUN_FOLDER METER_CSV TERMS_CSV

Each interval's block figure made again from the meter file (local starts on America/Chicago, kW), the terms file
(the newest contract_price and contract_mw on or before the interval's start, each from 00:00 UTC of its date) and
OUTPUT_FOLDER/ercot_all_hub_prices_history.csv read in chunks with pandas (ercot:HB_HUBAVG, spp_rtm, the 15-minute
price of the interval's start), then the block's sums, compared with RUN_FOLDER/large_intervals.csv and
large_figures.csv. The meter and terms are made-up fixtures, so no figure is printed: only counts and the largest
differences. OUTPUT_FOLDER is read and nothing is written. Exit 0 when every difference is below 1e-6.
"""
import csv
import os
import sys

import pandas as pd

output, run, meter_csv, terms_csv = sys.argv[1:5]


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(line for line in f if not line.startswith("#"))]


meter = rows(meter_csv)
local = pd.to_datetime([r["start"] for r in meter]).tz_localize("America/Chicago")
utc = [t.tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ") for t in local]
energy = {u: float(r["kw"]) / 1000.0 * 0.25 for u, r in zip(utc, meter)}

terms = {}
for r in rows(terms_csv):
    terms.setdefault(r["term"], []).append((r["from"] + "T00:00:00Z", float(r["value"])))


def in_force(name, ts):
    held = [v for since, v in sorted(terms.get(name, [])) if since <= ts]
    return held[-1] if held else None


path = os.path.join(output, "ercot_all_hub_prices_history.csv")
with open(path, encoding="utf-8") as f:
    skip = 0
    for line in f:
        if not line.startswith("#"):
            break
        skip += 1
lo, hi = min(utc), max(utc)
price = {}
for part in pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str,
                        chunksize=500_000):
    hit = part[(part["entity"] == "ercot:HB_HUBAVG") & (part["variable"] == "spp_rtm")
               & (part["ts_utc"] >= lo) & (part["ts_utc"] <= hi)]
    for ts, v in zip(hit["ts_utc"], hit["value"]):
        price[ts] = float(v)

shown = {r["ts_utc"]: r for r in rows(os.path.join(run, "large_intervals.csv"))}
worst, made, empty_both = 0.0, 0, 0
on_block = bought = sold = block = e_b = hub_usd = 0.0
below = 0
for ts in utc:
    c, mw, p = in_force("contract_price", ts), in_force("contract_mw", ts), price.get(ts)
    r = shown[ts]
    if c is None or mw is None or p is None:
        assert r["on_block_usd"] == "", ts
        empty_both += 1
        continue
    e, b = energy[ts], mw * 0.25
    mine = b * c + (e - b) * p
    worst = max(worst, abs(mine - float(r["on_block_usd"])))
    made += 1
    on_block += mine
    hub_usd += e * p
    e_b += e
    block += b
    bought += max(0.0, e - b)
    sold += max(0.0, b - e)
    below += e < b
figs = {r["key"]: r["value"] for r in rows(os.path.join(run, "large_figures.csv"))}
sums = {"on_block_usd": on_block, "block_at_hub_usd": hub_usd, "block_energy_mwh": e_b, "block_contract_mwh": block,
        "block_bought_mwh": bought, "block_sold_mwh": sold, "block_less_hub_usd": on_block - hub_usd,
        "block_compared": float(made), "intervals_load_below_block": float(below)}
worst_sum = max(abs(v - float(figs[k])) / max(1.0, abs(v)) for k, v in sums.items())
print(f"block: {made} intervals made again, {empty_both} empty in both; largest difference {worst:.3g} USD an "
      f"interval; {len(sums)} sums, largest relative difference {worst_sum:.3g}")
sys.exit(0 if worst < 1e-6 and worst_sum < 1e-9 else 1)
