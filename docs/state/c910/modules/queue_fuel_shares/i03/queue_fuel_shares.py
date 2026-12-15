"""Reproduces the card's numbers from its CSV (ERW Research, queue_fuel_shares). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_queue_fuel_shares.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
for g in d["grid"].drop_duplicates():
    k = g.lower()
    every = d[(d["grid"] == g) & (d["counted_as"] == "all")]
    print("%s_all_projects=%d" % (k, len(every)))
    print("%s_all_mw=%.3f" % (k, every["mw"].sum()))
    print("%s_all_hybrids=%d" % (k, every["hybrid"].sum()))
    for f in d.loc[(d["grid"] == g) & (d["counted_as"] != "all"), "counted_as"].drop_duplicates():
        part = d[(d["grid"] == g) & (d["counted_as"] == f)]
        print("%s_%s_projects=%d" % (k, f, len(part)))
        print("%s_%s_mw=%.3f" % (k, f, part["mw"].sum()))
        print("%s_%s_mw_share_pct=%.6f" % (k, f, part["mw"].sum() / every["mw"].sum() * 100))
        print("%s_%s_projects_share_pct=%.6f" % (k, f, len(part) / len(every) * 100))
        print("%s_%s_hybrids=%d" % (k, f, part["hybrid"].sum()))
        print("%s_%s_unsplit=%d" % (k, f, part["unsplit"].sum()))
        single = part.loc[part["hybrid"] == 0, "mw"].sum()
        print("%s_%s_single_mw=%.3f" % (k, f, single))
        print("%s_%s_single_mw_share_pct=%.6f" % (k, f, single / every["mw"].sum() * 100))
