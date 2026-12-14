"""Reproduces the card's numbers from its CSV (ERW Research, ercot_hub_price, side by side). Python 3, pandas.

The CSV holds every side's rows, its first column naming the side. For each side this file writes that side's rows,
without the side column, to a temporary CSV with no header lines, runs the answer's own Python text (ONE_SIDE, below)
on it in a Python process of its own, and prints each number with the side's prefix. It then prints sides_apart: the
largest less the smallest of rtm_hours_mean_negative across the sides.
"""
import csv
import io
import os
import subprocess
import sys
import tempfile

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_ercot_hub_price.csv"
SIDES = [('West', 'west'), ('North', 'north')]      # the side as the CSV names it, and the prefix of its numbers
KEY = "rtm_hours_mean_negative"
ONE_SIDE = r'''"""Reproduces the card's numbers from its CSV (ERW Research, ercot_hub_price). Python 3, pandas."""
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
'''

with open(path, encoding="utf-8", newline="") as f:
    text = f.read()
while text.startswith("#"):      # the header lines
    text = text.split("\n", 1)[1]
records = list(csv.reader(io.StringIO(text, newline="")))
columns, records = records[0], records[1:]
at = columns.index("side")
values = {}
with tempfile.TemporaryDirectory() as tmp:
    script = os.path.join(tmp, "one_side.py")
    with open(script, "w", encoding="utf-8", newline="\n") as f:
        f.write(ONE_SIDE)
    for side, prefix in SIDES:
        one = os.path.join(tmp, prefix + ".csv")
        with open(one, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(columns[:at] + columns[at + 1:])
            w.writerows(r[:at] + r[at + 1:] for r in records if r[at] == side)
        got = subprocess.run([sys.executable, script, one], capture_output=True, text=True)
        if got.returncode:
            sys.exit("side %s: %s" % (side, got.stderr.strip()[-400:]))
        for line in got.stdout.splitlines():
            k, _, v = line.partition("=")
            print(prefix + "_" + line)
            if k == KEY:
                values[side] = float(v)
if len(values) != len(SIDES):
    sys.exit(KEY + " was not printed for every side")
print("sides_apart=%.6f" % (max(values.values()) - min(values.values())))
