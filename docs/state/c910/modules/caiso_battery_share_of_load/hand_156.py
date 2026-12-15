"""Chain 910 (session 23156): from caiso_fuel_supply and caiso_area_load_hourly alone, each day of a span's battery output over CAISO's system
load in one hour of California's wall clock (Pacific prevailing time), the mean of the daily shares and the ratio of the sums.

    <python> runs/c910/hand_156.py <caiso_fuel_supply.csv> <caiso_area_load_hourly.csv> <first day> <last day> <hour beginning, 0-23>
"""
import csv
import datetime as dt
import sys
from zoneinfo import ZoneInfo

fuel, load, first, last, h = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
tz = ZoneInfo("America/Los_Angeles")
want = {}
d = dt.date.fromisoformat(first)
while d <= dt.date.fromisoformat(last):
    t = dt.datetime(d.year, d.month, d.day, h, tzinfo=tz).astimezone(dt.timezone.utc)
    want[t.strftime("%Y-%m-%dT%H:%M:%SZ")] = d
    d += dt.timedelta(days=1)
b, ld = {}, {}
with open(fuel, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "caiso:ISO" and r["variable"] == "batteries_mw" and r["ts_utc"] in want:
            b[r["ts_utc"]] = float(r["value"])
with open(load, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "caiso:system" and r["variable"] == "load" and r["ts_utc"] in want:
            ld[r["ts_utc"]] = float(r["value"])
both = [t for t in want if t in b and t in ld]
shares = [b[t] / ld[t] * 100 for t in both]
print(first, last, "hour", h, "days", len(want), "both held", len(both), "mean share", round(sum(shares) / len(shares), 6),
      "ratio", round(sum(b[t] for t in both) / sum(ld[t] for t in both) * 100, 6), "battery mean", round(sum(b[t] for t in both) / len(both), 4),
      "load mean", round(sum(ld[t] for t in both) / len(both), 4))
