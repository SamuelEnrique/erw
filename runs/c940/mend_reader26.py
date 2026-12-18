"""Chain 940 (session 26023): mend 26 of runs/c925/large_load_rows.py, from reading the figure each parent shows per
stage (the latest filing's largest single figure: 78 of table25, runs/c940/top_read.csv; 17 not right). Narrow rules
for 9 of them:
- "Seizing growth opportunities with a total of 7.6 GW of economic development projects secured under Electric Service
  Agreements" (Duke) and "load growth opportunities based on the 2.8 gigawatts of demand ... under electric service
  agreements" (Ameren): "opportunities" followed by "with" or "based on" is a heading's word, not the figure's stage;
- "450 MW Onlineb" (CMS, a footnote letter on the word): "Online" just after a figure is in service;
- "Study Load: 75 MW ramping to 150 MW" (NorthWestern): a label of the load's size, not a study; each entry of that
  slide gives its stage after "Agreement Status:", and those words decide (the furthest stage named: "Letter of Intent +
  Development Agreement" is under agreement);
- "2030E load growth remains at 14 GWs" and "totals 14 GWs" (CenterPoint): a forecast, so not stated;
- "CECONY 12,610 MW" under "Electric Projected Hourly Peak Demand" (Con Edison): a peak;
- "customers adding load in excess of 75 MWs" (Evergy): a threshold;
- "$270/MW-Day 3,500 MW*" (PSEG's capacity auction): a quantity of capacity cleared, not load.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader26.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('                   r"(?:came|brought) online|(?:is|are|currently|now|already) online|operational"),\n',
     '                   r"(?:came|brought) online|(?:is|are|currently|now|already) online|operational|"\n'
     '                   r"(?:^\\s*|(?<=MW ))online[a-d]?\\b"),  # session 26023 (top_read T18: "450 MW Onlineb", CMS: the word just after the figure)\n'),
    ('        return True  # session 26023 (eye7 K41): "progress toward definitive agreements" (Black Hills)\n',
     '        return True  # session 26023 (eye7 K41): "progress toward definitive agreements" (Black Hills)\n'
     '    if re.match(r"opportunit", mm.group(0), re.I) and re.match(r"\\s+(?:with|based on)\\b", text[mm.end():mm.end() + 12], re.I):\n'
     '        return True  # session 26023 (top_read T6, T32): "growth opportunities with a total of 7.6 GW ... secured under ESAs"\n'
     '    if re.fullmatch(r"stud(?:y|ies|ied)", mm.group(0), re.I) and re.match(r"\\s+Load\\s*:", text[mm.end():mm.end() + 10]):\n'
     '        return True  # session 26023 (T53): "Study Load: 75 MW" labels a size (NorthWestern)\n'),
    ('        return False, "an earlier value the filing compares with"  # session 26023 (W14: "nearly double the current 24 GW")\n',
     '        return False, "an earlier value the filing compares with"  # session 26023 (W14: "nearly double the current 24 GW")\n'
     '    if re.search(r"\\bload in excess of\\s*$", before, re.I):\n'
     '        return False, "a threshold, not load"  # session 26023 (top_read T35: "adding load in excess of 75 MWs", Evergy)\n'
     '    if re.search(r"/MW-Day\\s*$", before, re.I):\n'
     '        return False, "not load: capacity cleared in an auction"  # session 26023 (T70: "$270/MW-Day 3,500 MW", PSEG)\n'
     '    if re.search(r"\\bProjected (?:Hourly )?Peak (?:Day )?Demand\\b[^.;]{0,120}$", before, re.I):\n'
     '        return False, "a peak, not large load"  # session 26023 (T25: "Projected Hourly Peak Demand CECONY 12,610 MW")\n'),
    ('        # (after prev_stage: the next figure does not take this stage, "~3 GW" of further opportunities)\n',
     '        # (after prev_stage: the next figure does not take this stage, "~3 GW" of further opportunities)\n'
     '        if re.search(r"\\b20\\d\\dE? load growth (?:remains at|totals)\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (T19, T20): a forecast (CenterPoint)\n'),
    ('        prev_stage = (cls, stage_words, stage_basis)\n',
     '        ent = s[b:].split("\\u2713")[0]  # session 26023 (T53): a slide entry\'s own "Agreement Status:" is its stage (NorthWestern)\n'
     '        st = re.search(r"Agreement Status:\\s*([^\\u25aa\\u2713]{0,80})", ent)\n'
     '        if st:\n'
     '            for c, p in STAGES:\n'
     '                sm = p.search(st.group(1))\n'
     '                if sm:\n'
     '                    cls, stage_words, stage_basis = c, sm.group(0), "the sentence"\n'
     '                    break\n'
     '        prev_stage = (cls, stage_words, stage_basis)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 26: {len(EDITS)} edits")
