"""Chain 940 (session 26023): every row of one company in a table, grouped by MW, status, stage words, state, service
date words and kind, with the filing dates of each group and the words around the figure in its first copy. For a
hand read. Usage: company_read.py TABLE SLUG. Reads CSV and the extract only."""
import collections, csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
T, slug = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for ln in open(os.path.join(HERE, "..", "c925", "extract", slug + ".jsonl"), encoding="utf-8"):
    rec = json.loads(ln)
    sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
rows = [r for r in csv.DictReader(l for l in open(os.path.join(T, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")) if r["x_slug"] == slug]
g = collections.defaultdict(list)
for r in rows:
    g[(int(float(r["mw"] or 0)), r["status"], r["x_stage_words"], r["x_state"], r["x_service_date_words"], r["x_load_kind"][:45])].append(r)
print(len(rows), "rows,", len(g), "groups,", collections.Counter(r["status"] for r in rows))
for n, (k, v) in enumerate(sorted(g.items()), 1):
    r = v[0]
    s = re.sub(r"\s+", " ", sent.get(r["x_sentence_sha1"], ""))
    w = r["x_value_as_written"]
    i = s.find(w)
    print(f"G{n} mw={k[0]} {k[1]} stage=[{k[2]}]({r['x_stage_basis']}) st={k[3]} date=[{k[4]}] kind={k[5]} x{len(v)} {sorted({x['event_date'] for x in v})}")
    print(f"   W: {s[max(0, i - 120): i + 110]}")
