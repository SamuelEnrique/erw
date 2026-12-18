"""Chain 940 (session 26023): mend 41 of runs/c925/large_load_rows.py, from the state field read for the rows whose
state the sentence named. A first draft that counted a state only inside the figure's own bullet changed 101 rows,
among them Montana's own customers on NorthWestern's slides (the state is named in the slide's header bullet), and was
not kept; a slide's state named elsewhere on the slide stays a Known limit.
- AEP's "six GW of signed load agreements during the second quarter, primarily in Texas, bringing total contracted load
  growth through 2030 to 69 GW", and "7 gigawatts ... primarily in Ohio and Texas, AEP's incremental load is expected
  to grow to 63 GW": the states named after "primarily in" (or "mostly", "largely") are where most of it is, not the
  figure's state; they no longer count.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader41.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s)]\n',
     '    s_st = re.sub(r"\\b(?:primarily|mostly|largely) in (?:[A-Z][a-z]+(?: [A-Z][a-z]+)?(?:,? and |, )?)+", " ", s)  # 26023: where most of it is\n'
     '    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s_st)]\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 41: {len(EDITS)} edits")
