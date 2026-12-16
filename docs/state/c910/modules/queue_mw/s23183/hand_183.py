"""Chain 910 (session 23183): from lbnl_interconnection_queue alone, a region's requests of one status naming a fuel among their types, and
their MW (the fuel's own MW where the file splits a hybrid's MW by type, the whole capacity where it does not).

    <python> runs/c910/hand_183.py <lbnl_interconnection_queue.csv> <region> <status> <word> [<word> ...]
"""
import sys

import pandas as pd

path, region, status, words = sys.argv[1], sys.argv[2], sys.argv[3], [w.lower() for w in sys.argv[4:]]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype=str)
d = d[(d["region"] == region) & (d["status"] == status)]
n, mw = 0, 0.0
for _, r in d.iterrows():
    types = [(str(r[f"type_{k}"]), r[f"mw_{k}"]) for k in (1, 2, 3) if str(r[f"type_{k}"]) not in ("", "nan")]
    hit = [(t, m) for t, m in types if any(w in t.lower() for w in words)]
    if not hit:
        continue
    n += 1
    split = all(str(m) not in ("", "nan") for _, m in types)
    mw += sum(float(m) for _, m in hit) if split and len(types) > 0 else float(r["capacity_mw"] or 0)
print(region, status, words, "requests", n, "MW", round(mw, 3))
