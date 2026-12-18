"""Chain 940 (session 26023): mend 22 of runs/c925/large_load_rows.py, from reading every AES and NextEra row of the
generic reader (33 rows of table21, runs/c940/gen_rows.out) for generation taken as load. Five narrow rules:
- "adding 3.2 gigawatts (GW) to its backlog, including over 1 GW serving hyperscalers": the backlog rule of session
  26020 now reads "including over" and "including more than" too;
- a figure that continues one "of renewables" (that word only: solar, wind and storage keep the reasons of mend 14) ("PPAs for 2.2 GW of renewables, including 1.6 GW with data centers";
  "1.6 GW of renewables, all with data center companies, and a total of 2 GW") is generation;
- "add 3.6 GW of new capacity to our operating portfolio" is generation;
- "completed the construction of 1.2 GW of new projects" is generation;
- "Assumes 5,000 MW project, with 75% gas generation" is a hypothetical.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader22.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if re.search(r"(?:\\bPPAs?|power purchase agreements?|backlog|^\\s*of new agreements)\\b[^.;]{0,40}\\bincluding\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "not load: part of a generation backlog"  # session 26020 (eye6 K51)\n',
     '    if re.search(r"(?:\\bPPAs?|power purchase agreements?|backlog|^\\s*of new agreements)\\b[^.;]{0,40}\\bincluding\\s*(?:approximately\\s+|about\\s+|over\\s+|more than\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "not load: part of a generation backlog"  # session 26020 (eye6 K51); 26023 "including over" (NextEra)\n'
     '    if re.match(r"\\s*(?:\\(\\w+\\)\\s*)?of (?:new )?renewables\\b", before, re.I):\n'
     '        return False, "not load: continues a figure of generation"  # session 26023 (gen_rows G20, G21: AES\'s PPAs)\n'
     '    if re.match(r"\\s*(?:\\(\\w+\\)\\s*)?of new (?:generation )?capacity to (?:our|its|the) (?:operating )?portfolio", after, re.I) \\\n'
     '            or re.search(r"\\bcompleted (?:the )?construction of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "not load: generation added or built"  # session 26023 (G2, G13: AES)\n'
     '    if re.search(r"(?:^|[.;:]\\s*|\\b)Assumes\\s+(?:an?\\s+)?$", before):\n'
     '        return False, "a hypothetical, not load"  # session 26023 (G30: "Assumes 5,000 MW project")\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 22: {len(EDITS)} edit")
