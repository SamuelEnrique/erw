"""Chain 910 (session 23147): a flat load at one ERCOT hub over a UTC calendar year: the hours holding a day-ahead price (and, if asked,
ERCOT's EIA-930 CO2 rate), their day-ahead bill, the same hours at the mean of their four real-time intervals, and the tons; csv alone.

    <python> runs/c910/hand_147.py <ercot_all_hub_prices_history.csv> <carbon_intensity_hourly.csv> <HB_...> <year> <MW> <co2: yes|no>
"""
import csv
import sys

prices, ci, node, year, mw, co2 = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), sys.argv[6] == "yes"
dam, rt = {}, {}
with open(prices, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["node"] != node or not r["ts_utc"].startswith(year):
            continue
        if r["market"] == "ercot_dam" and r["ts_utc"].endswith(":00:00Z"):
            dam[r["ts_utc"]] = float(r["value"])
        elif r["market"] == "ercot_rtm":
            rt.setdefault(r["ts_utc"][:13] + ":00:00Z", []).append(float(r["value"]))
rate = {}
if co2:
    with open(ci, encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["entity"] == "eia930:ERCO" and r["variable"] == "intensity_demand" and r["value"] != "" and r["ts_utc"].startswith(year):
                rate[r["ts_utc"]] = float(r["value"])
hours = sorted(h for h in dam if (h in rate or not co2))
full = [h for h in hours if len(rt.get(h, [])) == 4]
da = mw * sum(dam[h] for h in hours)
rtb = mw * sum(sum(rt[h]) / 4 for h in full)
print(node, year, "hours", len(hours), "with four real-time intervals", len(full), "day-ahead USD", round(da, 2), "real-time USD", round(rtb, 2),
      "real-time less day-ahead", round(rtb - da, 2), "t CO2", round(mw * sum(rate[h] for h in hours) / 1000, 3) if co2 else "")
