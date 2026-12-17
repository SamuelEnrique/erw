"""Each Known limits entry's present-tense claim about a figure, against table138:
the rows of that company, filing date and value (as written), with what the entry says."""
import csv, io, sys
sys.stdout.reconfigure(encoding='utf-8')
T = sys.argv[1]
lines = [l for l in open(T, encoding='utf-8') if not l.startswith('#')]
R = list(csv.DictReader(io.StringIO(''.join(lines))))
def num(v):
    try: return float(v.replace(',', '').lstrip('~>+'))
    except ValueError: return None
# (entry line in kl_section.txt, slug, filed, value as written, what the entry says)
C = [
 (6, 'wec', '2026-11-06', '3,200', 'large load; data centers not named'),
 (6, 'wec', '2026-12-04', '1,300', 'large load; data centers not named'),
 (6, 'evergy', '2026-11-05', '1.4', 'large load; data centers not named'),
 (9, 'sempra', '2025-03-03', '3', "one row for the crypto and utility 3 GW"),
 (11, 'brighthorizon', '2026-02-04', '600', 'the copy with no stage is a repeat (no row) since mend 103'),
 (14, 'sempra', '2024-08-06', '15', 'asked'),
 (14, 'cms', '2025-10-30', '900', 'asked, whose not said'),
 (15, 'coned', '2026-11-05', '47', 'a row'),
 (15, 'coned', '2026-11-05', '50', 'no row'),
 (15, 'coned', '2026-11-05', '166', 'no row'),
 (16, 'firstenergy', '2024-11-08', '17,500', 'data centers'),
 (16, 'firstenergy', '2024-11-08', '30,000', 'data centers'),
 (20, 'sempra', '2026-02-26', '5', 'a row since mend 97: asked, TX, not data centers'),
 (21, 'firstenergy', '2026-07-28', '6.4', 'state no longer WV since mend 101'),
 (22, 'firstenergy', '2026-10-27', '6', 'a row since mend 131'),
 (24, 'centerpoint', '2026-04-23', '7.5', "the filing's date"),
 (25, 'brighthorizon', '2026-02-04', '600', 'asked, from the sentence before'),
 (28, 'sempra', '2026-08-06', '17', 'in study'),
 (28, 'centerpoint', '2026-07-28', '4', 'asked'),
 (29, 'ppl', '2026-11-06', '2.3', "PPL Corp's, KY, since mend 123"),
 (30, 'nextera', '2026-05-18', '15', 'state from elsewhere on its slide'),
 (35, 'nisource', '2026-02-11', '2,400', 'no row'),
 (35, 'nisource', '2025-10-29', '2,400', 'a row'),
 (36, 'cleco', '2026-08-07', '430', 'no row'),
 (37, 'sempra', '2026-11-05', '4', 'one row of the two 4 GW'),
 (38, 'firstenergy', '2026-10-27', '19', 'asked, with negotiations'),
 (38, 'firstenergy', '2026-10-27', '4', 'asked'),
 (40, 'aes', '2024-08-01', '1.2', 'not stated'),
 (41, 'brighthorizon', '2022-08-03', '75', 'under agreement, crypto mining'),
 (42, 'aes', None, '390', 'not stated, three filings'),
 (43, 'nextera', '2026-10-21', '16.5', 'under agreement'),
 (44, 'centerpoint', '2026-04-23', '8', 'under agreement beside committed load; not stated where expected'),
 (45, 'centerpoint', '2026-07-28', '13', 'asked; 3, 9 and 11 GW no row'),
 (45, 'centerpoint', '2026-07-28', '3', 'no row (or a row on table137 as noted)'),
 (46, 'firstenergy', '2025-07-30', '14,365', 'not stated'),
 (46, 'firstenergy', '2025-07-30', '5,650', 'not stated'),
]
for e, slug, filed, v, says in C:
    m = [r for r in R if r['x_slug'] == slug and (filed is None or r['x_period'] == filed or r['event_date'] == filed)
         and num(r['x_value_as_written']) == num(v)]
    print(f"E{e} {slug} {filed} {v}: entry says {says}; rows {len(m)}")
    for r in m:
        print(f"    {r['event_id'][5:]} {r['x_form']} {r['event_date']} {r['mw']} {r['x_unit_as_written']} status={r['status']} [{r['x_stage_words']}] state={r['x_state']} kind={r['x_load_kind'][:45]} whose={r['x_whose'][:25]} util={r['parties'][:30]}")
