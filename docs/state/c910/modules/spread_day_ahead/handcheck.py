"""Chain 910 (session 23064): the mean daily gap between the dearest and the cheapest day-ahead hours at ERCOT's four trading hubs over 2025,
counted with the csv module alone. Each hour's price is the day-ahead settlement point price (ercot_all_hub_prices_history, market ercot_dam);
the day is ERCOT's own (America/Chicago); a day counts only when every hub holds at least 23 of its hours; the day's gap is the mean of its k
dearest hours less the mean of its k cheapest; the hub's figure is the mean of the daily gaps. Usage: spread_64_handcheck.py <tables folder>"""
import csv
import datetime as dt
import os
import sys
from zoneinfo import ZoneInfo

folder = sys.argv[1]
HUBS = {"ercot:HB_NORTH": "North", "ercot:HB_HOUSTON": "Houston", "ercot:HB_SOUTH": "South", "ercot:HB_WEST": "West"}
CT = ZoneInfo("America/Chicago")
day = {}
with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] in HUBS and r["market"] == "ercot_dam" and r["year"] in ("2024", "2025", "2026"):
            t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(CT)
            if t.year == 2025:
                day.setdefault(t.strftime("%Y-%m-%d"), {}).setdefault(HUBS[r["entity"]], {})[r["ts_utc"]] = float(r["value"])
days = [d for d, v in day.items() if all(len(v.get(h, {})) >= 23 for h in HUBS.values())]
print(f"days of 2025 counted: {len(days)} of {len(day)} held")
for k in (1, 4):
    out = []
    for hub in HUBS.values():
        gaps = []
        for d in days:
            p = sorted(day[d][hub].values())
            gaps.append(sum(p[-k:]) / k - sum(p[:k]) / k)
        out.append(f"{hub} {sum(gaps) / len(gaps):.4f}")
    print(f"k={k}: " + "; ".join(out))
