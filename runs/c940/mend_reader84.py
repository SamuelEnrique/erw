"""Mend 84 (session 26023, stages carried across an item boundary, runs/c940/inherit_across.out I3). DTE's deck of 30
April 2026: "1.4 GW Oracle data center approved and moving forward; executed 1 GW agreement with Google". The 1 GW
took "approved and moving forward" from the Oracle figure before it, because no stage pattern reads "executed" before
a figure with "agreement" after it. A figure between "executed" (or "signed") and "agreement", "contract" or "ESA"
has its own stage words: under agreement, from the sentence; the words are kept as written ("executed 1 GW
agreement"), so verify_rows.py finds them again (a first draft kept "executed ... agreement" and verify refused 5 rows;
nothing was written)."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    lr = re.match(r"\\s*((?:(?:Studied Load|Energized)\\b\\s*){2,})", before)
''',
    '''    if "under agreement" not in exclude:  # session 26023 (mend 84): "executed 1 GW agreement with Google"
        ex = re.search(r"\\b(executed|signed)\\s+(?:an?\\s+)?(?:~\\s*|approximately\\s+|about\\s+)?$", before, re.I)
        ag = re.match(r"\\s*(?:\\(\\s*(?:GW|MW)s?\\s*\\)\\s*)?(?:(?:data[- ]center|electric service|energy|power|customer)\\s+)?(agreements?|contracts?|ESAs?)\\b", after, re.I)
        if ex and ag:
            lit = ag.group(1)
            if pos is not None:  # the words as written, figure included, so they can be found again in the sentence
                a1 = s.find(after, pos)
                span = s[pos - (len(before) - ex.start()):a1 + ag.end()] if a1 >= 0 else ""
                if span.startswith(ex.group(1)) and span.endswith(ag.group(1)):
                    lit = span
            return "under agreement", lit, "the sentence"
    lr = re.match(r"\\s*((?:(?:Studied Load|Energized)\\b\\s*){2,})", before)
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 84 applied")
