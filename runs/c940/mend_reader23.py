"""Chain 940 (session 26023): mend 23 of runs/c925/large_load_rows.py, from eye read 9 (table22, seed 9409: kept rows
46 of 60 right, dropped sentences 60 of 60). Three narrow rules for 6 of the 14 kept rows not right:
- DTE's "2026 - 2032 generation additions Resource Capacity addition Renewables Storage (includes data centers) TOTAL
  ~12 GW": a figure after "generation additions" in its own clause is generation (K15, K34, K55);
- CMS's "Reached agreement with large data center Up to 1 GW": "reached agreement" is under agreement as "reached an
  agreement" was (K32);
- DTE's "Data center opportunities continue to progress • 1.4 GW Oracle data center (in plan) approved and
  construction started": "approved and construction started" is under agreement, and a stage word in the figure's own
  bullet wins over a nearer one across the bullet before it (the mirror of mend 17) (K19, K33);
- "(above the approved 1.4 GW Oracle agreement)": "approved" just before a figure is under agreement (a row the build's
  dedup by document, MW and stage had hidden behind K19's asked row, shown by the first draft of this mend).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader23.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('r"under agreement|reached an agreement|',
     'r"under agreement|reached (?:an )?agreement|\\bapproved and construction (?:started|underway|initiated)\\b|'),
    ('        prev_stage = (cls, stage_words, stage_basis)\n',
     '        prev_stage = (cls, stage_words, stage_basis)\n'
     '        # (after prev_stage: the next figure does not take this stage, "~3 GW" of further opportunities)\n'
     '        if cls != "under agreement" and re.search(r"\\bapproved\\s+(?:~\\s*)?$", before) and re.match(r"\\s*(?:[\\w&.-]+\\s+){0,2}(?:agreement|contract)s?\\b", after, re.I):\n'
     '            cls, stage_words, stage_basis = "under agreement", "approved", "the sentence"  # 26023: "the approved 1.4 GW Oracle agreement" (DTE)\n'),
    ('            h = b  # session 26023 (eye8 K45): the stage of the figure\'s own bullet, not the next bullet\'s\n',
     '            h = b  # session 26023 (eye8 K45): the stage of the figure\'s own bullet, not the next bullet\'s\n'
     '        elif a and b and h is b and BULLET_SYM.search(before[len(before) - b[0]:]) and not BULLET_SYM.search(after[:a[0]]):\n'
     '            h = a  # session 26023 (eye9 K19, K33): the stage of the figure\'s own bullet, not the bullet\'s before it\n'),
    ('    if re.search(r"(?:^|[.;:]\\s*|\\b)Assumes\\s+(?:an?\\s+)?$", before):\n',
     '    if re.search(r"\\bgeneration additions\\b[^.;]{0,160}$", before, re.I):\n'
     '        return False, "not load: generation additions"  # session 26023 (eye9 K15, K34, K55: DTE)\n'
     '    if re.search(r"(?:^|[.;:]\\s*|\\b)Assumes\\s+(?:an?\\s+)?$", before):\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 23: {len(EDITS)} edits")
