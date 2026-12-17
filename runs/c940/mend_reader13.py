"""Chain 940 (session 26020): mend 13 of runs/c925/large_load_rows.py, from eye read 6 (runs/c940/eye6). Each edit
must match once; nothing else changes.
    python -I runs/c940/mend_reader13.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    # K24: AEP Texas's "41 GW of new load commitments" is load under agreement
    ('r"(?:load|service|supply|customer) (?:agreements?|contracts?|commitments?) (?:\\w+ ){0,2}signed|"',
     'r"(?:load|service|supply|customer) (?:agreements?|contracts?|commitments?) (?:\\w+ ){0,2}signed|\\bload commitments?\\b|"'),
    # K40: "has the potential to adversely impact our business" is no stage
    ('r"potential(?! (?:power )?(?:demand|load) of)|"',
     'r"potential(?! (?:power )?(?:demand|load) of)(?! to (?:\\w+ )?(?:impact|affect))|"'),
    # D22: Alliant's "contracted peak demand of approximately 370 MW" is the customer's load
    ('if pk and not re.search(r"(?:data[- ]cent\\w*|large[- ]loads?|customers?\'?|additional|incremental)\\s+(?:coincident\\s+)?$"',
     'if pk and not re.search(r"(?:data[- ]cent\\w*|large[- ]loads?|customers?\'?|additional|incremental|contracted)\\s+(?:coincident\\s+)?$"'),
    # D43: Black Hills's "a pipeline of data center demand exceeding one gigawatt" is a pipeline, not a threshold
    ('projected = re.search(r"\\b(?:total|projecting|projected|expect\\w*|forecast\\w*)\\b[^.;]{0,50}\\bexceeding\\s*$", before, re.I)',
     'projected = re.search(r"\\b(?:total|projecting|projected|expect\\w*|forecast\\w*|pipeline)\\b[^.;]{0,50}\\bexceeding\\s*$", before, re.I)'),
    # K52: Entergy's "agreement for power island equipment by an additional 4.5 gigawatts" is equipment, not load
    ('|existing capacity|\\binitiative\\b", re.I)',
     '|existing capacity|\\binitiative\\b|\\bequipment\\b", re.I)'),
    # K39: NorthWestern's "acquisition of 592 MW of additional Colstrip capacity"; K51: AES's "backlog of signed Power
    # Purchase Agreements, including 4 GW with hyperscaler customers"; K37: Con Edison's load "which will exceed current
    # capabilities by over 50 MW"; D46: Black Hills's "plan includes 600 MW by 2030 driven by ... Meta's new AI data center"
    ('    if re.search(r"\\b(?:owns|owned|own)\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before):  # session 26008',
     '    if re.search(r"\\bacquisition of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):  # session 26020 (eye6 K39)\n'
     '        return False, "not load: an acquisition of a resource"\n'
     '    if re.search(r"(?:\\bPPAs?|power purchase agreements?|backlog)\\b[^.;]{0,40}\\bincluding\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "not load: part of a generation backlog"  # session 26020 (eye6 K51)\n'
     '    if re.search(r"\\bexceed\\w*\\b[^.;]{0,40}\\bby\\s*(?:over\\s+|more than\\s+|approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "a margin over a capability, not load"  # session 26020 (eye6 K37)\n'
     '    if re.match(r"\\s*(?:\\(\\s*(?:MW|GW)s?\\s*\\)\\s*)?(?:by (?:19|20)\\d\\d\\s*,?\\s*)?driven by\\b[^.;]{0,120}?(?:data[- ]cent|hyperscal)", after, re.I):\n'
     '        return True, ""  # session 26020 (eye6 D46): "600 MW by 2030 driven by ... Meta\'s new AI data center"\n'
     '    if re.search(r"\\b(?:owns|owned|own)\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before):  # session 26008'),
    # K7, K25: a date past a bullet symbol is the next bullet's ("+17,500MW \u2022 Projected data center growth through 2033")
    ('        for dm in DATE.finditer(after):\n',
     '        for dm in DATE.finditer(after):\n'
     '            if BULLET_SYM.search(after, 0, dm.start()):\n'
     '                break  # session 26020 (eye6 K7, K25): the next bullet\'s date\n'),
    ('            if yf and yf.start() < 40:',
     '            if yf and yf.start() < 40 and not BULLET_SYM.search(after, 0, yf.start()):'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 13: {len(EDITS)} edits")
