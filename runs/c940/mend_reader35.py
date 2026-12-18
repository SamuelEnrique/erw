"""Chain 940 (session 26023): mend 35 of runs/c925/large_load_rows.py, from the Part D sheet's first figures on table34
(each parent's first figure read again where it changed since the 2022 and 2023 rows were read). Two narrow rules:
- DTE's slides of 16 December 2024: "Executed non-binding term sheet and moving toward definitive agreements for data
  center complex with Switch ... Anticipated load ramping up to 1.4 GW": a term sheet under negotiation is asked (it
  read not stated once "moving toward definitive agreements" stopped being an agreement, mend 15). The figure is in a
  sub-bullet ("- Anticipated load ...") of the bullet that names the term sheet, past the reach of a sentence's stage
  words (250 characters, and not across a bullet), so the rule reads the parent bullet for "non-binding term sheet";
- Con Edison's release of 5 November 2026: "Port Authority Bus Terminal, growing from 5 to 47 MW": a customer's load
  growing to a figure is not stated; it took "requests" from the sentence before (a Known limit until now).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader35.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('r"letters? of intent|\\bLOIs?\\b|memorand\\w+ of understanding|\\bMOUs?\\b|',
     'r"letters? of intent|\\bLOIs?\\b|memorand\\w+ of understanding|\\bMOUs?\\b|(?:non-binding )?term sheets?|'),
    ('        if re.search(r"\\b(?:West Virginia|Ohio|Pennsylvania|Maryland|New Jersey|WV|OH|PA|MD|NJ) demand up \\d+%\\s*to\\s*(?:~\\s*)?$", before):\n',
     '        pbul = s.rfind("\\u2022", 0, a)\n'
     '        if cls == "not stated" and pbul >= 0 and re.search(r"\\bnon-binding term sheet\\b", s[pbul:a], re.I):\n'
     '            cls, stage_words, stage_basis = "asked", "non-binding term sheet", "the sentence"  # 26023 (Part D first figures): DTE, the parent bullet\n'
     '        if re.search(r"\\bgrowing from [\\d,.]+ to\\s*$", before, re.I) and stage_basis == "the sentence before":\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # 26023 (Part D first figures): Con Edison\'s "growing from 5 to 47 MW"\n'
     '        if re.search(r"\\b(?:West Virginia|Ohio|Pennsylvania|Maryland|New Jersey|WV|OH|PA|MD|NJ) demand up \\d+%\\s*to\\s*(?:~\\s*)?$", before):\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 35: {len(EDITS)} edits")
