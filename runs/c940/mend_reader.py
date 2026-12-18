"""Chain 940 (session 26002): Part A's mends to runs/c925/large_load_rows.py, from the eye read of 60 kept rows and 60
dropped sentences (runs/c940/eye/). Each replacement must be found exactly once, or nothing is written. Each mend has a
test in tests/test_session26002_c940_mends.py. Run once: python -I runs/c940/mend_reader.py
"""
import os
import sys

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
src = open(P, encoding="utf-8").read()
EDITS = [
    # in service: "began to provide power for Applied Digital's data center" (MDU's 10-Q, eye read K30)
    ('r"now serv(?:e|es|ing)|',
     'r"now serv(?:e|es|ing)|began (?:to )?(?:provide|providing|serve|serving|deliver\\w*) (?:power|service|electricity)|'),
    # under agreement: approved contracts (DTE, K51), retail and power supply agreements (AES, D18)
    ('r"under contract|\\bcommitted|under construction|agreement to serve|not yet (?:served|energized|in service)"),',
     'r"under contract|\\bcommitted|under construction|agreement to serve|not yet (?:served|energized|in service)|"\n'
     '                        # session 26002: "approved and moving forward" (DTE, K51), "retail supply agreement" (AES, D18)\n'
     '                        r"approved and (?:in plan|moving forward)|(?:agreements?|contracts?|ESAs?) (?:\\w+ ){0,3}approved|"\n'
     '                        r"(?:retail|power) supply agreements?"),'),
    # asked: non-binding agreements (DTE, K46); a proposed campus (Samuel's ruling on AEP's Piketon campus)
    ('r"eligible|submitted"),',
     'r"eligible|submitted|non-?binding (?:\\w+ ){0,2}agreements?|"\n'
     '              r"proposed(?= (?:[\\d.,]+\\s*(?:MW|GW|megawatts?|gigawatts?)|data|campus|project|facilit|load))"),'),
    # load words: inquiries (PSE&G's "These inquiries grew to over 9,400 megawatts", D39)
    ('LOAD = re.compile(r"\\bload\\b|loads\\b|demand|data[- ]cent|',
     'LOAD = re.compile(r"\\bload\\b|loads\\b|(?<!-)\\bdemand(?! response)|inquir\\w*|data[- ]cent|'),
    # not load: demand response is a resource (Avista's "40 MW demand response", K7)
    ('r"threshold|minimum", re.I)',
     'r"threshold|minimum|demand response", re.I)'),
    # not data centers: "Oil + Gas 5 GW" (Sempra's slide, K34)
    ('NONDC = re.compile(r"non-?\\s?data[- ]?cent\\w*|',
     'NONDC = re.compile(r"non-?\\s?data[- ]?cent\\w*|oil\\s*(?:\\+|&|and)\\s*gas|'),
    # denied stage words: "non-binding agreements" are not binding ones (K46)
    ('NEG = re.compile(r"\\b(?:without|absent|lacking|not (?:yet )?(?:have |under |in )?)\\s*(?:any |a |an )?$", re.I)',
     'NEG = re.compile(r"(?:\\b(?:without|absent|lacking|not (?:yet )?(?:have |under |in )?)\\s*(?:any |a |an )?|\\bnon-?\\s*)$", re.I)\n'
     '# session 26002 (Samuel\'s ruling on AEP\'s Piketon campus, 10-Q of 28 October 2026): agreements to build transmission\n'
     '# lines are not agreements for service; their words are not the load\'s stage\n'
     'FOR_LINES = re.compile(r"^[^.;]{0,80}?\\btransmission lines?\\b", re.I)'),
    ('    return bool(NEG.search(pre)) or (bool(FUTURE.search(pre)) and bool(STAGES[0][1].fullmatch(mm.group(0))))',
     '    if STAGES[1][1].fullmatch(mm.group(0)) and FOR_LINES.search(text[mm.end():]):\n'
     '        return True\n'
     '    return bool(NEG.search(pre)) or (bool(FUTURE.search(pre)) and bool(STAGES[0][1].fullmatch(mm.group(0))))'),
    # the sentence-wide fallback: stage words more than 250 characters from the figure are not its own (CenterPoint, K55)
    ('            and (pos is None or all(abs(mm.start() - pos) < abs(mm.start() - o) for o in others))]',
     '            and (pos is None or all(abs(mm.start() - pos) < abs(mm.start() - o) for o in others))\n'
     '            and (pos is None or abs(mm.start() - pos) <= 250)]  # session 26002'),
    # is_load: thresholds, earlier values, changes, subtractions, peaks, sensitivities, generation's reach
    ('def is_load(words, before, after):',
     'THRESH_GT = re.compile(r"(?:stud(?:y|ies)|loads?|customers?|requests?|projects?|sites?|facilit\\w+)\\s*(?:>|>=|\\u2265)\\s*$", re.I)\n'
     'THRESH_BAND = re.compile(r"\\bbetween\\s+[\\d.,]+\\s*(?:MWs?|GWs?|megawatts?|gigawatts?)?\\s*(?:and|to|-)\\s*$", re.I)\n'
     'EARLIER_FROM = re.compile(r"\\bfrom\\s+(?:(?:our|the|its|a)\\s+)?(?:previously\\s+\\w+\\s+)?(?:[\\w&-]+\\s+){0,3}?(?:of\\s+)?"\n'
     '                          r"(?:more than|over|approximately|about|nearly|~)?\\s*$", re.I)\n'
     'LESS = re.compile(r"\\bless\\s+(?:approximately\\s+|about\\s+|~\\s*)?$", re.I)\n'
     'PEAK = re.compile(r"\\bpeak (?:load|demand)\\s+(?:is\\s+|was\\s+)?(?:to reach|of|reached|reaching|at|to)\\s*(?:approximately|about|nearly|over|more than|~)?\\s*$", re.I)\n'
     'SENSITIVITY = re.compile(r"^\\s*(?:=|(?:\\(\\s*(?:MW|GW)s?\\s*\\)\\s*)?of (?:new |incremental |additional )?(?:data center )?load "\n'
     '                         r"(?:reduces|provides|would|could|lowers|drives|equals|creates))", re.I)\n'
     'REACH = re.compile(r"(?:capable of|able to|sufficient to|enough to)\\s+(?:support|serv)\\w*\\s+(?:about|approximately|up to|~)?\\s*$", re.I)\n'
     'GROWTH_OF = re.compile(r"\\b(?:load|demand|sales) growth of\\s*(?:approximately|about|~|over|more than|nearly|up to)?\\s*$", re.I)\n'
     'ADD_BEFORE = re.compile(r"\\b(?:to add|adding|add|adds|will add|would add)\\s+(?:an?\\s+)?(?:incremental|additional)?\\s*"\n'
     '                        r"(?:up to\\s+|approximately\\s+|about\\s+|over\\s+)?$", re.I)\n'
     'RANGE_LOW = re.compile(r"(?<![\\d.,])(\\d+(?:\\.\\d+)?)\\s*[-\\u2013]\\s*~?$")\n'
     '\n'
     '\n'
     'def is_load(words, before, after, prev=False):'),
    ('    if (THRESH_AFTER.match(after) and THRESH_NOUN.search(before)) or THRESH_BEFORE.search(before) or \\',
     '    # session 26002: "studies >500MW" (K24, K37), "loads between 5 and 49 megawatts" (K42)\n'
     '    if THRESH_GT.search(before) or THRESH_BAND.search(before):\n'
     '        return False, "a threshold, not load"\n'
     '    if LESS.search(before):  # "ESA of 10.4 GW ..., less ~6 GW coincident demand" (K28)\n'
     '        return False, "a figure the filing subtracts"\n'
     '    if REACH.search(before):  # "generation additions ... capable of supporting about 2.4 GW of this demand" (K16)\n'
     '        return False, "what generation can serve, not load"\n'
     '    if SENSITIVITY.match(after):  # "+1 GW of new load reduces the average customer ... CAGR" (K4)\n'
     '        return False, "a sensitivity (what a quantity of load would do), not load stated"\n'
     '    pk = PEAK.search(before)\n'
     '    if pk and not re.search(r"data[- ]cent|large[- ]load|customer|additional|incremental", before[max(0, pk.start() - 40):pk.start() + 5], re.I):\n'
     '        return False, "a peak, not large load"  # "ERCOT forecasts Permian Basin peak load to reach 26.4 GW" (K31)\n'
     '    if (prev or re.match(r"\\s*(?:\\+\\s*)?(?:[\\w&-]+\\s+){0,4}to\\s", after)) and EARLIER_FROM.search(before):\n'
     '        return False, "an earlier value the filing compares with"  # "to 3 GW+ ... from 1 GW+" (K17, K19)\n'
     '    if re.search(r"\\+\\s*$", before) and re.match(r"\\s*(?:\\(\\s*(?:MW|GW)s?\\s*\\)\\s*)?since\\b", after, re.I):\n'
     '        return False, "a change from an earlier figure"  # "+500 MW since 1Q26" (K20)\n'
     '    if (THRESH_AFTER.match(after) and THRESH_NOUN.search(before)) or THRESH_BEFORE.search(before) or \\'),
    ('    if re.search(r"(?:\\bsince\\b[^().]{0,30}\\(\\s*~?|',
     '    if re.search(r"(?:\\bsince\\b[^()]{0,30}\\(\\s*~?|'),  # "since Nov. 2025 (11.7 GW)" (K27, K45)
    ('    if CHANGE_BEFORE.search(before) or (re.search(',
     '    if GROWTH_OF.search(before) and DATE.match(after.lstrip(" ,")):\n'
     '        return True, ""  # "estimated total load growth of 2.9 gigawatts by 2030" (D37): load to come, by a date\n'
     '    if CHANGE_BEFORE.search(before) or (re.search('),
    ('    if LOAD.search(before + " " + after) and not NOT_LOAD.search(before + " " + after):',
     '    near = before[-80:] + " " + after[:80]  # session 26002: words 80 characters about it (AES\'s PPA backlog, D18)\n'
     '    if LOAD.search(near) and not NOT_LOAD.search(near):'),
    # rows_of: prev flag, additions with the sentence's key, range qualifier, request-then-approved, dates of changes
    ('        ok, why = is_load(words, before, after)',
     '        ok, why = is_load(words, before, after, prev=i > 0)\n'
     '        if not ok and why == "no load word beside the figure" and ADD_BEFORE.search(before) and \\\n'
     '                not NOT_LOAD.search(" ".join(re.findall(r"[A-Za-z&\'-]+", after)[:6])) and \\\n'
     '                (textutil.KEY.search(s) or textutil.KEY.search(ctx)):\n'
     '            ok, why = True, ""  # "This site has the potential to add an incremental 2.2 GWs" (D34), the paragraph names the campus'),
    ('        qual = (q.group(1) + (" (+)" if m.group(2) else "")) if q else ("+" if m.group(2) else "")',
     '        qual = (q.group(1) + (" (+)" if m.group(2) else "")) if q else ("+" if m.group(2) else "")\n'
     '        rl = RANGE_LOW.search(before)\n'
     '        if rl and not re.fullmatch(r"(?:19|20)\\d\\d", rl.group(1)):  # session 26002: "5-6 GW" (DTE, K18): the row is the upper figure; the range is said\n'
     '            qual = (qual + "; " if qual else "") + f"range from {rl.group(1)} (the upper figure taken)"'),
    ('        prev_stage = (cls, stage_words, stage_basis)',
     '        if cls == "asked" and re.fullmatch(r"requests?", stage_words, re.I) and re.search(r"agreement\\s+$", before[:before.rfind(stage_words)] if stage_words in before else "") \\\n'
     '                and re.search(r"\\b(?:was|were) approved\\b", after):\n'
     '            cls, stage_words = "under agreement", "approved"  # "an electric service agreement request ..., which was approved" (MDU, K2)\n'
     '        prev_stage = (cls, stage_words, stage_basis)'),
    ('                continue  # "approved by the PUCT in 2026" dates an event, not a service',
     '                continue  # "approved by the PUCT in 2026" dates an event, not a service\n'
     '            if after[dm.end():dm.end() + 6] == " alone" or re.search(r"\\b(?:increased|grew|rose|declined|decreased)\\b[^.;]{0,40}$", after[:dm.start()], re.I):\n'
     '                continue  # "increased by ~50% in 2025 alone" dates a change, not a service (CenterPoint, K14)'),
]
for old, new in EDITS:
    n = src.count(old)
    if n != 1:
        sys.exit(f"found {n} times, nothing written: {old[:90]}")
    src = src.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(src)
print(f"{len(EDITS)} mends written to {os.path.relpath(P)}")
