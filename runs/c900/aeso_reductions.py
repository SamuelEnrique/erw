"""Chain 900, part E (session 21030): Alberta (Canada) in large_load_waits, request to energized: the requests whose
megawatts as last written are below zero (a reduction of contracted demand; the connector classes them "megawatts not
a number", since its size classes start at zero) against the rest. Requests, measured, lower bounds; the medians of
the shorter and longer ends of the measured ranges in months of 30.4375 days, five measured or more. No request named.
    python runs/c900/aeso_reductions.py
"""
import pandas as pd

MONTH = 30.4375
f = "warehouse/output/large_load_waits.csv"
n = sum(1 for line in open(f, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(f, skiprows=n, low_memory=False)
a = d[d.entity_group.astype(str).str.startswith("Alberta") & (d.interval == "request to energized")].copy()
mw = pd.to_numeric(a.mw_last, errors="coerce")
a["part"] = "below zero (a reduction)"
a.loc[mw >= 0, "part"] = "zero or above"
a.loc[mw.isna(), "part"] = "no number"
for part, g in list(a.groupby("part")) + [("all", a)]:
    m = g[g.label == "measured"]
    lo = g.label.astype(str).str.startswith("lower").sum()
    med = f"{m.days_at_least.median() / MONTH:.2f} to {m.days_at_most.median() / MONTH:.2f}" if len(m) >= 5 else "(fewer than five)"
    print(f"{part:26s} requests {g.request_id.nunique():4d} measured {len(m):4d} lower bounds {lo:4d}  median months {med}")
