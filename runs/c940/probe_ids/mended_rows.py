"""Chain 940 (session 26023, C940-363): each dropped sentence settled "mended" or "a row now"
(docs/state/c940/settled_dropped.csv) with the rows it gives on a table (value, unit and stage as written), so that
each can be held against the figure its read named as missed (C940-321's list). Reads only; no request, no model.
    python -I runs/c940/probe_ids/mended_rows.py TABLE_DIR"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = collections.defaultdict(list)
for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    rows[r["x_sentence_sha1"]].append(f"{r['x_value_as_written']} {r['x_unit_as_written']} {r['status']}")
n = collections.Counter()
for d in csv.DictReader(open("docs/state/c940/settled_dropped.csv", encoding="utf-8")):
    if d["verdict"] in ("mended", "a row now"):
        got = sorted(set(rows.get(d["sha1"], [])))
        n[(d["verdict"], bool(got))] += 1
        print(f"{d['verdict']:9s} {d['slug']:13s} {d['filed']} rows: {got or 'NONE'}")
print("by verdict and whether the sentence gives a row:", dict(n))
