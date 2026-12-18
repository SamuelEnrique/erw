"""Chain 940 (session 26023, C940-425): copies of one figure matched by the words on one side of it only.

C940-316's probe (runs/c940/probe_ids/verdict_likes.py) matched copies by 60 characters on both sides of the figure, so
two copies of one slide label whose neighbours differ were never set side by side (C940-423: CenterPoint's "Eligible as
Base Load(2) ~10GWs" of 28 July and 27 October 2026). This groups settled rows by the company, the value as written and
25 characters before the figure, and again by 25 characters after it (lower case, digits masked as #, spaces folded),
and prints each group whose settled verdicts differ, with the fields a verdict judges. A difference is then either
explained by a field (a state, a stage, a kind) or is a verdict to correct. No request, no model.
    python -I runs/c940/probe_ids/verdict_likes_side.py TABLE_DIR > runs/c940/probe_ids/verdict_likes_side138.out
"""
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
F = ["status", "x_stage_words", "x_state", "x_load_kind", "x_whose", "x_service_year", "x_qualifier"]
fold = lambda s: re.sub(r"\d", "#", re.sub(r"\s+", " ", s.lower()))

groups = {}
for e, s in S.items():
    r = rows.get(e)
    if not r:
        continue
    text, v = sent.get(r["x_sentence_sha1"], ""), r["x_value_as_written"]
    i = text.find(v)
    if i < 0:
        continue
    before, after = fold(text[max(0, i - 25):i]), fold(text[i + len(v):i + len(v) + 25])
    for side, w in (("before", before), ("after", after)):
        if len(w.strip()) < 8:
            continue
        groups.setdefault((r["x_slug"], v, r["x_unit_as_written"], side, w), []).append(r)

seen = set()
n = 0
for key, rs in sorted(groups.items()):
    if len({S[r["event_id"]]["verdict"] for r in rs}) < 2:
        continue
    ids = frozenset(r["event_id"] for r in rs)
    if ids in seen:
        continue
    seen.add(ids)
    n += 1
    slug, v, u, side, w = key
    diff = [f for f in F if len({r[f] for r in rs}) > 1]
    print(f"group {n}: {slug} {v} {u}, {len(rs)} rows, words {side}: '{w}'; fields that differ: {diff}")
    for r in sorted(rs, key=lambda r: r["event_date"]):
        s = S[r["event_id"]]
        vals = " | ".join(f"{f}={r[f][:30]}" for f in diff)
        print(f"   {r['event_id'][5:21]} {r['event_date']} {r['x_form']:5s} {s['verdict']:13s} {vals}")
        print(f"      B: {s['basis'][:150]}")
print(f"\ngroups whose verdicts differ: {n}")
