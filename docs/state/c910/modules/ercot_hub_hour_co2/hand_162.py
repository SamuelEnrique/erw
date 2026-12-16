"""Chain 910 (session 23162): from carbon_intensity_hourly alone, ERCOT's average CO2 rate (EIA-930, eia930:ERCO, intensity_demand, kg per
MWh) in one Central prevailing clock hour, the plain mean over the days of a span whose rate is held.

    <python> runs/c910/hand_162.py <carbon_intensity_hourly.csv> <first day> <last day> <hour beginning, Central, 0-23>
"""
import csv
import datetime as dt
import sys
from zoneinfo import ZoneInfo

path, first, last, h = sys.argv[1], dt.date.fromisoformat(sys.argv[2]), dt.date.fromisoformat(sys.argv[3]), int(sys.argv[4])
tz = ZoneInfo("America/Chicago")
want, d = {}, first
while d <= last:
    t = dt.datetime(d.year, d.month, d.day, h, tzinfo=tz).astimezone(dt.timezone.utc)
    want[t.strftime("%Y-%m-%dT%H:%M:%SZ")] = d
    d += dt.timedelta(days=1)
got = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "eia930:ERCO" and r["variable"] == "intensity_demand" and r["ts_utc"] in want and r["value"] != "":
            got[r["ts_utc"]] = float(r["value"])
print(first, last, "hour", h, "days", len(want), "held", len(got), "mean kg/MWh", round(sum(got.values()) / len(got), 6))
