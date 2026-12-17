"""Chain 910 (session 23153): from the two csv files alone, an ERCOT hub's day-ahead daily mean (Central prevailing days with every hour held)
and Henry Hub's spot price of the same date, over a year: the Pearson correlation of the levels and of their changes between successive pairs.

    <python> runs/c910/hand_153.py <ercot_all_hub_prices_history.csv> <eia_fuel_spot_prices.csv> <HB_...> <year>
"""
import csv
import datetime as dt
import sys
from zoneinfo import ZoneInfo

hubs, spots, node, year = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
tz = ZoneInfo("America/Chicago")
days = {}
seen = set()
with open(hubs, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:" + node or r["variable"] != "spp_dam" or r["ts_utc"] in seen:
            continue
        seen.add(r["ts_utc"])
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(tz)
        if str(t.year) == year:
            days.setdefault(t.date(), []).append(float(r["value"]))
gas = {}
with open(spots, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "eia:henry_hub" and r["variable"] == "spot_price" and r["ts_utc"].startswith(year):
            gas[dt.date.fromisoformat(r["ts_utc"][:10])] = float(r["value"])


def whole(d):
    a = dt.datetime(d.year, d.month, d.day, tzinfo=tz)
    b = a + dt.timedelta(days=1)
    return round((b.astimezone(dt.timezone.utc) - a.astimezone(dt.timezone.utc)).total_seconds() / 3600)


pairs = [(sum(days[d]) / len(days[d]), gas[d]) for d in sorted(gas) if d in days and len(days[d]) == whole(d) and gas[d] > 0]


def corr(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5


p, g = [a for a, _ in pairs], [b for _, b in pairs]
print(node, year, "pairs", len(pairs), "corr_levels", round(corr(p, g), 6),
      "corr_changes", round(corr([b - a for a, b in zip(p, p[1:])], [b - a for a, b in zip(g, g[1:])]), 6))
