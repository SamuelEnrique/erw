"""Chain 910 (session 23136): Berkeley Lab's queue (lbnl_interconnection_queue), one region's requests of a queue year naming a type, with
their status and MW (the type's own MW where the file splits it, else capacity_mw); csv alone.

    <python> runs/c910/hand_136.py <lbnl_interconnection_queue.csv> <region> <year> <type, e.g. Gas>
"""
import csv
import sys

path, region, year, typ = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
by = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["region"] != region:
            continue
        qy = r.get("q_year", "").strip()
        if not qy or str(int(float(qy))) != year:
            continue
        types = [r.get(f"type_{k}", "").strip() for k in (1, 2, 3)]
        if typ not in types:
            continue
        split = [(r.get(f"type_{k}", "").strip(), r.get(f"mw_{k}", "").strip()) for k in (1, 2, 3)]
        named = [t for t in types if t and t.lower() != "nan"]
        own = [float(m) for t, m in split if t == typ and m not in ("", "nan")]
        whole = len([m for t, m in split if t and t.lower() != "nan" and m not in ("", "nan")]) < len(named)
        mw = float(r["capacity_mw"] or 0) if whole else sum(own)
        print(r["q_id"], r["name"], r["status"], named, "capacity_mw", r["capacity_mw"], "read MW", mw)
        s, c = by.get(r["status"], (0.0, 0))
        by[r["status"]] = (s + mw, c + 1)
for k, (s, c) in sorted(by.items()):
    print(k, c, f"{s:.3f}")
