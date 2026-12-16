"""Chain 910 (session 23141): an ERCOT hub's days of a year whose swing within the day (highest price less lowest, Central operating day)
passed a level, day-ahead and real-time, on days with 99 percent of their intervals held; csv and zoneinfo alone.

    <python> runs/c910/hand_141.py <ercot_all_hub_prices_history.csv> <HB_...> <year> <level USD>
"""
import csv
import sys
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

path, node, year, lvl = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
CT = ZoneInfo("America/Chicago")
days = {}
variables = set()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["node"] != node:
            continue
        ts = datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        d = ts.astimezone(CT).date()
        if d.year != year:
            continue
        variables.add(r["variable"])
        days.setdefault((r["variable"], d), []).append(float(r["value"]))
print("variables", sorted(variables))


def hours(d):
    a = datetime(d.year, d.month, d.day, tzinfo=CT)
    b = a + timedelta(days=1)
    b = datetime(b.year, b.month, b.day, tzinfo=CT)
    return (b.astimezone(timezone.utc) - a.astimezone(timezone.utc)).total_seconds() / 3600


for v in sorted(variables):
    per = 1 if "dam" in v else 4
    held = {d: max(x) - min(x) for (vv, d), x in days.items() if vv == v and len(x) >= 0.99 * hours(d) * per}
    past = [d for d, s in held.items() if s > lvl]
    w = max(held, key=lambda d: (round(held[d], 6), -d.toordinal()))
    print(v, "days held", len(held), "days past", len(past), "widest", w, round(held[w], 4), "mean", round(sum(held.values()) / len(held), 4))
