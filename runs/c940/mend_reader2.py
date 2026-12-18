"""Chain 940 (session 26004): Part A's second round of mends to runs/c925/large_load_rows.py, from the figures of
Exelon's and FirstEnergy's decks that chain 900's readers did not take (runs/c940/why.py printed each). Each must be
found exactly once, or nothing is written. Tests: tests/test_session26002_c940_mends.py. Run once.
"""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
src = open(P, encoding="utf-8").read()
EDITS = [
    # "projected" is not "projects" (Exelon's "offshore generation goals")
    ('r"interest|opportunit|projects?|growth|LC&I|commercial and industrial", re.I)',
     'r"interest|opportunit|\\bprojects?\\b|growth|LC&I|commercial and industrial", re.I)'),
    # resources and their procurement: CCGTs, RFPs (FirstEnergy's "RFP for additional 3 GW of CCGTs")
    ('r"threshold|minimum|demand response", re.I)',
     'r"threshold|minimum|demand response|\\bCCGTs?\\b|\\bRFPs?\\b|requests? for proposals", re.I)'),
    ('    if THRESH_GT.search(before) or THRESH_BAND.search(before):',
     '    # session 26004: "large load customers (30+ GW)", "Large load studies (>500 MW)", "50 MW+ loads", "Lowers the threshold\n'
     '    # for large load tariffs to customers with 25 MW", "a maximum monthly demand of 100 MW"\n'
     '    if THRESH_GT.search(before) or THRESH_BAND.search(before) or THRESH_PAREN.search(before) or THRESH_WORD.search(before) \\\n'
     '            or THRESH_PLUS.match(after):'),
    ('LESS = re.compile(',
     'THRESH_PAREN = re.compile(r"(?:customers?|loads?|stud(?:y|ies)|facilit\\w+|users?)\\s*\\(\\s*(?:>|>=|\\u2265|over|above)?\\s*$", re.I)\n'
     'THRESH_WORD = re.compile(r"\\bthreshold\\b[^.;]{0,60}$|\\bmaximum (?:monthly )?(?:demand|load) (?:of|above|over)\\s*$|"\n'
     '                         r"customers? with (?:a )?(?:peak |maximum )?(?:demand|loads?) (?:of|over|above|greater than|exceeding)\\s*$", re.I)\n'
     'THRESH_PLUS = re.compile(r"\\s*\\+\\s*\\)?\\s*(?:large[- ])?(?:loads?|customers?|users?|facilities)\\b", re.I)\n'
     'PER = re.compile(r"\\b(?:for each|for every|per)\\s*(?:~\\s*)?$", re.I)\n'
     'RESOURCE_NOUN = re.compile(r"(?:generat\\w*|solar|wind|batter\\w*|storage|nuclear|gas|turbines?|CCGTs?)\\s+(?:[\\w-]+\\s+)?"\n'
     '                           r"(?:projects?|facilit\\w*|plants?)\\b", re.I)\n'
     'LESS = re.compile('),
    ('    if REACH.search(before):',
     '    if PER.search(before):  # "~$250M of transmission network upgrades for each 1 GW" (FirstEnergy)\n'
     '        return False, "a rate per quantity of load, not load stated"\n'
     '    if REACH.search(before):'),
    ('    nb, lb = list(NOT_LOAD.finditer(near_before)), list(LOAD.finditer(near_before))',
     '    if RESOURCE_NOUN.search(" ".join(re.findall(r"[A-Za-z&\'-]+", before)[-6:])):\n'
     '        return False, "not load: a resource project"  # "Proposed battery storage project up to 500 MW" (Exelon)\n'
     '    nb, lb = list(NOT_LOAD.finditer(near_before)), list(LOAD.finditer(near_before))'),
]
for old, new in EDITS:
    n = src.count(old)
    if n != 1:
        sys.exit(f"found {n} times, nothing written: {old[:80]}")
    src = src.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(src)
print(f"{len(EDITS)} mends written to {os.path.relpath(P)}")
