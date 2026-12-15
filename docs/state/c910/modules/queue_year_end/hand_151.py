"""Chain 910 (session 23151): from lbnl_interconnection_queue alone, one region's active requests whose types name battery storage, and
their MW: a type's own MW where the file gives each type its MW, the whole capacity where it gives a hybrid's MW under one type only.

    <python> runs/c910/hand_151.py <lbnl_interconnection_queue.csv> <region>
"""
import csv
import sys


def battery(t):
    return "batter" in t.lower() or "storage" in t.lower()


path, region = sys.argv[1], sys.argv[2]
n = mw = 0.0
vint = set()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["region"] != region or r["status"] != "active":
            continue
        types = [(r[f"type_{k}"], r[f"mw_{k}"]) for k in (1, 2, 3) if r[f"type_{k}"] not in ("", "nan")]
        if not any(battery(t) for t, _ in types):
            continue
        given = [(t, float(m)) for t, m in types if m not in ("", "nan")]
        n += 1
        vint.add(r["vintage"])
        mw += float(r["capacity_mw"] or 0) if (len(types) > 1 and len(given) < len(types)) else sum(m for t, m in given if battery(t))
print(region, "active battery requests", int(n), "MW", round(mw, 3), "vintage", sorted(vint))
