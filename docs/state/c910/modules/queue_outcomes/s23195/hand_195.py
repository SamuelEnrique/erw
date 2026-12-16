"""Chain 910 (session 23195): from lbnl_interconnection_queue alone, the wind MW (types Wind and Offshore Wind; a hybrid's wind part, or its whole
MW when the file gives it under one type) of a region that entered the queue in a year, by status.

    <python> runs/c910/hand_195.py <lbnl_interconnection_queue.csv> <region> <year>
"""
import sys

import pandas as pd

path, region, year = sys.argv[1], sys.argv[2], int(sys.argv[3])
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype=str, keep_default_na=False)
d = d[(d["region"] == region) & (pd.to_numeric(d["q_year"], errors="coerce") == year)]
WIND = ("Wind", "Offshore Wind")
mw = {}
count = {}
for _, r in d.iterrows():
    parts = [(r[f"type_{k}"].strip(), r[f"mw_{k}"].strip()) for k in (1, 2, 3)]
    types = [t for t, _ in parts if t and t.lower() != "nan"]
    if not any(t in WIND for t in types):
        continue
    split = [(t, float(m)) for t, m in parts if t and t.lower() != "nan" and m not in ("", "nan")]
    whole = len(types) > 1 and len(split) < len(types)
    v = float(r["capacity_mw"] or 0) if whole else sum(m for t, m in split if t in WIND)
    s = r["status"].strip() or "unknown"
    mw[s] = mw.get(s, 0.0) + v
    count[s] = count.get(s, 0) + 1
total = sum(mw.values())
for s in sorted(mw):
    print(s, "projects", count[s], "mw", round(mw[s], 3), "pct of MW", round(100 * mw[s] / total, 3))
print("entered", sum(count.values()), "projects", round(total, 3), "MW")
