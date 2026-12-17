"""Chain 940 (session 26023, C940-342): rows of the same sentence and figure whose settled verdicts differ. A difference
is right only where a field the verdict judges differs (state, grid, stage, kind, whose, company). No request.
    python -I runs/c940/probe_ids/same_text_verdicts.py TABLE_DIR"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
S = {r["event_id"]: r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8"))}
F = ["status", "x_stage_words", "x_state", "x_grid", "x_load_kind", "x_whose", "parties", "x_service_year", "x_qualifier"]
g = collections.defaultdict(list)
for e, s in S.items():
    r = rows.get(e)
    if r and r["x_sentence_sha1"]:
        g[(r["x_sentence_sha1"], r["x_value_as_written"], r["x_unit_as_written"])].append(r)
n = 0
for k, rs in g.items():
    vs = {S[r["event_id"]]["verdict"] for r in rs}
    if len(rs) > 1 and len(vs) > 1:
        n += 1
        diff = [f for f in F if len({r[f] for r in rs}) > 1]
        print(f"group {n}: {rs[0]['x_slug']} {k[1]} {k[2]}, {len(rs)} rows, verdicts {sorted(vs)}, fields that differ: {diff or 'none'}")
        for r in rs:
            print(f"   {r['event_id'][5:]} {r['event_date']} {r['x_form']} {S[r['event_id']]['verdict']:12s} {r['x_state']:3s} {r['parties'][:28]:28s} {S[r['event_id']]['basis'][:90]}")
print(f"groups of one sentence and figure in several rows: {sum(1 for rs in g.values() if len(rs) > 1)}; with differing verdicts: {n}")
