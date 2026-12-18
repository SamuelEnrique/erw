"""Chain 940 (session 26023), eye read 88 K31: rows whose stage words come after the figure with a bullet mark between
them (the stage of another bullet). Lists each such row with the words between, so the cases can be read.
    python -I runs/c940/cross_bullet_stage.py TABLE.csv > runs/c940/probe_ns/cross_bullet_stage.out
"""
import csv, glob, hashlib, json, os, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
BUL = re.compile("[\u25a0\u27a2\u2022\u25aa\u25e6\u25cf\u2023]")
HERE = os.path.dirname(os.path.abspath(__file__))
SENT = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        SENT[hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest()] = d["sentence"]
rows = [r for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#"))]
seen, n = collections.Counter(), 0
for r in rows:
    if r["x_stage_basis"] != "the sentence" or not r["x_stage_words"]:
        continue
    s, v, w = SENT.get(r["x_sentence_sha1"], ""), r["x_value_as_written"], r["x_stage_words"]
    fp = [m.start() for m in re.finditer(re.escape(v) + r"\s*" + re.escape(r["x_unit_as_written"]), s)]
    wp = [m.start() for m in re.finditer(re.escape(w), s)]
    if not fp or not wp:
        continue
    # the nearest stage word after a copy of the figure, and none before any copy nearer
    best = min(((p2 - p1, p1, p2) for p1 in fp for p2 in wp if p2 > p1), default=None)
    bestb = min(((p1 - p2, p1, p2) for p1 in fp for p2 in wp if p2 < p1), default=None)
    if not best or (bestb and bestb[0] < best[0]):
        continue
    _, p1, p2 = best
    gap = s[p1:p2]
    if BUL.search(gap):
        n += 1
        k = (r["x_slug"], w, re.sub(r"\d", "#", gap[:60]))
        seen[k] += 1
        if seen[k] == 1:
            print(f"{r['x_slug']} {r['event_date']} {r['mw']} {r['status']} [{w}] | {gap[:220]}")
print("rows:", n, "distinct:", len(seen))
