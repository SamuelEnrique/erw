"""Chain 910 (session 23155): from eia860m_operating_generators alone, the nameplate MW of the generators of EIA's technologies named whose
operating year is the year named, summed by state, the largest first.

    <python> runs/c910/hand_155.py <eia860m_operating_generators.csv> <year> <top n> "<EIA technology>" ["<EIA technology>" ...]
"""
import csv
import sys

path, year, k, techs = sys.argv[1], sys.argv[2], int(sys.argv[3]), set(sys.argv[4:])
by, n = {}, 0
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["technology"] in techs and r["operating_year"].split(".")[0] == year:
            n += 1
            s = r["state"].strip()
            if s:
                by[s] = by.get(s, 0.0) + float(r["nameplate_mw"])
rank = sorted(by.items(), key=lambda x: (-x[1], x[0]))
print(year, sorted(techs), "generators", n, "US MW", round(sum(by.values()), 3), "states", len(by))
for s, mw in rank[:k]:
    print(" ", s, round(mw, 3))
