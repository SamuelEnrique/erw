"""Every figure of the dropped pool (extract sentences the generic reader took no row from) for which
not_taken.csv records no reason, against the rows of the same document (any reader, chain 900's included)
with the same value. A figure with neither is one the table loses without saying why."""
import csv, glob, hashlib, json, re, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
T = sys.argv[1]
rows = [r for r in csv.DictReader(l for l in open(f'{T}/large_load_utility_filings.csv', encoding='utf-8') if not l.startswith('#'))]
sent = {}
for f in glob.glob('runs/c925/extract/*.jsonl'):
    for ln in open(f, encoding='utf-8'):
        rec = json.loads(ln); sent.setdefault(hashlib.sha1(rec['sentence'].encode('utf-8')).hexdigest(), rec)
gen = [r for r in rows if r['x_reader'].startswith('runs/c925/large_load_rows.py') and r['x_sentence_sha1']]
used = {r['x_sentence_sha1'] for r in gen}
pool = sorted(h for h in sent if h not in used)
why = defaultdict(set)
norm = lambda f: re.sub(r'[\s+]', '', f).lower()
for r in csv.DictReader(l for l in open(f'{T}/not_taken.csv', encoding='utf-8') if not l.startswith('#')):
    why[(r['doc_url'], r['figure'])].add(r['why'])
    why[(r['doc_url'], norm(r['figure']))].add(r['why'])  # "17+ GW" is listed as "17 GW", "2.6GW" as "2.6 GW"
FIG = re.compile(r"(?<![\w.,$])[\d][\d.,]*\+?\s*(?:GW|MW|gigawatts?|megawatts?|GWs|MWs)\b|\b(?:one|two|three|four|five|six|seven|eight|nine|ten)\s+(?:gigawatts?|megawatts?|GWs?|MWs?)\b", re.I)
WORD = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10)
def mw(f):
    m = re.match(r"([\d.,]+|one|two|three|four|five|six|seven|eight|nine|ten)\+?\s*(\w+)", f, re.I)
    v = m.group(1).lower(); v = WORD[v] if v in WORD else float(v.replace(',', ''))
    return round(v * (1000 if m.group(2).lower().startswith(('g',)) else 1), 3)
bydoc = defaultdict(set)
for r in rows:
    try: bydoc[r['source_url']].add(round(float(r['mw']), 3))
    except ValueError: pass
n_fig = n_noreason = 0; lost = []; c = Counter()
for h in pool:
    rec = sent[h]; s = re.sub(r'\s+', ' ', rec['sentence'])
    for f in dict.fromkeys(m.group(0) for m in FIG.finditer(s)):
        n_fig += 1
        if why.get((rec['doc_url'], f)) or why.get((rec['doc_url'], norm(f))): continue
        n_noreason += 1
        if mw(f) in bydoc.get(rec['doc_url'], set()):
            c['a row of the same value in the same document'] += 1
        else:
            c['no row of that value in the document'] += 1; lost.append((rec['slug'], rec['filed'], rec['form'], f, s, rec['doc_url']))
print('dropped pool:', len(pool), 'sentences;', n_fig, 'figures;', n_noreason, 'with no reason recorded:', dict(c))
for slug, filed, form, f, s, u in lost:
    i = s.find(f)
    print(f'  {slug} {filed} {form} {f!r} | {s[max(0, i - 160):i + 100]}')
