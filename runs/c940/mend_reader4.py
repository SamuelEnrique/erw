"""Chain 940 (session 26007): Part A's fourth round of mends to runs/c925/large_load_rows.py, from the second eye read
(runs/c940/eye2/: a fresh 60 kept rows and 60 dropped sentences, seed 9402). Each must be found exactly once, or nothing
is written. Tests: tests/test_session26007_c940_mends.py. Run once.
"""
import os
import sys

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
src = open(P, encoding="utf-8").read()
EDITS = [
    # asked: negotiations and discussions (DTE's "~3 GW in late-stage negotiations", eye2 K20)
    ('    ("asked", r"requests?|requested|requesting|seeking|inquir\\w+|pipeline|interest|',
     '    ("asked", r"requests?|requested|requesting|seeking|inquir\\w+|pipeline|interest|negotiat\\w+|discussions|'),
    # load words: an owner's "interests" are not interest; "requirement" only of load, power, energy or service (eye2 K34, K55)
    ('pipeline|campus|facilit|requirement|"\n                  r"interest|opportunit|',
     'pipeline|campus|facilit|(?:load|power|energy|service|electric) requirements?|"\n                  r"\\binterest\\b|opportunit|'),
    # not load: backlogs of projects, combined heat and power, TEEEF units, charging capacity (eye2 K44, K26, K10, K39, K1)
    ('r"threshold|minimum|demand response|\\bCCGTs?\\b|\\bRFPs?\\b|requests? for proposals", re.I)',
     'r"threshold|minimum|demand response|\\bCCGTs?\\b|\\bRFPs?\\b|requests? for proposals|backlog|"\n'
     '                      r"combined heat and power|\\bCHP\\b|\\bTEEEF\\b|emergency (?:electric )?energy facilit\\w*|charging", re.I)'),
    # a system's peak, in prose or on a slide (eye2 K22, K25, K31, K43, K58)
    ('PEAK = re.compile(r"\\bpeak (?:load|demand)\\s+(?:is\\s+|was\\s+)?(?:to reach|of|reached|reaching|at|to)\\s*(?:approximately|about|nearly|over|more than|~)?\\s*$", re.I)',
     'PEAK = re.compile(r"\\bpeak (?:system )?(?:load|demand)\\s*(?:(?:is|was)\\s+)?(?:(?:to reach|of|reached|reaching|at|to)\\s*)?"\n'
     '                  r"(?:approximately|about|nearly|over|more than|~)?\\s*$", re.I)\n'
     'PEAK_AFTER = re.compile(r"\\s*(?:\\S+\\s+){0,2}?(?:Current |Forecasted |Projected )?Peak (?:Load|Demand)\\b")\n'
     'RUN_GAP = re.compile(r"[\\s~\\\'E\\d]{0,16}")  # between two figures of one slide row: years, "E", "~"\n'
     'EXTRA_LARGE = re.compile(r"(?:projects?|customers?|users?|loads?|facilit\\w+) of (?:over|above|more than|greater than)\\s*$", re.I)'),
    ('    if THRESH_GT.search(before) or THRESH_BAND.search(before) or THRESH_PAREN.search(before) or THRESH_WORD.search(before) \\\n'
     '            or THRESH_PLUS.match(after):',
     '    if THRESH_GT.search(before) or THRESH_BAND.search(before) or THRESH_PAREN.search(before) or THRESH_WORD.search(before) \\\n'
     '            or THRESH_PLUS.match(after) or (EXTRA_LARGE.search(before) and re.match(r"\\s*[.)]?\\s*$", after)):\n'
     '        # session 26007: "future extra-large projects of over 25 MW." (APS, eye2 K30)'),
    ('    if pk and not re.search(',
     '    if PEAK_AFTER.match(after) and not re.search(r"data[- ]cent|large[- ]load", before[-40:], re.I):\n'
     '        return False, "a peak, not large load"  # "~42GW Current Peak Load" (CenterPoint\'s slides)\n'
     '    if pk and not re.search('),
    # a run of figures on one slide row shares a peak (CenterPoint's "~21GW ~31GW ~42GW Current Peak Load")
    ('    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]\n',
     '    for _ in range(2):  # session 26007: a figure beside a peak in the same slide row is a peak too, both ways\n'
     '        for i in range(len(figs)):\n'
     '            for j in (i - 1, i + 1):\n'
     '                if 0 <= j < len(figs) and judged[j][1] == "a peak, not large load" and judged[i][1] != "a peak, not large load" and \\\n'
     '                        RUN_GAP.fullmatch(s[min(figs[i].end(), figs[j].end()):max(figs[i].start(), figs[j].start())]):\n'
     '                    judged[i] = (False, "a peak, not large load", judged[i][2])\n'
     '    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]\n'),
    # in service in the future: "Energized by 2029", "Energized in 2029+" (eye2 K52)
    ('    if STAGES[1][1].fullmatch(mm.group(0)) and FOR_LINES.search(text[mm.end():]):\n        return True\n',
     '    if STAGES[1][1].fullmatch(mm.group(0)) and FOR_LINES.search(text[mm.end():]):\n        return True\n'
     '    fy = re.match(r"\\s+(by|in)\\s+(?:YE\\s*)?((?:19|20)\\d\\d)(\\+)?", text[mm.end():mm.end() + 20], re.I)\n'
     '    if STAGES[0][1].fullmatch(mm.group(0)) and fy and (fy.group(1).lower() == "by" or fy.group(3) or int(fy.group(2)) > _FILED[0]):\n'
     '        return True  # session 26007: "~5GWs Energized by 2029" is not in service yet\n'),
    ('def negated(text, mm):',
     '_FILED = [0]  # the year of the filing being read (set by rows_of), for words of service dated after it\n\n\n'
     'def negated(text, mm):'),
    ('    figs = list(FIG.finditer(s))\n    kind = text_kind(s)\n',
     '    figs = list(FIG.finditer(s))\n    kind = text_kind(s)\n'
     '    _FILED[0] = int(rec["filed"][:4]) if re.match(r"\\d{4}", rec.get("filed", "")) else 9999\n'),
    # dates: not of a deal, a plan's span of years, or another clause far after the figure (eye2 K24, K47, K13)
    ('                         r"received|submitted|launched|completed)\\b[^.,;]{0,30}$", after[:dm.start()], re.I):',
     '                         r"received|submitted|launched|completed|close|closing|deal|sign|signing|target\\w*)\\b[^.,;]{0,30}$", after[:dm.start()], re.I):'),
    ('            if after[dm.end():dm.end() + 6] == " alone" or',
     '            if dm.start() > 120 or re.match(r"\\s*[-\\u2013]\\s*\\d", after[dm.end():dm.end() + 4]):\n'
     '                continue  # session 26007: "in 2025-2029 capital plan" is a span; a date 120 characters on is another clause\'s\n'
     '            if after[dm.end():dm.end() + 6] == " alone" or'),
]
for old, new in EDITS:
    n = src.count(old)
    if n != 1:
        sys.exit(f"found {n} times, nothing written: {old[:90]}")
    src = src.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(src)
print(f"{len(EDITS)} mends written to {os.path.relpath(P)}")
