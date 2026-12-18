"""NOT KEPT (session 26023): it changed 2 rows and merged 1, and moved the fault rather than mending it: without VA the
15 GW took the parent's FL and FPL, and the 8 GW took NC alone. The reader was restored to runs/c940/large_load_rows.after53.py.

Chain 940 (session 26023): mend 54 of runs/c925/large_load_rows.py, from the rows whose state the sentence names
only inside a company's name (runs/c940/state_by_name_read.out: 46 rows, 44 right). The merger slides of 18 May 2026
("130+ GW large load", "15 GW of large load hubs by 2035") took VA from "Dominion Energy Virginia" in another clause.
A state's name right after "Energy " is a company's name, not a place; a named company still brings its one state.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader54.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s_st)]\n',
     '    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )(?<!Energy )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s_st)]  # mend 54: "Dominion Energy Virginia"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 54: {len(EDITS)} edits")
