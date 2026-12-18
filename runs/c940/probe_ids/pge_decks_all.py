"""Every PG&E earnings deck the fetch read (runs/c925/extract/manifest.csv), against chain 900's PG&E table: which decks
carry a data center pipeline slide (the kept text, runs/c925/raw/pge/, searched for "pipeline"), and which of those the
table reads. A pipeline deck the table does not read gives its stage figures to no row.
    python -I runs/c940/probe_ids/pge_decks_all.py PGE_TABLE. No request, no model."""
import csv, glob, gzip, io, os, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = [r for r in csv.DictReader(io.StringIO(''.join(l for l in open(sys.argv[1], encoding='utf-8') if not l.startswith('#'))))]
read = defaultdict(set)
for r in P:
    read[r['source_url']].add(r['as_of'])
man = [m for m in csv.DictReader(open('runs/c925/extract/manifest.csv', encoding='utf-8'))
       if m['slug'] == 'pge' and re.search('presentation', m['doc_url'], re.I)]
n_pipe = n_unread = 0
for m in sorted(man, key=lambda m: m['filed']):
    acc = m['accession'].replace('-', '')
    f = [p for p in glob.glob('runs/c925/raw/pge/*') if acc in os.path.basename(p) and 'presentation' in p]
    t = ''
    if f:
        t = gzip.open(f[0], 'rt', encoding='utf-8', errors='replace').read() if f[0].endswith('.gz') else open(f[0], encoding='utf-8', errors='replace').read()
    pipe = bool(re.search(r'(?i)data center pipeline', t))
    n_pipe += pipe
    unread = pipe and m['doc_url'] not in read
    n_unread += unread
    print(m['filed'], 'text' if t else 'NO TEXT', 'pipeline slide' if pipe else 'no pipeline slide',
          'read by chain 900 ' + str(sorted(read[m['doc_url']])) if m['doc_url'] in read else ('NOT READ by chain 900' if pipe else ''))
print(f"{len(man)} decks; {n_pipe} with a data center pipeline slide; {n_unread} of those not read by chain 900's table")
