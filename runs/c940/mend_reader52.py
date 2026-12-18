"""Chain 940 (session 26023): mend 52 of runs/c925/large_load_rows.py, from the "under agreement" rows over 5 GW read
whole (runs/c940/big_agreed_read.out).
1. CenterPoint's release of 23 April 2026: "Announces 12.2 gigawatts of firmly committed industrial load at Houston
   Electric, expecting 8 gigawatts of data center load to be energized by 2029": the 8 GW took "committed" from the
   figure before it. An expected figure does not take the stage of the figure before it (the release's other sentence,
   "increased its data center load forecast, now expecting to energize 8 gigawatts", is already not stated).
2. FirstEnergy's deck of 30 July 2025: "Pipeline Contracted 5,650 14,365 MW Contracted represents a contract to
   construct facilities": a chart's legend of two stage labels and then bare figures. The words cannot say which label
   is which figure's (the deck's bars say 14,365 is the pipeline: 3,235 + 11,130), so a figure right after a legend of
   two stage labels is not stated.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader52.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        if stage_basis == "the figure before it" and re.search(r"\\bload forecast\\b[^.;]{0,40}$", before, re.I):\n',
     '        if stage_basis == "the figure before it" and re.search(r"(?:\\bload forecast\\b[^.;]{0,40}|\\bexpecting\\s+(?:approximately\\s+|about\\s+|~\\s*)?)$", before, re.I):  # mend 52: "expecting 8 gigawatts"\n'),
    ('        if re.search(r"\\bCurrent plan includes:?\\s+Data center load of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n',
     '        if re.search(r"\\b(?:Pipeline|Contracted|Committed|Under [Cc]onstruction|Energized|Signed)\\s+(?:Pipeline|Contracted|Committed|Under [Cc]onstruction|Energized|Signed)\\s+(?:[\\d,.]+\\s+)*$", before):\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (mend 52): a chart legend of two stage labels, then bare figures\n'
     '        if re.search(r"\\bCurrent plan includes:?\\s+Data center load of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 52: {len(EDITS)} edits")
