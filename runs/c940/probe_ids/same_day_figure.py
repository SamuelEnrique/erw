"""Chain 940 (session 26023, C940-534): settled rows of one company, one filing day and one figure (MW) whose settled
verdicts differ, across the documents of that day (a release and its slides, an 8-K and a 10-Q).

The copy probes (same_text_verdicts.py, verdict_likes.py, verdict_likes_side.py) group rows by their words, so a
release's sentence and a slide's label of the same figure on the same day are never set side by side. Eye reads 279
and 281 each slipped on such a pair (C940-530, C940-532). Each group printed here must be explained by a field a
verdict judges or by a listed ruling; one that is not is a verdict to correct. No request, no model.
    python -I runs/c940/probe_ids/same_day_figure.py TABLE_DIR"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
S = {r["event_id"]: r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8"))}
F = ["status", "x_stage_words", "x_state", "x_grid", "x_load_kind", "x_whose", "parties", "x_form"]
g = collections.defaultdict(list)
for e in S:
    r = rows.get(e)
    if r:
        g[(r["x_slug"], r["event_date"], r["mw"])].append(r)
n = 0
for k, rs in sorted(g.items()):
    vs = {S[r["event_id"]]["verdict"] for r in rs}
    if len(rs) > 1 and len(vs) > 1:
        n += 1
        diff = [f for f in F if len({r[f] for r in rs}) > 1]
        print(f"group {n}: {k[0]} {k[1]} mw={k[2]}, {len(rs)} rows, verdicts {sorted(vs)}, fields that differ: {diff or 'none'}")
        for r in sorted(rs, key=lambda r: r["event_id"]):
            doc = r.get("source_url", "") or r.get("x_doc_url", "")
            print(f"   {r['event_id'][5:]} {r['x_form']:5s} {doc.rsplit('/', 1)[-1][:28]:28s} {S[r['event_id']]['verdict']:12s} "
                  f"st={r['x_state'] or '-':3s} {r['status']:15s} {r['x_load_kind'][:30]:30s} {S[r['event_id']]['basis'][:110]}")
            print(f"      text: {r['x_text']}")
print(f"groups of one company, day and figure in several rows: {sum(1 for rs in g.values() if len(rs) > 1)}; with differing verdicts: {n}")
