"""Reproduces the card's numbers from its CSV (ERW Research, flat_load_dollars_tons). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_flat_load_dollars_tons.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d = d[d["measure"].isin(["price", "co2"])]
mw = float(d["mw"].iloc[0])
usd, t = {}, {}
for g, x in d.groupby("grid"):
    p, c = x[x["measure"] == "price"], x[x["measure"] == "co2"]
    h = int((p if len(p) else c)["hours"].sum())
    k = g.lower()
    if len(p):
        usd[g] = mw * p["sum"].astype(float).sum()
        print("%s_usd=%.2f" % (k, usd[g]))
        print("%s_usd_mwh=%.4f" % (k, p["sum"].astype(float).sum() / h))
    if len(c):
        t[g] = mw * c["sum"].astype(float).sum() / 1000
        print("%s_t=%.3f" % (k, t[g]))
        print("%s_kg_mwh=%.4f" % (k, c["sum"].astype(float).sum() / h))
print("hours=%d" % h)
print("mwh=%.3f" % (mw * h))
if len(usd) > 1:
    print("usd_apart=%.2f" % (max(usd.values()) - min(usd.values())))
if len(t) > 1:
    print("t_apart=%.3f" % (max(t.values()) - min(t.values())))
