"""Chain 940 (session 26023): for rows in both of two table builds (same event_id), every column that differs, counted by
column, then each row with its old and new values. Reads two built tables; writes nothing.
    python -I runs/c940/diff_fields.py OLD_DIR NEW_DIR > runs/c940/probe_ns/diff_fields_OLD_NEW.out
"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
rd = lambda d: {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(d, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
a, b = rd(sys.argv[1]), rd(sys.argv[2])
skip = {"x_found_again"}
by, out = collections.Counter(), []
for k in sorted(set(a) & set(b)):
    d = [(c, a[k][c], b[k].get(c, "")) for c in a[k] if c not in skip and a[k][c] != b[k].get(c, "")]
    if d:
        for c, _, _ in d:
            by[c] += 1
        out.append((b[k], d))
print("rows in both:", len(set(a) & set(b)), "rows with a column changed:", len(out), dict(by))
for r, d in out:
    print(f"{r['x_slug']} {r['event_date']} {r['mw']} {r['status']} ({r['source_url'].rsplit('/', 1)[-1]})")
    for c, x, y in d:
        print(f"     {c}: {x[:90]!r} -> {y[:90]!r}")
