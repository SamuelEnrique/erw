"""Chain 940 (session 26023): each row's period (x_period, a date) against its form and filing date: a 10-Q's a quarter's
end at most 60 days before, a 10-K's 31 December at most 100 days before, an 8-K's or 6-K's at most 7 days before. Lists
the others with their reader. Reads the table; writes nothing.
    python -I runs/c940/period_check.py TABLE_DIR > runs/c940/probe_ns/period_check.out
"""
import csv, datetime as dt, os, sys
from collections import Counter
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
odd = Counter()
n = 0
for r in rows:
    p, f, d = r["x_period"], r["x_form"], dt.date.fromisoformat(r["event_date"])
    if p[:2] != "20" or len(p) != 10:
        continue
    pd = dt.date.fromisoformat(p)
    lag = (d - pd).days
    if f == "10-Q":
        ok = pd.month in (3, 6, 9) and pd.day in (30, 31) and 0 < lag <= 60
    elif f == "10-K":
        ok = pd.month == 12 and pd.day == 31 and 0 < lag <= 100
    elif f in ("8-K", "6-K"):
        ok = 0 <= lag <= 7
    else:
        ok = True
    if not ok:
        n += 1
        odd[(f, r["x_reader"][:30])] += 1
        print(f"P{n} {r['event_id'][5:]} {r['x_slug']} {f} filed={r['event_date']} period={p} lag={lag} reader={r['x_reader'][:40]}")
print("checked:", sum(1 for r in rows if r["x_period"][:2] == "20" and len(r["x_period"]) == 10), "odd:", n, dict(odd))
