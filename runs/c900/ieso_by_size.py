"""Chain 900, part E (session 21032): Ontario (Canada), the internal table ieso_load_waits.csv by size class (the size
the list prints, "N MW"; the same bounds as large_load_waits: under 20, 20 to under 100, 100 to under 300, 300 and over)
and stage: proposals, measured, lower bounds; medians of the shorter and longer ends of the measured ranges in years,
five measured or more. No request; no proposal named.
    python runs/c900/ieso_by_size.py
"""
import re

import pandas as pd

f = "warehouse/output/analysis_internal/ieso_load_waits.csv"
n = sum(1 for line in open(f, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(f, skiprows=n)


def mw(s):
    m = re.match(r"^\s*([\d,.]+)\s*MW\s*$", str(s), re.I)
    return float(m.group(1).replace(",", "")) if m else None


def cls(v):
    if v is None:
        return "size not a plain MW figure"
    for name, lo, hi in (("under 20 MW", 0, 20), ("20 to under 100 MW", 20, 100), ("100 to under 300 MW", 100, 300), ("300 MW and over", 300, 1e12)):
        if lo <= v < hi:
            return name
    return "size not a plain MW figure"


d["cls"] = d.x_size.map(mw).map(cls)
print(f"{'stage':24s} {'size class':28s} {'props':>5s} {'meas':>5s} {'lower':>5s}  median years (at least to at most)")
for (st, c), g in d.groupby(["stage", "cls"]):
    m = g[g.label == "measured"]
    lo = (g.label == "lower bound").sum()
    med = f"{m.at_least_years.median():.2f} to {m.at_most_years.median():.2f}" if len(m) >= 5 else "(fewer than five)"
    print(f"{st:24s} {c:28s} {g.request_id.nunique():5d} {len(m):5d} {lo:5d}  {med}")
print("sizes not read as a plain MW figure:", sorted(set(d.x_size[d.cls == 'size not a plain MW figure'].astype(str)))[:12])
