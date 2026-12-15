"""Chain 910 (session 23165): from lbnl_interconnection_queue alone, the requests of one region with one queue year whose types name a fuel,
by status: count and MW (the fuel's own MW where the file splits a hybrid's types, the whole project's where it does not).

    <python> runs/c910/hand_165.py <lbnl_interconnection_queue.csv> <region> <year> <type word, e.g. Solar>
"""
import csv
import sys

path, region, year, word = sys.argv[1:5]
out, undated = {}, 0
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["region"] != region:
            continue
        types = [(r[f"type_{k}"], r[f"mw_{k}"]) for k in (1, 2, 3) if r[f"type_{k}"]]
        if not any(word.lower() in t.lower() for t, _ in types):
            continue
        y = r["q_year"].replace(".0", "")
        if y != year:
            undated += int(not y and r["q_date"][:4] == year)
            continue
        split = all(m for _, m in types)
        mw = sum(float(m) for t, m in types if word.lower() in t.lower()) if split else float(r["capacity_mw"] or 0)
        c, s = out.get(r["status"], (0, 0.0))
        out[r["status"]] = (c + 1, s + mw)
for k in sorted(out):
    print(region, year, word, k, out[k][0], round(out[k][1], 3))
print("all", sum(c for c, _ in out.values()), round(sum(s for _, s in out.values()), 3), "dated in the year without q_year", undated)
