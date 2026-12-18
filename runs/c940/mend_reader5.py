"""Chain 940 (session 26008): the fifth round of mends to runs/c925/large_load_rows.py, from the third eye read
(runs/c940/eye3/, seed 9403; verdicts in runs/c940/verdicts.py). Each edit must match once.
    python -I runs/c940/mend_reader5.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    # under agreement: "7 GW of new load agreements signed" (eye3 K6), "~100 MW signed in 2025" (K38), "Large Load Contracts
    # totaling 13 gigawatts" (K33), "28 GW of new load backed by customer agreements" (K40), "approved agreement for a 110 MW"
    # (K39), "1 GW Google data center contract submitted to MPSC for approval" (K11: a signed contract, approval pending)
    (r'''                        r"(?:retail|power) supply agreements?"),''',
     r'''                        r"(?:retail|power) supply agreements?|"
                        # session 26008: eye read 3
                        r"(?:load|service|supply|customer) (?:agreements?|contracts?) (?:\w+ ){0,2}signed|\bsigned (?=in (?:19|20)\d\d|YTD)|"
                        r"large[- ]load contracts?|backed by (?:\w+ ){0,2}(?:agreements?|contracts?)|"
                        r"approved (?:\w+ )?(?:agreements?|contracts?)|data cent\w* contracts?"),'''),
    # thresholds: "new customers using 500 MWs or more" (eye3 K3, K19); "Load study requests of 500 MW+ in FE footprint" (K24)
    (r'''THRESH_NOUN = re.compile(r"(?:loads?|customers?|projects?|facilit\w+|requests?|sites?)\s+(?:(?:of|over|above|at|with)\s*)?$", re.I)''',
     r'''THRESH_NOUN = re.compile(r"(?:loads?|customers?|projects?|facilit\w+|requests?|sites?)\s+(?:(?:of|over|above|at|with|using|requiring|needing)\s*)?$", re.I)'''),
    (r'''            or THRESH_PLUS.match(after) or (EXTRA_LARGE.search(before) and re.match(r"\s*[.)]?\s*$", after)):''',
     r'''            or THRESH_PLUS.match(after) or (EXTRA_LARGE.search(before) and re.match(r"\s*[.)]?\s*$", after)) \
            or (re.match(r"\s*\+", after) and re.search(r"(?:requests?|stud(?:y|ies)|customers?|loads?) of\s*$", before, re.I)):'''),
    # not load: a generation developer's projects and backlog ("NextEra Energy Resources will have over 10.5 GW serving
    # technology and data center customers", eye3 K44; "PPA with a subsidiary of NextEra Energy Resources for the remaining
    # 103 MW", K17; "1,600 MW of new projects placed into service", K1); ownership of a plant ("760 MW Existing Ownership", K13)
    (r'''                      r"combined heat and power|\bCHP\b|\bTEEEF\b|emergency (?:electric )?energy facilit\w*|charging", re.I)''',
     r'''                      r"combined heat and power|\bCHP\b|\bTEEEF\b|emergency (?:electric )?energy facilit\w*|charging|"
                      r"NextEra Energy Resources|new projects placed (?:into|in) service|\bownership\b", re.I)'''),
    # "Our plans now include energy resources to serve approximately 2.1 gigawatts of contracted peak data center demand"
    # (eye3 D30): the peak of data centers is load
    (r'''NOT_LOAD = re.compile(r"generat\w*|solar|wind|batter\w*|storage|nuclear|natural gas|gas[- ]fired|combined[- ]cycle|combustion|"
                      r"turbine|plant|resources?|renewable|transmission capacity|transmission lines?|\bkV\b|peak|"''',
     r'''NOT_LOAD = re.compile(r"generat\w*|solar|wind|batter\w*|storage|nuclear|natural gas|gas[- ]fired|combined[- ]cycle|combustion|"
                      r"turbine|plant|resources?(?! to serve)|renewable|transmission capacity|transmission lines?|\bkV\b|peak(?! data[- ]cent)|"'''),
    # load: "increasing the service provided from 225 MW to 350 MW" (eye3 D15); "a capacity commitment ... increasing to
    # 300 MW" (D43)
    (r'''                  r"\binterest\b|opportunit|\bprojects?\b|growth|LC&I|commercial and industrial", re.I)''',
     r'''                  r"\binterest\b|opportunit|\bprojects?\b|growth|LC&I|commercial and industrial|service provided|capacity commitment", re.I)'''),
    # another body's: the combined company of a merger announced (NextEra and Dominion, 18 May 2026: eye3 K16, K36, K48)
    (r'''                   r"across the (?:country|United States|U\.S\.)|in the United States|U\.S\. data cent)", re.I)''',
     r'''                   r"across the (?:country|United States|U\.S\.)|in the United States|U\.S\. data cent|"
                   r"the combined company|NextEra Energy \+ Dominion|Combining the coast-to-coast)", re.I)'''),
    # "expect 1.5 GW to be contracted in the next two weeks" (eye3 K53): an agreement to come is not one made
    (r'''        return True  # session 26007: "~5GWs Energized by 2029" is not in service yet
''',
     r'''        return True  # session 26007: "~5GWs Energized by 2029" is not in service yet
    if STAGES[1][1].fullmatch(mm.group(0)) and re.search(r"\b(?:to be|expect(?:ed|s)? to)\s+$", pre, re.I):
        return True  # session 26008
'''),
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
