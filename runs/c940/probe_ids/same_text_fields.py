"""Chain 940 (session 26023, C940-402): rows of the same sentence and figure whose settled verdicts agree but whose
fields differ. C940-342's same_text_verdicts.py read only the groups whose verdicts differ; two rows both settled right
that give the figure another stage, state, kind or year would mean one read is wrong. No request.
    python -I runs/c940/probe_ids/same_text_fields.py TABLE_DIR"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
S = {r["event_id"]: r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8"))}
F = ["status", "x_stage_words", "x_state", "x_grid", "x_load_kind", "x_whose", "parties", "x_service_year", "x_qualifier", "mw"]
g = collections.defaultdict(list)
for e in S:
    r = rows.get(e)
    if r and r["x_sentence_sha1"]:
        g[(r["x_sentence_sha1"], r["x_value_as_written"], r["x_unit_as_written"])].append(r)
multi = [rs for rs in g.values() if len(rs) > 1]
same = [rs for rs in multi if len({S[r["event_id"]]["verdict"] for r in rs}) == 1]
by_field = collections.Counter()
n = 0
for rs in same:
    diff = [f for f in F if len({r[f] for r in rs}) > 1]
    if not diff:
        continue
    n += 1
    for f in diff:
        by_field[f] += 1
    v = S[rs[0]["event_id"]]["verdict"]
    print(f"group {n}: {rs[0]['x_slug']} {rs[0]['x_value_as_written']} {rs[0]['x_unit_as_written']}, {len(rs)} rows, all {v}, fields that differ: {diff}")
    for r in rs:
        vals = " | ".join(f"{f}={r[f][:40]}" for f in diff)
        print(f"   {r['event_id'][5:]} {r['event_date']} {r['x_form']:5s} {vals}")
print(f"groups of one sentence and figure in several rows: {len(multi)}; verdicts agree: {len(same)}; of those with a field that differs: {n}")
print("fields that differ, groups:", dict(sorted(by_field.items())))
