"""Reproduces the card's numbers from its CSV (ERW Research, grid_co2_rate). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_grid_co2_rate.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d = d[d["measure"].isin(["average", "marginal"])]
avg, mar = {}, {}
for g, x in d.groupby("grid"):
    a, m = x[x["measure"] == "average"], x[x["measure"] == "marginal"]
    h = int((a if len(a) else m)["hours"].sum())
    k = g.lower()
    if len(a):
        avg[g] = a["sum"].astype(float).sum() / h
        print("%s_kg_mwh=%.4f" % (k, avg[g]))
    if len(m):
        mar[g] = m["sum"].astype(float).sum() / h
        print("%s_kg_mwh_marginal=%.4f" % (k, mar[g]))
    if len(a) and len(m):
        print("%s_marginal_over_average=%.4f" % (k, m["sum"].astype(float).sum() / a["sum"].astype(float).sum()))
print("hours=%d" % h)
if len(avg) > 1:
    print("kg_apart=%.4f" % (round(max(avg.values()), 4) - round(min(avg.values()), 4)))
    print("highest_over_lowest=%.4f" % (round(max(avg.values()), 4) / round(min(avg.values()), 4)))
if len(mar) > 1:
    print("kg_apart_marginal=%.4f" % (round(max(mar.values()), 4) - round(min(mar.values()), 4)))
