"""Chain 910 (session 23132): a grid's CO2 over a year from EIA-930's hourly estimates (eia930_all_emissions), csv alone.
For each variable: the hours held and the sum, on the UTC clock and on the grid's local standard time (hours offset given).

    <python> runs/c910/hand_132.py <eia930_all_emissions.csv> <entity, e.g. eia930:ERCO> <year> <offset hours, e.g. -6>
"""
import csv
import datetime as dt
import sys

path, ent, year, off = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
utc, loc = {}, {}
seen = set()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != ent:
            continue
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ")
        if abs(t.year - year) > 1:
            continue
        key = (r["variable"], t)
        if key in seen:
            print("duplicate", key)
            continue
        seen.add(key)
        v = float(r["value"])
        if t.year == year:
            s, c = utc.get(r["variable"], (0.0, 0))
            utc[r["variable"]] = (s + v, c + 1)
        if (t + dt.timedelta(hours=off)).year == year:
            s, c = loc.get(r["variable"], (0.0, 0))
            loc[r["variable"]] = (s + v, c + 1)
hours = (dt.datetime(year + 1, 1, 1) - dt.datetime(year, 1, 1)).days * 24
print(ent, year, "hours in the year", hours)
for name, d in (("utc", utc), (f"local UTC{off:+d}", loc)):
    for var in sorted(d):
        s, c = d[var]
        print(f"{name}\t{var}\thours {c}\tsum_t {s:.4f}\tmillion_t {s / 1e6:.6f}")
