"""Every blind first pass of the kept side (runs/c940/eye*/kept_60_firstpass.csv)
against the settled verdicts: per row, how often a blind pass differed; rows where
blind passes disagree with the settled verdict at least as often as they agree."""
import csv, glob, os, re, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
S = {r['event_id']: r for r in csv.DictReader(open('docs/state/c940/settled_verdicts.csv', encoding='utf-8'))}
seen = defaultdict(list)
eyes = []
for fp in sorted(glob.glob('runs/c940/eye*/kept_60_firstpass.csv')):
    d = os.path.dirname(fp)
    sp = os.path.join(d, 'kept_60_sample.csv')
    if not os.path.exists(sp):
        continue
    K = list(csv.DictReader(open(sp, encoding='utf-8')))
    V = list(csv.DictReader(open(fp, encoding='utf-8')))
    if len(K) != len(V):
        print('skip', d, 'lengths differ'); continue
    eyes.append(os.path.basename(d))
    for k, v in zip(K, V):
        if k['event_id'] in S:
            seen[k['event_id']].append((os.path.basename(d), v['verdict']))
print('blind first passes read:', len(eyes), eyes[0], 'to', eyes[-1])
tot = sum(len(x) for x in seen.values())
diff = Counter(); byset = Counter(); agree = Counter()
for e, xs in seen.items():
    sv = S[e]['verdict']
    for _, v in xs:
        byset[sv] += 1
        if v != sv: diff[(sv, v)] += 1
        else: agree[sv] += 1
print('row reads:', tot, 'distinct rows:', len(seen))
for sv in sorted(byset):
    print(f'  settled {sv}: {byset[sv]} reads, {agree[sv]} as settled')
print('differences (settled -> blind):', dict(diff))
print()
print('rows a blind pass read differently at least as often as it agreed (2 or more reads):')
n = 0
for e, xs in sorted(seen.items(), key=lambda t: t[0]):
    sv = S[e]['verdict']
    a = sum(1 for _, v in xs if v == sv); b = len(xs) - a
    if len(xs) >= 2 and b >= a:
        n += 1
        print(f"  {e[5:]} {S[e]['slug']} {S[e]['filed']} mw={S[e]['mw']} settled={sv} blind={[v for _, v in xs]}")
        print('     basis:', S[e]['basis'][:260])
print('count', n)
