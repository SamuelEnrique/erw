"""Chain 940 (session 26023): mend 15 of runs/c925/large_load_rows.py, from eye read 7 of the table as written (table14).
Three faults only, each narrow: Black Hills' "progress toward definitive agreements" (K41), Portland's "capacity requests
over one MW" (K53) and AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers" (K2).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader15.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    # K41: "We continue to make progress toward definitive agreements to serve a 1.8 GW data center project": the
    # agreement is not yet made
    ('        return True  # session 26015: "subject to ... the execution of definitive agreements" (Avista)\n',
     '        return True  # session 26015: "subject to ... the execution of definitive agreements" (Avista)\n'
     '    if STAGES[1][1].fullmatch(mm.group(0)) and re.search(r"\\b(?:progress(?:ing)?|work(?:ing)?|mov(?:e|es|ing)|steps?) towards?\\s+"\n'
     '                                                         r"(?:(?:the\\s+)?(?:completion|execution|signing) of\\s+)?(?:\\w+\\s+)?$",\n'
     '                                                         text[max(0, mm.start() - 70):mm.start()], re.I):\n'
     '        return True  # session 26023 (eye7 K41): "progress toward definitive agreements" (Black Hills)\n'),
    # K53: "managing capacity requests over one MW": a threshold
    ('        return False, "a threshold, not load"\n    if re.search(r"(?:customers?|loads?|users?|facilit\\w+|operations) (?:of )?(?:less|fewer|smaller) than\\s*$", before, re.I):',
     '        return False, "a threshold, not load"\n'
     '    if re.search(r"\\bcapacity requests? (?:over|above|exceeding|greater than)\\s*$", before, re.I):\n'
     '        return False, "a threshold, not load"  # session 26023 (eye7 K53, Portland)\n'
     '    if re.search(r"(?:customers?|loads?|users?|facilit\\w+|operations) (?:of )?(?:less|fewer|smaller) than\\s*$", before, re.I):'),
    # K2 (the reader's 'before' begins after the figure before it): AES's "Signed 2.5 GW of new agreements, including 2.2 GW directly with data center customers" (power sales)
    ('    if re.search(r"(?:\\bPPAs?|power purchase agreements?|backlog)\\b[^.;]{0,40}\\bincluding\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):',
     '    if re.search(r"(?:\\bPPAs?|power purchase agreements?|backlog|^\\s*of new agreements)\\b[^.;]{0,40}\\bincluding\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 15: {len(EDITS)} edits")
