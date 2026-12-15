"""Chain 900, part E (session 21025): large_load_waits by publisher, interval and size class, by the summary's rules
(warehouse/derived/large_load_wait_summary.py): requests, measured, lower bounds; the median of the shorter ends and
the median of the longer ends of the measured ranges, in months of 30.4375 days, only where five or more are measured.
No request is named. No request is made.
    python runs/c900/waits_by_size.py [table.csv]
"""
import sys

import pandas as pd

MONTH = 30.4375


def read(p):
    n = 0
    with open(p, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return pd.read_csv(p, skiprows=n, low_memory=False)  # header lines by count, never comment='#'


path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/large_load_waits.csv"
d = read(path)
d = d[d.interval == "request to energized"]
print(f"{path}: request to energized, by publisher and size class (the table's size_class, megawatts as last written)")
print(f"{'publisher':45s} {'size class':22s} {'requests':>8s} {'measured':>8s} {'lower':>6s}  median months (at least to at most)")
for (pub, sc), g in d.groupby(["entity_group", "size_class"], dropna=False):
    m = g[g.label == "measured"]
    lo = g.label.astype(str).str.startswith("lower").sum()
    med = (f"{m.days_at_least.median() / MONTH:.2f} to {m.days_at_most.median() / MONTH:.2f}"
           if len(m) >= 5 else "(fewer than five measured: no median)")
    print(f"{pub[:45]:45s} {str(sc)[:22]:22s} {g.request_id.nunique():8d} {len(m):8d} {lo:6d}  {med}")
