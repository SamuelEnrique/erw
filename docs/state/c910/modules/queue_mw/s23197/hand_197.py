"""Chain 910 (session 23197): from lbnl_interconnection_queue alone, a region's battery requests (a type naming "batter" or "storage") by queue
year, with their MW (the battery part of a hybrid, or its whole MW when the file gives it under one type) and status.

    <python> runs/c910/hand_197.py <lbnl_interconnection_queue.csv> <region> <first year> <last year>
"""
import sys

import pandas as pd

path, region, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype=str, keep_default_na=False)
d = d[d["region"] == region]
d["qy"] = pd.to_numeric(d["q_year"], errors="coerce")


def bat(t):
    return "batter" in t.lower() or "storage" in t.lower()


for y in range(y0, y1 + 1):
    n, mw, status = 0, 0.0, {}
    for _, r in d[d["qy"] == y].iterrows():
        parts = [(r[f"type_{k}"].strip(), r[f"mw_{k}"].strip()) for k in (1, 2, 3)]
        types = [t for t, _ in parts if t and t.lower() != "nan"]
        if not any(bat(t) for t in types):
            continue
        split = [(t, float(m)) for t, m in parts if t and t.lower() != "nan" and m not in ("", "nan")]
        whole = len(types) > 1 and len(split) < len(types)
        v = float(r["capacity_mw"] or 0) if whole else sum(m for t, m in split if bat(t))
        n, mw = n + 1, mw + v
        status[r["status"]] = status.get(r["status"], 0) + 1
    print(region, y, "battery requests", n, "mw", round(mw, 3), status)
