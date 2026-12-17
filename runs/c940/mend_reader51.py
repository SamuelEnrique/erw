"""Chain 940 (session 26023): mend 51 of runs/c925/large_load_rows.py, from the "asked" rows over 10 GW read whole
(runs/c940/big_asked_read.out). Oncor's earnings release (8-K, exhibit 99.1) of 7 May 2026: "On April 1, 2026, Oncor submitted 122 gigawatts of large
load forecast data and 5.2 gigawatts of medium load forecast data through 2036 for inclusion in the Electric
Reliability Council of Texas' 2026 Regional Transmission Plan": the 122 GW read as asked from "submitted"; the 5.2 GW
of the same sentence read not stated. Forecast data a utility submits to a planner is a forecast, not a request: when
the stage word is "submitted" and the figure's own words name forecast data, the figure is not stated.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader51.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        if re.search(r"\\bgrowing from [\\d,.]+ to\\s*$", before, re.I) and stage_basis == "the sentence before":\n',
     '        if cls == "asked" and stage_words.lower() == "submitted" and re.match(r"\\s*(?:of\\s+)?(?:[\\w-]+\\s+){0,3}forecast data\\b", after, re.I):\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (mend 51): forecast data submitted to a planner\n'
     '        if re.search(r"\\bgrowing from [\\d,.]+ to\\s*$", before, re.I) and stage_basis == "the sentence before":\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 51: {len(EDITS)} edits")
