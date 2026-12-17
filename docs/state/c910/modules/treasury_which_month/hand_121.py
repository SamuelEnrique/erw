"""Chain 910 (session 23121): a Treasury yield's mean by month of a year, csv module alone.

    <python> runs/c910/hand_121.py <frb_treasury_yields.csv> <entity> <year>
"""
import csv
import sys

path, ent, year = sys.argv[1:4]
by = {}
seen = set()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        day = r["ts_utc"][:10]
        if r["entity"] == ent and r["variable"] == "yield" and day.startswith(year) and r["value"] != "" and day not in seen:
            seen.add(day)
            by.setdefault(day[:7], []).append(float(r["value"]))
means = {m: sum(v) / len(v) for m, v in by.items()}
for m in sorted(means):
    print(m, len(by[m]), f"{means[m]:.4f}")
lo, hi = min(means, key=means.get), max(means, key=means.get)
print("lowest", lo, f"{means[lo]:.4f}", "highest", hi, f"{means[hi]:.4f}", "months", len(means))
