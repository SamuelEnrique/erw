"""Chain 906: check a battery revenue run on the real tables against readers the run does not use.

    python runs/c906/check_revenue_real.py OUTPUT_FOLDER RUN_FOLDER

From OUTPUT_FOLDER (read only, in chunks with pandas, the headers skipped by count) for the run's own span:
- the point's and the hub's 15-minute real-time prices (ercot_rtm_node_prices): each interval's mean, only when all
  are held, and the net energy at it;
- Regulation Up's day-ahead clearing price of the hour (ercot_as_prices), at the MW the run's interval file says held;
- the hour's average rate (carbon_intensity_hourly, eia930:ERCO, intensity_demand);
- the marginal rate from the battery tab's own AVERT profile (warehouse/derived/battery_carbon_marginal.py, profile()).
Each is compared with the run's revenue_intervals.csv. Exit 0 when every largest difference is below 1e-9.
"""
import csv
import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import battery_carbon_marginal as bcm  # noqa: E402

output, run = sys.argv[1], sys.argv[2]
with open(os.path.join(run, "revenue_intervals.csv"), encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
with open(os.path.join(run, "run.json"), encoding="utf-8") as f:
    manifest = json.load(f)
node, hub = manifest["prices"]["node"], manifest["prices"]["hub"]
first, last = min(r["ts_utc"] for r in rows), max(r["ts_utc"] for r in rows)


def read(table, keep):
    path = os.path.join(output, f"{table}.csv")
    with open(path, encoding="utf-8") as f:
        skip = 0
        for line in f:
            if not line.startswith("#"):
                break
            skip += 1
    out = {}
    for part in pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str,
                            chunksize=400_000):
        hit = part[part["entity"].isin(keep) & (part["ts_utc"] >= first[:13]) & (part["ts_utc"] <= last)]
        for e, v, ts, x in zip(hit["entity"], hit["variable"], hit["ts_utc"], hit["value"]):
            out[(e, v, ts)] = float(x)
    return out


prices = read("ercot_rtm_node_prices", [node, hub])
mcpc = read("ercot_as_prices", ["ercot:REGUP"])
avg = read("carbon_intensity_hourly", ["eia930:ERCO"])
prof, lo, hi = bcm.profile(output, "avert:texas")
worst = {"node": 0.0, "at_node": 0.0, "hub": 0.0, "regup": 0.0, "average": 0.0, "marginal": 0.0}
counts = {"priced": 0, "regup": 0, "average": 0}
for r in rows:
    t = pd.Timestamp(r["ts_utc"])
    quarters = [(t + pd.Timedelta(minutes=15 * j)).strftime("%Y-%m-%dT%H:%M:%SZ") for j in range(1)]
    p_node = [prices.get((node, "spp_rtm", q)) for q in quarters]
    p_hub = [prices.get((hub, "spp_rtm", q)) for q in quarters]
    if None not in p_node and None not in p_hub:
        counts["priced"] += 1
        pn, ph = sum(p_node) / len(p_node), sum(p_hub) / len(p_hub)
        worst["node"] = max(worst["node"], abs(pn - float(r["node_usd_per_mwh"])))
        worst["hub"] = max(worst["hub"], abs(ph - float(r["hub_usd_per_mwh"])))
        worst["at_node"] = max(worst["at_node"], abs(pn * float(r["net_mwh"]) - float(r["at_node_usd"])))
    else:
        assert r["node_usd_per_mwh"] == "", r["ts_utc"]
    hour = r["ts_utc"][:13] + ":00:00Z"
    if float(r["regup_mw"]) > 0 and ("ercot:REGUP", "mcpc_dam", hour) in mcpc:
        counts["regup"] += 1
        worst["regup"] = max(worst["regup"], abs(mcpc[("ercot:REGUP", "mcpc_dam", hour)] - float(r["regup_mcpc"])))
    if ("eia930:ERCO", "intensity_demand", hour) in avg:
        counts["average"] += 1
        worst["average"] = max(worst["average"], abs(avg[("eia930:ERCO", "intensity_demand", hour)]
                                                     - float(r["average_kg_per_mwh"])))
    s = t + pd.Timedelta(hours=bcm.STANDARD_UTC["avert:texas"])
    worst["marginal"] = max(worst["marginal"], abs(prof[(s.month, s.hour)] - float(r["marginal_kg_per_mwh"])))
print(f"{len(rows)} intervals; priced {counts['priced']}, Regulation Up priced {counts['regup']}, average rate held "
      f"{counts['average']}; the battery tab's profile {len(prof)} cells, {lo} to {hi} hours a cell")
for k, v in worst.items():
    print(f"largest difference, {k}: {v:.3g}")
sys.exit(0 if max(worst.values()) < 1e-9 else 1)
