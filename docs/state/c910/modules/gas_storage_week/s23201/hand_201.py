"""Chain 910 (session 23201): from eia_gas_storage_weekly alone, a series' report weeks dated in a month, the week before the first, and the
change from that week to the last.

    <python> runs/c910/hand_201.py <eia_gas_storage_weekly.csv> <entity> <YYYY-MM>
"""
import sys

import pandas as pd

path, ent, key = sys.argv[1], sys.argv[2], sys.argv[3]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"])
d = d[(d["entity"] == ent) & (d["variable"] == "working_gas")].assign(day=lambda x: x["ts_utc"].str[:10]).drop_duplicates("day").sort_values("day")
inside = d[d["day"].str[:7] == key]
before = d[d["day"] < key].iloc[-1]
print(ent, key, "weeks", list(inside["day"]), "week before", before["day"], before["value"], "last", inside["value"].iloc[-1],
      "change", round(inside["value"].iloc[-1] - before["value"], 3), "last week's own", round(inside["value"].iloc[-1] - inside["value"].iloc[-2], 3))
