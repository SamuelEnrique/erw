"""Chain 910 (session 23168): from ercot_all_hub_prices_history alone, the day-ahead hours of a year (Central prevailing time) in which one
hub's price less another's is above a margin.

    <python> runs/c910/hand_168.py <ercot_all_hub_prices_history.csv> <hub a, e.g. HB_HOUSTON> <hub b> <year> <margin>
"""
import csv
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

path, a, b, year, margin = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
tz = ZoneInfo("America/Chicago")
p = {a: {}, b: {}}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        h = r["entity"].split(":")[1]
        if h in p and r["variable"] == "spp_dam" and r["ts_utc"][:4] in (year, str(int(year) + 1)):
            t = datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=ZoneInfo("UTC"))
            if str(t.astimezone(tz).year) == year:
                p[h].setdefault(r["ts_utc"], float(r["value"]))
both = sorted(set(p[a]) & set(p[b]))
gaps = [p[a][k] - p[b][k] for k in both]
print(a, b, year, "paired", len(both), "above margin", sum(g > margin for g in gaps), "above zero", sum(g > 0 for g in gaps),
      "mean gap", round(sum(gaps) / len(gaps), 6), "max", max(gaps))
