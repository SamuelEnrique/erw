"""Reproduces the card's numbers from its CSV (ERW Research, ercot_hub_price). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_ercot_hub_price.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
da = d.loc[d["market"] == "day-ahead", "usd_mwh"]
rt = d.loc[d["market"] == "real-time", "usd_mwh"]
print("dam_hours=%d" % len(da))
print("rtm_intervals=%d" % len(rt))
print("dam_mean_usd=%.3f" % da.mean())
print("rtm_mean_usd=%.3f" % rt.mean())
print("gap_usd=%.3f" % (da.mean() - rt.mean()))
print("rtm_max_usd=%.3f" % rt.max())
print("dam_max_usd=%.3f" % da.max())
print("rtm_negative_intervals=%d" % (rt < 0).sum())
r = d[d["market"] == "real-time"].assign(h=lambda x: x["interval_start_utc"].str[:13])
print("rtm_hours_any_negative=%d" % r.loc[r["usd_mwh"] < 0, "h"].nunique())
print("rtm_hours_mean_negative=%d" % (r.groupby("h")["usd_mwh"].mean() < 0).sum())
print("dam_hours_negative=%d" % (da < 0).sum())
if "threshold_usd" in d.columns and d["threshold_usd"].notna().any():
    x = float(d["threshold_usd"].dropna().iloc[0])
    print("rtm_intervals_above=%d" % (rt > x).sum())
    print("rtm_hours_any_above=%d" % r.loc[r["usd_mwh"] > x, "h"].nunique())
    print("rtm_hours_mean_above=%d" % (r.groupby("h")["usd_mwh"].mean() > x).sum())
    print("dam_hours_above=%d" % (da > x).sum())
