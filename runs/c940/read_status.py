"""Chain 940 (session 26023): every row of one status in a built table, with the sentence around its figure, for a read
by eye. Usage: read_status.py TABLE STATUS. Writes nothing."""
import csv, sys, json, hashlib, re, os
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(l for l in open(sys.argv[1] + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))]
want = [r for r in rows if r["status"] == sys.argv[2]]
sent = {}
for slug in {r["x_slug"] for r in want}:
    p = os.path.join(HERE, "..", "c925", "extract", slug + ".jsonl")
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            d = json.loads(ln)
            sent[hashlib.sha1(d["sentence"].encode()).hexdigest()] = re.sub(r"\s+", " ", d["sentence"])
for n, r in enumerate(sorted(want, key=lambda r: (r["x_slug"], r["event_date"], r["mw"])), 1):
    s = sent.get(r["x_sentence_sha1"], "")
    i = s.find(r["x_value_as_written"] + " " + r["x_unit_as_written"]) if s else -1
    i = s.find(r["x_value_as_written"]) if i < 0 and s else i
    w = s[max(0, i - 220):i + 120] if s else "(sentence not in the extract: " + r["x_reader"][:50] + ")"
    print(f"S{n} {r['x_slug']} {r['event_date']} {r['mw']} st={r['x_state']} stage=[{r['x_stage_words']}]({r['x_stage_basis']}) kind={r['x_load_kind'][:40]}\n   {w}\n")
print("rows", len(want))
