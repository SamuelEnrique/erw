"""The settled not-sure rows by the open question each waits on: the question named in the basis,
or, where the basis gives only the reads' count, the question the row's words fall under."""
import csv, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
S = [r for r in csv.DictReader(open('docs/state/c940/settled_verdicts.csv', encoding='utf-8')) if r['verdict'] == 'not sure']
by_words = {'aes': 'Q6', 'northwestern': 'Q4', 'nextera': 'Q5'}
c = Counter(); untagged = []
for r in S:
    q = sorted(set(re.findall(r'\bQ\d\b', r['basis'])))
    if not q:
        untagged.append(r); q = [by_words[r['slug']]]
    c[q[0]] += 1
print('not sure:', len(S), dict(sorted(c.items())))
print('by slug:', dict(Counter(r['slug'] for r in S)))
for r in untagged:
    print('untagged:', r['event_id'][5:], r['slug'], r['filed'], r['mw'], r['status'], '|', r['basis'], '->', by_words[r['slug']])
