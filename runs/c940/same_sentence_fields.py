"""Chain 940 (session 26023): rows of the same sentence and the same figure as written (a sentence a company repeats in
several filings has one sha1) whose fields differ: status, stage words, state, grid, load kind, whose or MW. The context
before a sentence can differ between filings, so a difference is read, not counted a fault. Reads the table and
docs/state/c940/settled_verdicts.csv; writes nothing.
    python -I runs/c940/same_sentence_fields.py TABLE_DIR > runs/c940/probe_ns/same_sentence_fields.out
"""
import csv, os, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
S = {r["event_id"]: r["verdict"] for r in csv.DictReader(open(os.path.join(here, "..", "..", "docs", "state", "c940", "settled_verdicts.csv"), encoding="utf-8"))}
F = ["mw", "status", "x_stage_words", "x_state", "x_grid", "x_load_kind", "x_whose", "parties"]
g = defaultdict(list)
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if r["x_sentence_sha1"] and r["x_value_as_written"]:
        g[(r["x_sentence_sha1"], r["x_value_as_written"], r["x_unit_as_written"])].append(r)
n = groups = 0
for k, rs in sorted(g.items(), key=lambda kv: (kv[1][0]["x_slug"], kv[0])):
    if len(rs) < 2:
        continue
    groups += 1
    diff = [f for f in F if len({r[f] for r in rs}) > 1]
    if not diff:
        continue
    n += 1
    print(f"G{n} {rs[0]['x_slug']} {k[1]} {k[2]} sha={k[0][:12]} differ: {', '.join(diff)}")
    for r in rs:
        print(f"   {r['event_id'][5:]} {r['event_date']} {r['x_form']} | " + " | ".join(f"{f}={r[f][:50]}" for f in diff) + f" | {S.get(r['event_id'], '-')}")
print(f"groups of two rows or more: {groups}; with a field that differs: {n}")
