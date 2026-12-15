"""Chain 910 (session 23031): the hand check of q_grid_co2_rate by another route: the csv module, no pandas, no module code.

    <python> runs\\c910\\handcheck.py <year or "last12:YYYY-MM:YYYY-MM"> <path of carbon_intensity_hourly.csv>

Reads carbon_intensity_hourly row by row, keeps intensity_demand of ERCO, CISO and SWPP in the period (UTC),
the last row of an hour winning, and prints each grid's own hours and mean, then the mean over the hours ERCO and CISO both hold and
over the hours all three hold.
"""
import csv
import sys

IN = sys.argv[2]      # the path of carbon_intensity_hourly.csv
arg = sys.argv[1]
if arg.startswith("last12:"):
    _, first, last = arg.split(":")
    lo = first + "-01T00:00:00Z"
    y, m = int(last[:4]), int(last[5:7])
    hi = (f"{y + 1}-01" if m == 12 else f"{y}-{m + 1:02d}") + "-01T00:00:00Z"
else:
    lo, hi = f"{arg}-01-01T00:00:00Z", f"{int(arg) + 1}-01-01T00:00:00Z"
want = {"eia930:ERCO": "ERCOT", "eia930:CISO": "CAISO", "eia930:SWPP": "SPP"}
got = {g: {} for g in want.values()}
with open(IN, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    for r in rows:
        if r[e] in want and r[v] == "intensity_demand" and r[x] != "" and lo <= r[t] < hi:
            got[want[r[e]]][r[t]] = float(r[x])
print(f"period {lo} to {hi}")
for g, d in got.items():
    print(f"{g}: own hours {len(d)}, own mean {sum(d.values()) / max(len(d), 1):.4f}")
for grids in (("ERCOT", "CAISO"), ("ERCOT", "CAISO", "SPP")):
    joint = set(got[grids[0]])
    for g in grids[1:]:
        joint &= set(got[g])
    print(f"over the {len(joint)} hours {', '.join(grids)} all hold: " + "; ".join(f"{g} {sum(got[g][h] for h in joint) / max(len(joint), 1):.4f}" for g in grids))
