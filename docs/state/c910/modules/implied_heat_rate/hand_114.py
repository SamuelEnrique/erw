"""Chain 910 (session 23114): an ERCOT hub's implied heat rate against Henry Hub, with the csv module alone.

    <python> runs/c910/hand_114.py <ercot_all_hub_prices_history.csv> <eia_fuel_spot_prices.csv> <node> <first YYYY-MM-DD> <end YYYY-MM-DD, excluded>
"""
import csv
import sys
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

hubs, spot, node, a, b = sys.argv[1:6]
a, b = date.fromisoformat(a), date.fromisoformat(b)
tz = ZoneInfo("America/Chicago")
days, seen = {}, set()
with open(hubs, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:" + node or r["variable"] != "spp_dam" or r["ts_utc"] in seen:
            continue
        seen.add(r["ts_utc"])
        d = datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(tz).date()
        if a <= d < b:
            days.setdefault(d, []).append(float(r["value"]))
gas = {}
with open(spot, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "eia:henry_hub" and r["variable"] == "spot_price":
            gas.setdefault(date.fromisoformat(r["ts_utc"][:10]), float(r["value"]))
hr, dam = [], []
for d in sorted(days):
    c = [x for x in gas if d - timedelta(days=4) <= x <= d]
    m = sum(days[d]) / len(days[d])
    hr.append((m / gas[max(c)], d))
    dam.append(m)
g = [v for x, v in gas.items() if a <= x < b]
print(node, a, b, "days", len(hr), "mean_hr", round(sum(v for v, _ in hr) / len(hr), 6), "dam", round(sum(dam) / len(dam), 6), "gas_days", len(g),
      "gas_mean", round(sum(g) / len(g), 6), "ratio", round(sum(dam) / len(dam) / (sum(g) / len(g)), 6), "high", max(hr), "low", min(hr),
      "hours_per_day", sorted({len(v) for v in days.values()}))
