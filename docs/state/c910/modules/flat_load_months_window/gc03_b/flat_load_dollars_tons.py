"""Reproduces the card's numbers from its CSV (ERW Research, flat_load_dollars_tons). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_flat_load_dollars_tons.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d = d[d["measure"].isin(["price", "co2", "co2_marginal"])]
mw = float(d["mw"].iloc[0])
usd, t, tm = {}, {}, {}
for g, x in d.groupby("grid"):
    p, c, m = x[x["measure"] == "price"], x[x["measure"] == "co2"], x[x["measure"] == "co2_marginal"]
    h = int((p if len(p) else c if len(c) else m)["hours"].sum())
    k = g.lower()
    if len(p):
        usd[g] = mw * p["sum"].astype(float).sum()
        print("%s_usd=%.2f" % (k, usd[g]))
        print("%s_usd_mwh=%.4f" % (k, p["sum"].astype(float).sum() / h))
    if len(c):
        t[g] = mw * c["sum"].astype(float).sum() / 1000
        print("%s_t=%.3f" % (k, t[g]))
        print("%s_kg_mwh=%.4f" % (k, c["sum"].astype(float).sum() / h))
    if len(m):
        tm[g] = mw * m["sum"].astype(float).sum() / 1000
        print("%s_t_marginal=%.3f" % (k, tm[g]))
        print("%s_kg_mwh_marginal=%.4f" % (k, m["sum"].astype(float).sum() / h))
        if len(c):
            print("%s_marginal_over_average=%.4f" % (k, m["sum"].astype(float).sum() / c["sum"].astype(float).sum()))
print("hours=%d" % h)
print("mwh=%.3f" % (mw * h))
if len(usd) > 1:
    print("usd_apart=%.2f" % (max(usd.values()) - min(usd.values())))
if len(t) > 1:
    print("t_apart=%.3f" % (max(t.values()) - min(t.values())))
if len(tm) > 1:
    print("t_apart_marginal=%.3f" % (max(tm.values()) - min(tm.values())))
if "window_start" in d.columns:      # a load that runs only in a daily window: its two clock hours, on the grid's standard time
    a, b = int(d["window_start"].iloc[0]), int(d["window_end"].iloc[0])
    print("window_start=%d" % a)
    print("window_end=%d" % b)
    print("window_hours_a_day=%d" % ((b - a) % 24))
if "ranked" in d.columns and (d["ranked"] == "yes").any():      # by month: each grid's months ranked on their own; of two level, the earlier
    r = d[d["ranked"] == "yes"].sort_values("month")
    print("months_ranked=%d" % r["month"].nunique())
    print("months_not_ranked=%d" % (d["month"].nunique() - r["month"].nunique()))
    for (g, measure), x in r.groupby(["grid", "measure"]):
        key = {"price": "usd", "co2": "t", "co2_marginal": "t_marginal"}[measure]
        s = x["sum"].astype(float)
        for word, i in (("top", s.idxmax()), ("low", s.idxmin())):
            k = "%s_%s_%s_month" % (g.lower(), key, word)
            print("%s=%s" % (k, x.loc[i, "month"]))
            print(("%s_value=%.2f" if measure == "price" else "%s_value=%.3f") % (k, mw * s[i] * (1.0 if measure == "price" else 0.001)))
            print("%s_hours=%d" % (k, x.loc[i, "hours"]))
            print("%s_per_mwh=%.4f" % (k, s[i] / x.loc[i, "hours"]))
