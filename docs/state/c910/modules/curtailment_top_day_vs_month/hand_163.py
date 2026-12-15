"""Chain 910 (session 23163): from caiso_curtailment_daily alone, the day of a year with the most wind and solar curtailed and its month's
daily average (every day of the month, solar and wind summed).

    <python> runs/c910/hand_163.py <caiso_curtailment_daily.csv> <year>
"""
import csv
import sys

path, year = sys.argv[1], sys.argv[2]
day = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] in ("curtailed_solar_mwh", "curtailed_wind_mwh") and r["ts_utc"][:4] == year:
            k = r["ts_utc"][:10]
            day.setdefault(k, {})[r["variable"]] = float(r["value"])
tot = {k: sum(v.values()) for k, v in day.items() if len(v) == 2}
top = max(sorted(tot), key=lambda k: tot[k])
month = [v for k, v in tot.items() if k[:7] == top[:7]]
print(year, "days", len(tot), "top", top, round(tot[top], 3), "month days", len(month), "month mean", round(sum(month) / len(month), 6),
      "ratio", round(tot[top] / (sum(month) / len(month)), 6), "year mean", round(sum(tot.values()) / len(tot), 6))
