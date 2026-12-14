"""Reproduces the card's numbers from its CSV (ERW Research, queue_outcomes). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_queue_outcomes.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype=str)
d["mw"] = d["mw"].astype(float)
op = d[d["status"] == "operating"]      # Berkeley Lab's "operational"
wd = d[d["status"] == "withdrawn"]
left = pd.concat([op, wd])      # a request that has left the queue
still = d[d["status"].isin(["active", "suspended", "unknown"])]      # in neither share
print("left=%d" % len(left))
print("operating=%d" % len(op))
print("withdrawn=%d" % len(wd))
print("operating_share_pct=%.6f" % (len(op) / len(left) * 100))
print("withdrawn_share_pct=%.6f" % (len(wd) / len(left) * 100))
print("left_mw=%.3f" % left["mw"].sum())
print("operating_mw=%.3f" % op["mw"].sum())
print("withdrawn_mw=%.3f" % wd["mw"].sum())
if left["mw"].sum() > 0:
    print("operating_mw_share_pct=%.6f" % (op["mw"].sum() / left["mw"].sum() * 100))
    print("withdrawn_mw_share_pct=%.6f" % (wd["mw"].sum() / left["mw"].sum() * 100))
print("entered=%d" % len(d))
print("operating_of_entered_pct=%.6f" % (len(op) / len(d) * 100))
print("withdrawn_of_entered_pct=%.6f" % (len(wd) / len(d) * 100))
print("still_of_entered_pct=%.6f" % (len(still) / len(d) * 100))
print("entered_mw=%.3f" % d["mw"].sum())
if d["mw"].sum() > 0:
    print("operating_mw_of_entered_pct=%.6f" % (op["mw"].sum() / d["mw"].sum() * 100))
    print("withdrawn_mw_of_entered_pct=%.6f" % (wd["mw"].sum() / d["mw"].sum() * 100))
    print("still_mw_of_entered_pct=%.6f" % (still["mw"].sum() / d["mw"].sum() * 100))
print("active=%d" % (d["status"] == "active").sum())
print("suspended=%d" % (d["status"] == "suspended").sum())
print("unknown=%d" % (d["status"] == "unknown").sum())
print("still_mw=%.3f" % still["mw"].sum())
print("hybrids=%d" % left["hybrid"].astype(int).sum())
print("unsplit=%d" % left["unsplit"].astype(int).sum())
print("negative=%d" % (left["mw"] < 0).sum())
