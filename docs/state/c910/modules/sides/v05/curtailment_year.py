"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_year, side by side). Python 3, pandas.

The CSV holds every side's rows, its first column naming the side. For each side this file writes that side's rows,
without the side column, to a temporary CSV with no header lines, runs the answer's own Python text (ONE_SIDE, below)
on it in a Python process of its own, and prints each number with the side's prefix. It then prints sides_apart: the
largest less the smallest of mwh across the sides.
"""
import csv
import io
import os
import subprocess
import sys
import tempfile

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_curtailment_year.csv"
SIDES = [('SPP', 'spp'), ('CAISO', 'caiso')]      # the side as the CSV names it, and the prefix of its numbers
KEY = "mwh"
ONE_SIDE = r'''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_curtailment_year.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
a = d[d["role"] == "year"]
b = d[d["role"] == "year_before"]
print("mwh=%.3f" % a["mwh"].sum())
print("months=%d" % a["month"].nunique())
if len(b):
    print("mwh_year_before=%.3f" % b["mwh"].sum())
m = a.groupby("month")["mwh"].sum()
print("top_month_mwh=%.3f" % m.max())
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
