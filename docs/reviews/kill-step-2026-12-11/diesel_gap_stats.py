"""Check the readers' fault on diesel: was the gap 'usually about 20 cents' for thirty years?"""
import csv
import statistics as st
import sys

rows = []
with open(sys.argv[1], encoding="utf-8") as f:
    lines = [l for l in f if not l.startswith("#")]
for r in csv.DictReader(lines):
    rows.append((r["week"], float(r["diesel_minus_gasoline_usd_gal"])))
print("weeks", len(rows), rows[0][0], rows[-1][0])


def span(a, b):
    v = [g for w, g in rows if a <= w[:4] <= b]
    return v


for a, b in (("1994", "2025"), ("1994", "2004"), ("2005", "2021"), ("2005", "2019"), ("2022", "2025"), ("2025", "2025")):
    v = span(a, b)
    q = st.quantiles(v, n=4)
    print(f"{a}-{b}: n={len(v)} median={st.median(v):.3f} mean={st.mean(v):.3f} q1={q[0]:.3f} q3={q[2]:.3f} below0={sum(g<0 for g in v)}")
