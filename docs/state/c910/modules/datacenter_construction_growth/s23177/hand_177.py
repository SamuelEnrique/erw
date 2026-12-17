"""Chain 910 (session 23177): from census_c30_construction_monthly alone, private data center construction put in place in two months and the
percent between them.

    <python> runs/c910/hand_177.py <census_c30_construction_monthly.csv> <later YYYY-MM> <earlier YYYY-MM>
"""
import sys

import pandas as pd

path, later, earlier = sys.argv[1], sys.argv[2], sys.argv[3]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype=str)
d = d[(d["entity"] == "census_c30:private:data_center") & (d["variable"] == "value_put_in_place")]
v = {t[:7]: float(x) for t, x in zip(d["ts_utc"], d["value"])}
print("latest held", max(v))
print(later, v[later], earlier, v[earlier], "pct", round((v[later] - v[earlier]) / v[earlier] * 100, 4))
