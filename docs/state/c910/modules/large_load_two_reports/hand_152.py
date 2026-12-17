"""Chain 910 (session 23152): from ercot_large_load_status alone, every report's MW approved to energize, the report nearest 1 July of each
year named, and the later one's MW less the earlier's.

    <python> runs/c910/hand_152.py <ercot_large_load_status.csv> <year> <year>
"""
import csv
import datetime as dt
import sys

path, y1, y2 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mw = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] == "approved_to_energize_mw":
            mw[r["ts_utc"][:10]] = float(r["value"])
for d in sorted(mw):
    print(d, mw[d])
pick = []
for y in (y1, y2):
    aim = dt.date(y, 7, 1)
    near = sorted(mw, key=lambda d: (abs((dt.date.fromisoformat(d) - aim).days), d))
    print("nearest to 1 July", y, ":", near[0], (dt.date.fromisoformat(near[0]) - aim).days, "days; next", near[1])
    pick.append(near[0])
print("change", pick[0], "to", pick[1], mw[pick[1]] - mw[pick[0]])
