"""Chain 940 (session 26023, C940-351): the generic reader's rows that share a sentence and a value as written,
across filings or within one, and the fields in which they differ. No request, no model.
    python -I runs/c940/probe_ids/like_rows.py TABLE_DIR"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = [r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))
        if r["x_reader"].startswith("runs/c925/large_load_rows.py") and r["mw"]]
g = collections.defaultdict(list)
for r in rows:
    g[(r["x_sentence_sha1"], r["x_value_as_written"], r["x_unit_as_written"])].append(r)
F = ["status", "x_stage_words", "x_state", "x_load_kind", "x_whose", "x_qualifier", "x_measure_words", "x_service_year", "parties", "x_grid"]
multi = [v for v in g.values() if len(v) > 1]
print("groups of more than one row:", len(multi))
c, grp = collections.Counter(), set()
for v in multi:
    for f in F:
        vals = collections.Counter(r[f] for r in v)
        if len(vals) > 1:
            c[f] += 1; grp.add(id(v))
            print(f"- {f}: {v[0]['x_slug']} {v[0]['x_value_as_written']} {v[0]['x_unit_as_written']} | {dict(vals) if f != 'x_measure_words' else len(vals)} | {[r['event_date'] + ' ' + r['x_form'] for r in v][:6]}")
print("groups differing in a field:", len(grp), dict(c))
