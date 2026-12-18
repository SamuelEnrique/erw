"""Every generic-reader row from a PG&E deck (a "presentation" document) that build_table.py leaves out, split by
whether chain 900's PG&E table reads that deck at all. A deck chain 900's table does not read loses its generic
rows with no line in not_taken.csv (build_table.py's mend 119 keeps a generic row only where the deck is the table's).
    python -I runs/c940/probe_ids/pge_decks_dropped.py PGE_TABLE. No request, no model."""
import importlib.util, os, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
pge = sys.argv[1]
spec = importlib.util.spec_from_file_location('bt', 'runs/c925/build_table.py')
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
generic, skipped, docs = B.R.build('runs/c925/extract')
pge900 = B.pge900_of(pge)
decks = defaultdict(list)
for x in generic:
    if x['x_slug'] == 'pge' and re.search(r'presentation', x['source_url'], re.I):
        decks[x['source_url']].append(x)
print('PG&E decks with a generic row:', len(decks), '; read by chain 900\'s table:', sum(u in pge900 for u in decks),
      '; decks the table reads:', len(pge900))
lost = 0
for u, xs in sorted(decks.items(), key=lambda kv: kv[1][0]['event_date']):
    kept = [x for x in xs if B.pge_generic_kept(x, pge900)]
    out = [x for x in xs if not B.pge_generic_kept(x, pge900)]
    tag = 'read by chain 900' if u in pge900 else 'NOT read by chain 900'
    if u not in pge900: lost += len(out)
    print(f"{xs[0]['event_date']} {tag}: {len(xs)} generic rows, kept {len(kept)}, left out {len(out)}  {u[-60:]}")
    for x in out:
        print(f"    {x['mw']:>8} {x['status']:<16} [{x['x_stage_words']}] {x['x_value_as_written']} {x['x_unit_as_written']} | {x['x_measure_words'][:90]}")
print('generic rows left out from decks chain 900\'s table does not read:', lost)
