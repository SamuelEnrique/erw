"""Reproduces the card's numbers from its CSV (ERW Research, caiso_curtailment_hours). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_caiso_curtailment_hours.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)      # one row for each clock hour (Pacific standard time) with a curtailment above zero
thr = float(d["threshold_mwh"].iloc[0])
c = d[d["mwh"] >= thr] if int(d["at_least"].iloc[0]) else d[d["mwh"] > thr]      # the hours counted
hours_in = int(d["hours_in_period"].iloc[0])
print("hours=%d" % len(c))
print("mwh=%.3f" % c["mwh"].sum())
print("share_hours_pct=%.6f" % (len(c) / hours_in * 100))
print("hours_in_period=%d" % hours_in)
print("threshold_mwh=%.6f" % thr)
print("hours_any=%d" % len(d))
print("mwh_all=%.3f" % d["mwh"].sum())
print("share_mwh_pct=%.6f" % (c["mwh"].sum() / d["mwh"].sum() * 100))
print("hours_over_1_mwh=%d" % (d["mwh"] > 1).sum())
print("hours_at_most_001_mwh=%d" % (d["mwh"] <= 0.01).sum())
print("local_mwh=%.3f" % c["local_mwh"].sum())
print("system_mwh=%.3f" % c["system_mwh"].sum())
print("unspecified_mwh=%.3f" % c["unspecified_mwh"].sum())
print("top_hour_mwh=%.6f" % d["mwh"].max())
if "solar_mwh" in d.columns and "wind_mwh" in d.columns:
    print("solar_mwh=%.3f" % c["solar_mwh"].sum())
    print("wind_mwh=%.3f" % c["wind_mwh"].sum())
