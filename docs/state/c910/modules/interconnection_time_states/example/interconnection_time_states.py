"""Reproduces the card's numbers from its CSV (ERW Research, interconnection_time_states). Python 3, pandas.

Each row is a completed project with its months from interconnection request to operation and its place (a state's code,
or a county of the one state read; empty when the file gives none). The columns mode, asked, top_n, order and floor say
what was asked: the places are ranked by their median months, in the order asked, among those with at least `floor`
projects; a place named is given its median, quartiles and its rank, the longest first.
"""
import re
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_interconnection_time_states.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype=str)
d["months"] = d["months"].astype(float)
d["mw"] = pd.to_numeric(d["mw"], errors="coerce")
mode, order = d["mode"].iloc[0], d["order"].iloc[0]
floor, k = int(d["floor"].iloc[0]), int(d["top_n"].iloc[0])
asked = [a for a in d["asked"].iloc[0].split(";") if a]
print("projects=%d" % len(d))
print("mw=%.6f" % d["mw"].sum())
print("all_median_months=%.6f" % d["months"].median())
print("floor=%d" % floor)
print("top_n=%d" % k)
none = d[d["place"] == ""]
print("no_place_projects=%d" % len(none))
for grid, x in sorted(none.groupby("grid")):
    print("no_place_%s_projects=%d" % (grid.lower(), len(x)))
g = d[d["place"] != ""].groupby("place").agg(median=("months", "median"), projects=("months", "size"), mw=("mw", "sum")).reset_index()
under = g[g["projects"] < floor].sort_values("place")
ranked = g[g["projects"] >= floor].copy()
ranked["key"] = -ranked["median"] if order == "longest" else ranked["median"]
ranked = ranked.sort_values(["key", "place"]).reset_index(drop=True)      # in the order asked, a tie by the place's name
print("places=%d" % len(g))
print("places_ranked=%d" % len(ranked))
print("under_floor_places=%d" % len(under))
print("under_floor_projects=%d" % under["projects"].sum())
for i in range(len(ranked)):
    print("rank_%d_place=%s" % (i + 1, ranked["place"][i]))
    print("rank_%d_median_months=%.6f" % (i + 1, ranked["median"][i]))
    print("rank_%d_projects=%d" % (i + 1, ranked["projects"][i]))
    print("rank_%d_mw=%.6f" % (i + 1, ranked["mw"][i]))
if mode == "states":
    for p, c in zip(under["place"], under["projects"]):
        print("under_%s_projects=%d" % (re.sub(r"[^a-z0-9]+", "_", p.lower()).strip("_"), c))
med = {}
for a in asked:
    key = "county" if mode == "counties" else re.sub(r"[^a-z0-9]+", "_", a.lower()).strip("_")
    x = d[d["place"] == a]
    med[a] = x["months"].median()
    print("%s_projects=%d" % (key, len(x)))
    print("%s_median_months=%.6f" % (key, med[a]))
    print("%s_p25_months=%.6f" % (key, x["months"].quantile(0.25)))
    print("%s_p75_months=%.6f" % (key, x["months"].quantile(0.75)))
    print("%s_mw=%.6f" % (key, x["mw"].sum()))
    at = ranked.index[ranked["place"] == a]
    if len(at):
        print("%s_rank=%d" % (key, at[0] + 1))
if len(asked) > 1:
    print("longest_median_place=%s" % max(med, key=med.get))
    print("shortest_median_place=%s" % min(med, key=med.get))
    print("medians_apart_months=%.6f" % (max(med.values()) - min(med.values())))
