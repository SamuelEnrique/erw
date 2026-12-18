"""Chain 940 (session 26023), after runs/c940/qualifier_before.py: the generic reader's rows with no qualifier where a
qualifier word stands within the three words before the figure, set apart from it ("up to another 3 GW"), and the rows
whose figure the probe could not find in its sentence. Reads the table and runs/c925/extract; writes nothing.
    python -I runs/c940/qualifier_gap.py TABLE_DIR > runs/c940/probe_ns/qualifier_gap.out
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
S = {r["event_id"]: r["verdict"] for r in csv.DictReader(open(os.path.join(here, "..", "..", "docs", "state", "c940", "settled_verdicts.csv"), encoding="utf-8"))}
sent = {}
for f in glob.glob(os.path.join(here, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        sent.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d["sentence"])
Q = re.compile(r"\b(approximately|approx\.?|about|around|roughly|nearly|almost|over|more than|in excess of|up to|at least|exceeding|circa)\b|[~∼≈>]", re.I)
gap = nf = 0
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if r["x_qualifier"] or not r["x_reader"].startswith("runs/c925/large_load_rows.py"):
        continue
    t = sent.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    m = re.search(r"(?<![\d.,])" + re.escape(v) + r"\s*\+?\s*(?:MW|GW|megawatt|gigawatt)", t, re.I) if v else None
    if not m:
        nf += 1
        print(f"NF{nf} {r['event_id'][5:]} {r['x_slug']} {r['event_date']} value={v!r} unit={r['x_unit_as_written']!r} mw={r['mw']} reader={r['x_reader'][:60]} | {S.get(r['event_id'], '-')} | {t[:120]!r}")
        continue
    w = list(re.finditer(r"\S+", t[max(0, m.start() - 40):m.start()]))[-3:]
    seg = t[max(0, m.start() - 40):m.start()][w[0].start():] if w else ""
    q = Q.search(seg)
    if q:
        gap += 1
        print(f"Q{gap} {r['event_id'][5:]} {r['x_slug']} {r['event_date']} {r['mw']} | ...{t[max(0, m.start() - 70):m.end() + 30]} | {S.get(r['event_id'], '-')}")
print(f"qualifier set apart: {gap}; figure not found: {nf}")
