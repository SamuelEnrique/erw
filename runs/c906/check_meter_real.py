"""Chain 906, Part B: check a meter run on the real ERCOT hub table without the erw package.

    python -I runs/c906/check_meter_real.py TABLE_CSV RUN_FOLDER

Reads TABLE_CSV (warehouse/output/ercot_all_hub_prices_history.csv, read-only) in chunks, keeps the real-time
price of the hub the run used, and recomputes the run's figures from its own meter rows
(inputs_private_meter.csv in RUN_FOLDER). Prints each figure beside the run's, and the table's span from
2026-06-01 on. Writes nothing.

The comment header is skipped by count, not by pandas' comment=, which cuts a row holding '#'.
"""

import csv
import sys

import pandas as pd

table_csv, run_folder = sys.argv[1], sys.argv[2]

with open(table_csv, encoding="utf-8") as f:
    skip = 0
    for line in f:
        if not line.startswith("#"):
            break
        skip += 1

meter = pd.read_csv(f"{run_folder}/inputs_private_meter.csv")
meter["start"] = pd.to_datetime(meter["ts_utc"], utc=True)
first, last = meter["start"].min(), meter["start"].max() + pd.Timedelta(hours=1)

prices, span_rows, span_first, span_last = [], 0, None, None
dup_keys = 0
for chunk in pd.read_csv(table_csv, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value", "market", "year"],
                         dtype={"value": "float64", "year": "Int64"}, chunksize=500_000):
    recent = chunk[chunk["ts_utc"] >= "2026-06-01"]
    if len(recent):
        span_rows += len(recent)
        lo, hi = recent["ts_utc"].min(), recent["ts_utc"].max()
        span_first = lo if span_first is None or lo < span_first else span_first
        span_last = hi if span_last is None or hi > span_last else span_last
    keep = chunk[(chunk["entity"] == "ercot:HB_HUBAVG") & (chunk["variable"] == "spp_rtm")]
    if len(keep):
        prices.append(keep)

p = pd.concat(prices, ignore_index=True)
p["ts"] = pd.to_datetime(p["ts_utc"], utc=True)
dup_keys = int(p.duplicated(["ts"]).sum())
w = p[(p["ts"] >= first) & (p["ts"] < last)].copy()
w["hour"] = w["ts"].dt.floor("h")
by_hour = w.groupby("hour")["value"].agg(["mean", "count"])

m = meter.set_index("start")["value"]
joined = pd.DataFrame({"mwh": m, "price": by_hour["mean"], "n": by_hour["count"]})
priced = joined[joined["n"] == 4]
energy = priced["mwh"].sum()
at_hub = (priced["mwh"] * priced["price"]).sum()
hub_mean = priced["price"].mean()
even = energy * hub_mean

mine = {
    "intervals": float(len(joined)),
    "priced": float(len(priced)),
    "energy_mwh": energy,
    "at_hub_usd": at_hub,
    "meter_usd_per_mwh": at_hub / energy,
    "hub_mean_usd_per_mwh": hub_mean,
    "spread_evenly_usd": even,
    "at_hub_less_even_usd": at_hub - even,
}
theirs = {r["key"]: float(r["value"]) for r in csv.DictReader(open(f"{run_folder}/meter_figures.csv", encoding="utf-8"))}

print(f"table rows from 2026-06-01: {span_rows}, first {span_first}, last {span_last}")
print(f"HB_HUBAVG spp_rtm rows in the whole table: {len(p)}, repeated timestamps: {dup_keys}")
print(f"price rows in the meter's window: {len(w)} (hours with four prices: {int((by_hour['count'] == 4).sum())})")
worst = 0.0
for k, v in mine.items():
    t = theirs.get(k)
    diff = abs(v - t) if t is not None else float("nan")
    worst = max(worst, diff) if t is not None else worst
    print(f"{k}: check {v:.10g} run {t if t is None else f'{t:.10g}'} difference {diff:.3g}")
print(f"largest difference: {worst:.3g}")
sys.exit(0 if worst < 1e-9 else 1)
