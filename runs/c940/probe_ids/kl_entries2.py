"""The Known limits entries kl_entries.py did not take: their figures and counts against table138."""
import csv, io, sys, json, hashlib, glob, re
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
T = sys.argv[1]
L = [l for l in open(T, encoding='utf-8') if not l.startswith('#')]
R = list(csv.DictReader(io.StringIO(''.join(L))))
sent = {}
for f in glob.glob('runs/c925/extract/*.jsonl'):
    for line in open(f, encoding='utf-8'):
        d = json.loads(line); sent[hashlib.sha1(d['sentence'].encode('utf-8')).hexdigest()] = re.sub(r'\s+', ' ', d['sentence'])
def num(v):
    try: return float(v.replace(',', '').lstrip('~>+'))
    except ValueError: return None
def rows(slug, filed, v):
    return [r for r in R if r['x_slug'] == slug and (filed is None or r['event_date'] == filed) and (v is None or num(r['x_value_as_written']) == num(v))]
def show(e, slug, filed, v, says):
    m = rows(slug, filed, v)
    print(f"E{e} {slug} {filed} {v}: entry says {says}; rows {len(m)}")
    for r in m:
        print(f"    {r['event_id'][5:]} {r['x_form']} {r['event_date']} {r['x_value_as_written']} {r['x_unit_as_written']} status={r['status']} [{r['x_stage_words']}] state={r['x_state']} kind={r['x_load_kind'][:40]} whose={r['x_whose'][:40]} util={r['parties'][:30]}")
show(7, 'allete', None, '45', 'no row (PolyMet)'); show(7, 'allete', None, '50', 'no row (PolyMet)')
show(8, 'firstenergy', '2025-07-30', '95', 'data centers'); show(8, 'centerpoint', '2026-02-19', '7.5', 'data centers')
show(13, 'sempra', '2024-08-06', '24', "data centers, another body's"); show(13, 'cms', '2022-10-27', '200', 'not data centers')
show(13, 'sempra', '2024-04-02', '2.6', "dated from 'in 2023'"); show(13, 'sempra', None, '26', 'Sempra 26 GW by 2040: stage no longer two bullets on')
for v in ('4.2', '2.5', '3.5', '4.5'): show(13, 'centerpoint', '2026-04-23', v, '4.2 a row under agreement; 2.5, 3.5, 4.5 (and 5) no row')
for v in ('48.5', '60'): show(17, 'nextera', '2026-05-18', v, 'no row')
for v in ('132', '21', '51'): show(17, 'dominion', '2026-05-18', v, "132 and 21 another body's; 51 its own")
show(18, 'nextera', '2026-05-18', '130', "one row FPL's, another body's; one NextEra's")
for v in ('21', '51', '132'): show(19, 'nextera', '2026-05-18', v, 'no row from the chart')
show(32, 'ppl', '2025-02-28', '400', 'one row, not stated, PPL Corp, no state'); show(34, 'ppl', '2025-02-28', '8,000', 'no row')
show(34, 'northwestern', '2025-07-31', '500', "10-Q copy no row; the release's a row"); show(34, 'northwestern', '2025-07-31', '5', "10-Q copy no row")
show(36, 'nationalgrid', None, '13.5', 'no row'); show(36, 'sempra', '2025-02-25', '137', "Sempra's copy Sempra's, no state; Oncor's copy a row")
# entry 27: kind 'data centers not named' rows
k27 = [r for r in R if r['x_load_kind'].startswith('large load; data centers not named') and (
    (r['x_slug'] == 'evergy' and num(r['x_value_as_written']) == 1.4) or
    (r['x_slug'] == 'wec' and num(r['x_value_as_written']) in (500.0, 2.6, 3200.0, 1300.0) and r['event_date'] >= '2026-01-01'))]
print('E27 rows read data centers not named (Evergy 1.4 GW; WEC 500 MW, 2.6 GW, 3,200 and 1,300 MW of 2026): entry says 11;', len(k27))
for r in k27: print('    ', r['x_slug'], r['event_date'], r['x_value_as_written'], r['x_unit_as_written'], r['parties'][:30], r['x_state'])
# entry 31 counts
def has(r, pat): return re.search(pat, sent.get(r['x_sentence_sha1'], ''), re.I) is not None
pw = [r for r in R if r['x_slug'] == 'wec' and r['parties'].startswith('WEC Energy') and not r['x_state'] and has(r, 'Port Washington')]
i94 = [r for r in R if r['x_slug'] == 'wec' and r['parties'].startswith('WEC Energy') and not r['x_state'] and has(r, 'I-94') and not has(r, 'Port Washington')]
clv = [r for r in R if r['x_slug'] == 'wec' and not r['x_state'] and has(r, 'Cloverleaf')]
cnp = [r for r in R if r['x_slug'] == 'centerpoint' and not r['x_state']]
nw = [r for r in R if r['x_slug'] == 'northwestern' and not r['x_state']]
nw2 = [r for r in R if r['x_slug'] == 'northwestern' and 'several named' in r['x_state_basis']]
print('E31 WEC Energy Group, no state, Port Washington: entry says 19 on table135;', len(pw))
print('E31 WEC Energy Group, no state, I-94 (not Port Washington): entry says 6 on table135;', len(i94), sorted(Counter((r['event_date'], r['x_value_as_written']) for r in i94).items()))
print('E31 WEC, no state, Cloverleaf: entry says 4;', len(clv), sorted(Counter((r['event_date'], r['x_value_as_written']) for r in clv).items()))
print('E31 CenterPoint, no state: entry says 12 (29 September 2025 to 23 April 2026);', len(cnp), sorted(Counter(r['event_date'] for r in cnp).items()))
print('E31 NorthWestern, no state: entry says 14 slides + 10 several named + 2 10-Q;', len(nw), 'several named', len(nw2), sorted(Counter((r['x_form'], r['event_date'][:7]) for r in nw).items()))
