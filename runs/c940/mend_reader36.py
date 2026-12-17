"""Chain 940 (session 26023): mend 36 of runs/c925/large_load_rows.py, from Part F's 115 figures read (C940-46): two
Known limits that reach a utility's headline figure, each narrow.
- Edison International's slides (six decks, 25 July 2024 to 1 August 2025): "10-year load growth forecast has increased
  significantly ... 2022 Distribution System Plan 2024 Distribution System Plan +4.2 GW +5.6 GW EV Load Non-EV Load":
  the 5.6 GW is a forecast of all load growth (EV and other) over ten years, not a request; it took "request" from
  later in the slide. A figure whose slide names a load growth forecast and a Distribution System Plan just before it
  is not stated.
- Exelon's slides of 30 October 2026: "Storage Fast-to-deploy resources ... ~$1B 500 MW Not included in plan" and, beside
  the ACE-owned 500 MW storage project ("2030 COD"), "1.5-3.5 GW Visible opportunity beyond the plan": storage
  capacity, not load. A figure followed by "Not included in plan" or "Visible opportunity beyond the plan" whose own
  words before it name storage, a fast-to-deploy resource or a COD is not load.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader36.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if re.match(r"\\s*of new (?:agreements|contracts) with (?:data center )?hyperscalers\\b',
     '    if re.match(r"\\s*(?:Not included in plan|Visible opportunity beyond the plan)\\b", after, re.I) and \\\n'
     '            re.search(r"\\b(?:storage|Fast-to-deploy|COD)\\b", before, re.I):\n'
     '        return False, "storage capacity, not load"  # session 26023 (Part F F14, F52: Exelon\'s storage slide)\n'
     '    if re.match(r"\\s*of new (?:agreements|contracts) with (?:data center )?hyperscalers\\b'),
    ('        if re.search(r"\\bgrowing from [\\d,.]+ to\\s*$", before, re.I) and stage_basis == "the sentence before":\n',
     '        if re.search(r"\\bload growth forecast\\b", s[max(0, a - 300):a], re.I) and \\\n'
     '                re.search(r"\\bDistribution System Plan\\s*(?:\\+[\\d.]+\\s*GW\\s*)?\\+?\\s*$", s[max(0, a - 60):a]):\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # 26023 (Part F F106): SCE\'s 10-year load growth forecast\n'
     '        if re.search(r"\\bgrowing from [\\d,.]+ to\\s*$", before, re.I) and stage_basis == "the sentence before":\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 36: {len(EDITS)} edits")
