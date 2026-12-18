"""Chain 940 (session 26023): within one document, a row whose MW equals the sum of two other rows of the same document
(each other row of another stage or the same), which may be a total kept as a row. Prints each with the two parts.
No request, no model.
    python -I runs/c940/sum_rows.py TABLE_DIR"""
import collections, csv, itertools, os, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
by = collections.defaultdict(list)
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if r["mw"]:
        by[r["source_url"]].append(r)
n = 0
for u, rs in sorted(by.items(), key=lambda kv: kv[1][0]["event_date"]):
    vals = {}
    for r in rs:
        vals.setdefault(float(r["mw"]), r)
    for r in rs:
        m = float(r["mw"])
        hits = [(a, b) for a, b in itertools.combinations(sorted(vals), 2) if a != m and b != m and abs(a + b - m) <= max(1.0, 0.0001 * m) and a >= 0.05 * m]
        if hits:
            n += 1
            a, b = hits[0]
            ra, rb = vals[a], vals[b]
            print(f"U{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} = {ra['mw']} {ra['status']} + {rb['mw']} {rb['status']}  <{r['x_measure_words'][:60]}>")
print("rows", n)
