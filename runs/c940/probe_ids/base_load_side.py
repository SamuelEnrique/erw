"""Chain 940: every settled row of table138 whose figure is an ERCOT Batch Zero base-load or studied-load figure,
set side by side with its settled verdict and the words around the figure.

The Known limits list names "Oncor's 'base load' figures read asked" (review, the list). C940-316 set copies of one
figure side by side when their fields matched; copies whose stage words or state differ were not paired. This
prints them all, so that a figure settled one way in one filing and the other way in another is seen.

Reads: runs/c940/table138/large_load_utility_filings.csv, docs/state/c940/settled_verdicts.csv and the sentences
of runs/c925/extract/*.jsonl (by the sha1 of each sentence, as runs/c940/eye_print.py reads them).
Run: python -I runs/c940/probe_ids/base_load_side.py > runs/c940/probe_ids/base_load_side138.out
"""
import csv
import glob
import hashlib
import json
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
T = "runs/c940/table138/large_load_utility_filings.csv"
lines = open(T, encoding="utf-8").read().splitlines()
rows = list(csv.DictReader(io.StringIO("\n".join(l for l in lines if not l.startswith("#")))))
S = {r["event_id"]: r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8"))}
sent = {}
for f in glob.glob("runs/c925/extract/*.jsonl"):
    for line in open(f, encoding="utf-8"):
        rec = json.loads(line)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])

pat = re.compile(r"base[ -]?load|studied load|batch zero", re.I)
hits = []
for r in rows:
    x = sent.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    i = x.find(v)
    win = x[max(0, i - 160): i + 160] if i >= 0 else x[:320]
    if not pat.search(win):
        continue
    s = S.get(r["event_id"])
    hits.append((r["x_slug"], r["event_date"], r["mw"], r, s, win))

hits.sort(key=lambda h: (h[0], float(h[2] or 0), h[1]))
n_settled = 0
for slug, date, mw, r, s, win in hits:
    ver = s["verdict"] if s else "(not drawn)"
    n_settled += bool(s)
    print(f"{slug} {date} {r['x_form']} mw={mw} stage={r['status']} [{r['x_stage_words']}|{r['x_stage_basis']}] "
          f"state={r['x_state']} -> {ver}  {r['event_id'][:16]}")
    print("   W:", re.sub(r"\s+", " ", win))
    if s:
        print("   B:", s["basis"][:220])
print(f"\n{len(hits)} rows whose figure has 'base load', 'studied load' or 'Batch Zero' within 160 characters; {n_settled} drawn and settled")
