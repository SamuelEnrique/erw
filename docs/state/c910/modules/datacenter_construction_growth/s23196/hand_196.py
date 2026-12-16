"""Chain 910 (session 23196): from census_c30_construction_monthly alone, private data center construction put in place (not seasonally
adjusted) summed over a span of months and over the same months of an earlier year.

    <python> runs/c910/hand_196.py <census_c30_construction_monthly.csv> <first YYYY-MM> <last YYYY-MM> <years back>
"""
import sys

import pandas as pd

path, first, last, k = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"])
d = d[(d["entity"] == "census_c30:private:data_center") & (d["variable"] == "value_put_in_place")].copy()
d["m"] = d["ts_utc"].str[:7]
later = d[(d["m"] >= first) & (d["m"] <= last)]
a0, a1 = f"{int(first[:4]) - k}{first[4:]}", f"{int(last[:4]) - k}{last[4:]}"
earlier = d[(d["m"] >= a0) & (d["m"] <= a1)]
b, a = later["value"].sum(), earlier["value"].sum()
print("later", first, last, len(later), "months", b, "earlier", a0, a1, len(earlier), "months", a, "change", b - a, "pct", round((b - a) / a * 100, 4))
