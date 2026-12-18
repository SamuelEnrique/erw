"""Chain 940 (session 26023): mend 33 of runs/c925/large_load_rows.py, from reading every "under agreement" row of table32
(365, runs/c940/stage_read_under_agreement.out). Three narrow rules:
- Exelon's slides of 12 February and 30 July 2026 list dated headlines ("January 6, 2026 IL: ComEd Announces New TSAs
  of 6.5+ GW ... January 16, 2026 IL: Tract plans for 1GW Data Center"): stage words do not cross a headline's date,
  so Tract's 1 GW no longer takes the TSAs of another headline (it is not stated);
- FirstEnergy, 28 July 2026: "with contracted demand at 6.4 GW; West Virginia demand up 137% to 4.3 GW": a state's
  demand (contracted and pipeline together) is not stated, not the contracted figure's stage;
- Portland General, 12 May 2026: "Data Center Size and Types in PGE's Area ~130 MW average capacity" is an average
  size, not load.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader33.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if re.search(r"\\bNew (?:&|and) Expanding Load\\b[^.;]{0,30}$", before, re.I):\n',
     '    if re.match(r"\\s*average capacity\\b", after, re.I):\n'
     '        return False, "an average size, not load"  # session 26023 (stage_read_under_agreement S345: Portland\'s ~130 MW)\n'
     '    if re.search(r"\\bNew (?:&|and) Expanding Load\\b[^.;]{0,30}$", before, re.I):\n'),
    ('        if re.search(r"\\b20\\d\\d Data Center Peak load\\s*$", before, re.I):\n',
     '        hdr = list(re.finditer(NEWS_HDR, s[max(0, a - 400):a]))\n'
     '        if stage_words and hdr:  # session 26023 (stage_read_under_agreement S127, S131): a list of dated headlines (Exelon)\n'
     '            h0 = max(0, a - 400) + hdr[-1].start()\n'
     '            nxt = re.search(NEWS_HDR, s[b:])\n'
     '            if stage_words.lower() not in s[h0:b + (nxt.start() if nxt else 200)].lower():\n'
     '                cls, stage_words, stage_basis = "not stated", "", ""\n'
     '        if re.search(r"\\b(?:West Virginia|Ohio|Pennsylvania|Maryland|New Jersey|WV|OH|PA|MD|NJ) demand up \\d+%\\s*to\\s*(?:~\\s*)?$", before):\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # 26023 (S198): a state\'s demand, contracted and pipeline (FirstEnergy)\n'
     '        if re.search(r"\\b20\\d\\d Data Center Peak load\\s*$", before, re.I):\n'),
    ('STAGES = [  # (class, pattern); the nearest match to the figure wins\n',
     'NEWS_HDR = re.compile(r"\\b(?:January|February|March|April|May|June|July|August|September|October|November|December) "\n'
     '                      r"\\d{1,2}, 20\\d\\d\\s+[A-Z]{2}:")  # session 26023: a dated headline of a news list ("January 6, 2026 IL:")\n'
     'STAGES = [  # (class, pattern); the nearest match to the figure wins\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 33: {len(EDITS)} edits")
