"""Chain 910 (session 23159): from eia860m_operating_generators alone, the battery nameplate MW summed by state, the largest first.

    <python> runs/c910/hand_159.py <eia860m_operating_generators.csv> <top n>
"""
import csv
import sys

path, k = sys.argv[1], int(sys.argv[2])
by, n = {}, 0
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["technology"] == "Batteries":
            n += 1
            by[r["state"]] = by.get(r["state"], 0.0) + float(r["nameplate_mw"])
rank = sorted(by.items(), key=lambda x: (-x[1], x[0]))
total = sum(by.values())
print("batteries", n, "states", len(by), "total MW", round(total, 3), "top share %", round(sum(mw for _, mw in rank[:k]) / total * 100, 6))
for s, mw in rank[:k]:
    print(" ", s, round(mw, 3))
