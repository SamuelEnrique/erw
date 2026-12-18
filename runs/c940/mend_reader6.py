"""Chain 940 (session 26009): the sixth round of mends to runs/c925/large_load_rows.py, from the fourth eye read
(runs/c940/eye4/, seed 9404; verdicts in runs/c940/verdicts.py). Each edit must match once.
    python -I runs/c940/mend_reader6.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    # under agreement: "with over 2GWs under agreement" (eye4 K16), "15 gigawatts (GW) of new load commitments signed" (K27),
    # "we reached an agreement to serve a data center campus" (K52), "we have reached an agreement with a new data center" (K47)
    (r'''                        r"(?:load|service|supply|customer) (?:agreements?|contracts?) (?:\w+ ){0,2}signed|''',
     r'''                        r"(?:load|service|supply|customer) (?:agreements?|contracts?|commitments?) (?:\w+ ){0,2}signed|"
                        r"under agreement|reached an agreement|'''),
    # another body's: a forecast verb within three words of the body ("ERCOT's long-term load forecast"), not a slide's
    # "ERCOT verification & Expected" (eye4 K31) or "PJM's 2025 Open Window 1 and expect" (K56); and not "NextEra Energy +
    # Dominion Energy", a slide's footer under Dominion's own figures (K25)
    (r'''                   r"\b[^.;]{0,40}?\b(?:forecast|project|estimat|expect|report|predict|anticipat)\w*|according to|nationwide|nationally|"''',
     r'''                   r"(?:'s)?\s+(?:[\w-]+\s+){0,3}?(?:forecast|project|estimat|expect|report|predict|anticipat)\w*|according to|nationwide|nationally|"'''),
    (r'''                   r"the combined company|NextEra Energy \+ Dominion|Combining the coast-to-coast)", re.I)''',
     r'''                   r"the combined company|Combining the coast-to-coast)", re.I)'''),
    # load kind: "new data centers and other large load customers" (eye4 K23, K48), "Pipeline Data Centers Manufacturing"
    # (K58): both kinds in the figure's words
    (r'''    for side, t in (("after", after[:100]), ("before", before[-100:])):
        if NONDC.search(t):''',
     r'''    for side, t in (("after", after[:100]), ("before", before[-100:])):
        nd, dc = NONDC.search(t), DC.search(t)
        if nd and dc and not nd.group(0).lower().startswith("non"):  # session 26008
            return f"data centers and other load (the words {side} it)"
        if NONDC.search(t):'''),
    # stage: a slide's next bullet that begins with a figure is another item ("2024 Data Center Peak load 160MW+ • 9 large
    # load studies >500MW", eye4 K22, K33)
    (r'''    cut_a = [mm.start() for mm in SEP.finditer(after)] if next_fig else []''',
     r'''    nb = re.search("(?:" + BULLET.pattern + r")(?=\s*[\d~+$])", after)  # session 26009
    if nb:
        after = after[:nb.start()]
    cut_a = [mm.start() for mm in SEP.finditer(after)] if next_fig else []'''),
    # peaks: a slide's axis between the figures and "Current Peak Load" (eye4 K15); "Oncor's prior system peak of 31.4 GW"
    # (K32)
    (r'''PEAK_AFTER = re.compile(r"\s*(?:\S+\s+){0,2}?(?:Current |Forecasted |Projected )?Peak (?:Load|Demand)\b")''',
     r'''PEAK_AFTER = re.compile(r"\s*(?:[-\d.,\s~]*\s)?(?:\S+\s+){0,2}?(?:Current |Forecasted |Projected )?Peak (?:Load|Demand)\b")
PEAK2 = re.compile(r"\b(?:system|record|all-time) peak(?: (?:load|demand))?\s*(?:(?:is|was)\s+)?(?:of|at|to|reached)?\s*"
                   r"(?:approximately|about|nearly|over|more than|~)?\s*$", re.I)'''),
    (r'''    pk = PEAK.search(before)''',
     r'''    pk = PEAK.search(before) or PEAK2.search(before)'''),
    # thresholds: "speculative high-density load customers of less than 20 MW" (eye4 K45); a change: "customer actions
    # reduced electricity demand by 109 MW" (K21)
    (r'''    if LESS.search(before):''',
     r'''    if re.search(r"(?:customers?|loads?|users?|facilit\w+) (?:of )?(?:less|fewer|smaller) than\s*$", before, re.I):
        return False, "a threshold, not load"  # session 26009
    if re.search(r"\b(?:reduced|lowered|cut|curtailed|decreased)\b[^.;]{0,30}\bby\s*(?:approximately |about |~)?$", before, re.I):
        return False, "a change from an earlier figure"  # session 26009
    if LESS.search(before):'''),
    # a total of stages: "pipeline grew ... to approximately 35.3 GW in advanced stages of planning, including 11.4 GW under
    # signed electric service agreements" (eye4 K43), "Over 7GWs of projected data center demand through 2033, with over
    # 2GWs under agreement" (K6), "+3,000MW, with +1,200MW under agr[eement]" (K39); and the first of a range shares the
    # second's reason ("27 megawatt ("MW") to 32 MW temporary emergency electric energy facilities", K9)
    (r'''    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]
    for i, m in enumerate(figs):''',
     r'''    for i in range(len(figs) - 1):  # session 26009
        gap = s[figs[i].end():figs[i + 1].start()]
        if judged[i][0] and re.fullmatch(r"[^.;]{0,90}?\b(?:including|with|of which)\s+(?:over\s+|approximately\s+|about\s+|nearly\s+|~\s*|\+\s*)?", gap, re.I) \
                and re.match(r"\s*(?:[\w-]+\s+){0,2}?(?:under (?:signed|agreement|agr|construction|contract)|contracted|signed|executed)",
                             s[figs[i + 1].end():figs[i + 1].end() + 60], re.I):
            judged[i] = (False, "a total of stages (the filing's), its parts given beside it", judged[i][2])
        if judged[i][0] and judged[i + 1][1].startswith("not load") and re.fullmatch(r"\s*(?:\([^)]{0,8}\)\s*)?(?:to|-|\u2013)\s*", gap):
            judged[i] = (False, judged[i + 1][1], judged[i][2])
    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]
    for i, m in enumerate(figs):'''),
]
s = open(P, encoding="utf-8").read()
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit not applied: {n} matches for {old[:80]!r}")
    s = s.replace(old, new)
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)
print(f"{len(EDITS)} edits applied")
