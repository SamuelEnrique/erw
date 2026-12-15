"""Reproduces the card's numbers from its CSV (ERW Research, grid_co2_rate). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_grid_co2_rate.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
hod = d[d["measure"] == "hour of the day"]      # a question asked by hour of the day: one row for each grid and hour of its local standard time
for g, x in hod.groupby("grid"):
    k = g.lower()
    hours, sums = [int(v) for v in x["hours"]], [float(v) for v in x["sum"]]
    print("%s_kg_mwh=%.4f" % (k, sum(sums) / sum(hours)))      # the plain mean of every hour counted
    means = {}
    for hr, c, s, ranked in zip(x["hour_of_day"], hours, sums, x["ranked"]):
        if c:
            m = round(s / c, 4)      # the hour of the day's mean, as printed to four decimals
            print("%s_h%02d_kg_mwh=%.4f" % (k, int(hr), m))
            if int(ranked):      # held on at least 95 percent of the period's days
                means[int(hr)] = m
    lo, hi = min(means, key=lambda v: (means[v], v)), max(means, key=lambda v: (means[v], -v))      # a tie goes to the earlier hour
    print("%s_hours_of_day_ranked=%d" % (k, len(means)))
    print("%s_cleanest_hour=%d" % (k, lo))
    print("%s_cleanest_kg_mwh=%.4f" % (k, means[lo]))
    print("%s_dirtiest_hour=%d" % (k, hi))
    print("%s_dirtiest_kg_mwh=%.4f" % (k, means[hi]))
    print("%s_cleanest_dirtiest_kg_apart=%.4f" % (k, means[hi] - means[lo]))
    if means[lo] > 0:
        print("%s_dirtiest_over_cleanest=%.4f" % (k, means[hi] / means[lo]))
if len(hod):
    print("grids=%d" % hod["grid"].nunique())
    print("hours=%d" % sum(int(v) for v in x["hours"]))      # the same hours for every grid compared
    print("hours_period=%d" % int(hod["hours_in_period"].iloc[0]))
    print("days_period=%d" % int(hod["days_in_period"].iloc[0]))
    sys.exit(0)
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
