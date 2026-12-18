"""Chain 940 (session 26023): every row of the table whose state is "the text read before it names the state" (mend 92),
grouped by parent, figure, state and sentence, with the extract's text before, to read by eye. No request.
    python -I runs/c940/state_from_context.py TABLE_DIR [BASIS_PREFIX]   (default: the text read before it names the state)"""
import collections, csv, glob, hashlib, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); C925 = os.path.join(HERE, "..", "c925")
ctx = {}
for f in glob.glob(os.path.join(C925, "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        ctx.setdefault(hashlib.sha1(d["sentence"].encode()).hexdigest(), (d["sentence"], d["context"]))
BASIS = sys.argv[2] if len(sys.argv) > 2 else "the text read before it names the state"
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8")
        if not ln.startswith("#")) if r["x_state_basis"].startswith(BASIS)]
g = collections.defaultdict(list)
for r in rows:
    g[(r["x_slug"], r["mw"], r["x_state"], r["x_sentence_sha1"])].append(r)
print(len(rows), "rows,", len(g), "distinct")
for (slug, mw, st, h), rs in sorted(g.items()):
    r = rs[0]
    s, c = ctx.get(h, ("", ""))
    print(f"{slug} {mw} {st} {r['status']} -> {r['parties']} ({len(rs)}: {', '.join(sorted({x['event_date'] for x in rs}))})")
    print("   S:", s[:220])
    print("   C:", c[-240:])
