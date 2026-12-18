"""Chain 940 (session 26023): every field that changed between two builds of the table, row by row (diff_tables.py
compares the stage only). No request.
    python -I runs/c940/diff_all.py OLD_DIR NEW_DIR
"""
import csv, sys
def rd(t): return {r["event_id"]: r for r in csv.DictReader(l for l in open(t + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))}
a, b = rd(sys.argv[1]), rd(sys.argv[2])
n = 0
for k in a:
    if k in b and a[k] != b[k]:
        n += 1
        d = [c for c in a[k] if a[k][c] != b[k][c]]
        print(a[k]["x_slug"], a[k]["event_date"], a[k]["mw"], a[k]["status"], [(c, a[k][c][:40], b[k][c][:40]) for c in d])
print("changed", n, "gone", len(set(a) - set(b)), "new", len(set(b) - set(a)))
