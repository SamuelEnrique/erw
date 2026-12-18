"""Chain 940 (session 26023, C940-462): every row of one filing (company slug and date) with its settled verdict and basis,
to check that one deck's rows are settled alike. Reads only; no request, no model.
    python -I runs/c940/probe_ids/deck_rows.py runs/c940/table138 sempra 2024-08-06 [slug date ...]"""
import csv, sys
sys.stdout.reconfigure(encoding="utf-8")
tdir, pairs = sys.argv[1], sys.argv[2:]
S = {r["event_id"]: r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8"))}
rows = list(csv.DictReader(l for l in open(f"{tdir}/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#")))
for slug, date in zip(pairs[0::2], pairs[1::2]):
    sel = [r for r in rows if r["x_slug"] == slug and r["event_date"] == date]
    print(f"{slug} {date}: {len(sel)} rows")
    for r in sel:
        v = S.get(r["event_id"], {})
        print(f"  {r['event_id']} {r['x_form']} {r['x_value_as_written']} {r['x_unit_as_written']} stage={r['x_stage_words'][:24]!r} state={r['x_state']} "
              f"| {v.get('verdict')} | {v.get('basis', '')[:100]}\n     {r['x_text'][:160]}")
    print()
