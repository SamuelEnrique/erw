"""Chain 910 (session 23143): an ERCOT hub's mean price over a month, optionally in a daily window of clock hours (hour starts on Central
prevailing time), and ERCOT's average CO2 rate (EIA-930, carbon_intensity_hourly, eia930:ERCO intensity_demand) over the same day-ahead
hours; csv and zoneinfo alone.

    <python> runs/c910/hand_143.py <ercot_all_hub_prices_history.csv> <carbon_intensity_hourly.csv> <HB_...> <YYYY-MM> <first hour> <last hour>
"""
import csv
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

prices, ci, node, ym, h0, h1 = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
CT = ZoneInfo("America/Chicago")


def utc(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


dam, rtm = {}, []
with open(prices, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["node"] != node:
            continue
        t = utc(r["ts_utc"])
        lt = t.astimezone(CT)
        if lt.strftime("%Y-%m") != ym or not h0 <= lt.hour <= h1:
            continue
        if r["variable"] == "spp_dam":
            dam[t] = float(r["value"])
        elif r["variable"] == "spp_rtm":
            rtm.append(float(r["value"]))
rate = {}
with open(ci, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "eia930:ERCO" and r["variable"] == "intensity_demand" and r["value"] != "":
            t = utc(r["ts_utc"])
            if t in dam:
                rate[t] = float(r["value"])
print(node, ym, f"hours {h0} to {h1} Central", "dam hours", len(dam), "dam mean", round(sum(dam.values()) / len(dam), 4),
      "rtm intervals", len(rtm), "rtm mean", round(sum(rtm) / len(rtm), 4))
print("co2 hours held", len(rate), "of", len(dam), "mean kg/MWh", round(sum(rate.values()) / len(rate), 4))
