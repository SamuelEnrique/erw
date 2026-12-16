"""Chain 910 (session 23184): from carbon_intensity_hourly alone, a grid's mean CO2 rate over a UTC year in each window of the day, the hours
of the day read on its standard time (UTC offset given).

    <python> runs/c910/hand_184.py <carbon_intensity_hourly.csv> <entity> <variable> <year> <utc offset> <start-end> [<start-end> ...]
"""
import sys

import pandas as pd

path, ent, var, year, off = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str)
d = d[(d["entity"] == ent) & (d["variable"] == var) & (d["ts_utc"].str[:4] == year)].drop_duplicates("ts_utc")
d["v"] = d["value"].astype(float)
d["hod"] = (d["ts_utc"].str[11:13].astype(int) + off) % 24
print("hours", len(d), "mean", round(d["v"].mean(), 4))
for span in sys.argv[6:]:
    a, b = (int(x) for x in span.split("-"))
    hours = list(range(a, b)) if a < b else list(range(a, 24)) + list(range(0, b))
    w = d[d["hod"].isin(hours)]
    print(span, "hours of the day", hours, "hours", len(w), "mean", round(w["v"].mean(), 4))
