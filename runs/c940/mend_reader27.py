"""Chain 940 (session 26023): mend 27 of runs/c925/large_load_rows.py, from the tenth eye read (runs/c940/eye10/, seed
94010, on table26). Three narrow rules:
- "New & Expanding Load YTD 2022 ~200 MW >80 agreements Gotion Global EV Battery Manufacturer" (CMS, D41): the figure
  of new load is load; "Battery" names the next customer, not a resource;
- "approximately 4 GW of additional peak demand through 2032" (PPL, D38): an added peak is load, not a peak (the rule
  the reader's own note states: "an added peak, is load");
- "increased its data center load forecast, now expecting to energize 8 gigawatts" (CenterPoint, K7): a forecast does
  not take the stage of the figure before it ("12 gigawatts of firmly committed industrial load").
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader27.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    mw, where = words\n',
     '    if re.search(r"\\bNew (?:&|and) Expanding Load\\b[^.;]{0,30}$", before, re.I):\n'
     '        return True, ""  # session 26023 (eye10 D41): "New & Expanding Load YTD 2022 ~200 MW" (CMS)\n'
     '    if re.match(r"\\s*(?:\\(\\s*(?:MW|GW)s?\\s*\\)\\s*)?of (?:additional|incremental|new) peak (?:demand|load)\\b", after, re.I):\n'
     '        return True, ""  # session 26023 (eye10 D38): "4 GW of additional peak demand" is added load (PPL)\n'
     '    mw, where = words\n'),
    ('            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (T19, T20): a forecast (CenterPoint)\n',
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (T19, T20): a forecast (CenterPoint)\n'
     '        if stage_basis == "the figure before it" and re.search(r"\\bload forecast\\b[^.;]{0,40}$", before, re.I):\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (eye10 K7): "load forecast, now expecting to energize 8 gigawatts"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 27: {len(EDITS)} edits")
