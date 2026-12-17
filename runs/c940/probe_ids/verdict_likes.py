"""Chain 940 (session 26023, C940-359): the probe of C940-316 and C940-317 kept as a script. Settled rows that are
copies of one figure by their words (the company, the value as written, and 60 characters each side of the figure in
the row's sentence (from runs/c925/extract), lower case, digits masked as #) are grouped, and each group whose settled verdicts differ is printed
with the fields a verdict judges, so a difference is either explained by a field or is a verdict to correct.
No request, no model.
    python -I runs/c940/probe_ids/verdict_likes.py TABLE_DIR"""
import collections, csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
S = {r["event_id"]: r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8"))}
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
F = ["status", "x_stage_words", "x_state", "x_grid", "x_load_kind", "x_whose", "parties", "x_service_year", "x_qualifier"]


def words(r):
    text, v = sent.get(r["x_sentence_sha1"], ""), r["x_value_as_written"]
    i = text.find(v)
    if i < 0:
        return None
    side = lambda s: re.sub(r"\d", "#", re.sub(r"\s+", " ", s.lower()))
    return side(text[max(0, i - 60):i]) + " <> " + side(text[i + len(v):i + len(v) + 60])


g = collections.defaultdict(list)
nowords = 0
for e in S:
    r = rows.get(e)
    if not r:
        continue
    w = words(r)
    if w is None:
        nowords += 1
        continue
    g[(r["x_slug"], r["x_value_as_written"], r["x_unit_as_written"], w)].append(r)
n = 0
for k, rs in sorted(g.items()):
    vs = {S[r["event_id"]]["verdict"] for r in rs}
    if len(rs) > 1 and len(vs) > 1:
        n += 1
        diff = [f for f in F if len({r[f] for r in rs}) > 1]
        print(f"group {n}: {k[0]} {k[1]} {k[2]} | {k[3]}")
        print(f"   {len(rs)} rows, verdicts {sorted(vs)}, fields that differ: {diff or 'none'}")
        for r in sorted(rs, key=lambda r: r["event_date"]):
            print(f"   {r['event_id'][5:]} {r['event_date']} {r['x_form']:5s} {S[r['event_id']]['verdict']:12s} {r['status']:16s} {r['x_state']:3s} {r['parties'][:26]:26s} {S[r['event_id']]['basis'][:110]}")
print(f"settled rows grouped: {sum(len(v) for v in g.values())}; whose figure is not found in its text: {nowords}; "
      f"groups of several rows: {sum(1 for rs in g.values() if len(rs) > 1)}; with differing verdicts: {n}")
