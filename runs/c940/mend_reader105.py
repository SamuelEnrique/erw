"""Mend 105 (session 26023, eye read 52 K32). FirstEnergy's deck of 30 July 2025: "■ Significant, long-term investment
opportunities ➢ Significant investments across Pennsylvania distribution and transmission with potential upside ➢ ...
➢ Data Center demand in the pipeline continues to increase; 11+ GWs beyond 2029". The 11 GW is FirstEnergy's in all; PA
came from another sub-bullet of the same ■ section. Extending mend 101: inside a ■ section, a state counts only in the ■
heading (from ■ to its first ➢) or in the figure's own ➢ sub-bullet. (A first trial numbered 105, which read a state
after "Energy " as a company's name, was not kept: runs/c940/mend_reader105_not_kept.py.)"""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''        s_st = " " * lo + s_st[lo:hi] + " " * (len(s_st) - hi)
''',
     '''        s_st = " " * lo + s_st[lo:hi] + " " * (len(s_st) - hi)
        sub = [i for i in range(lo, hi) if s_st[i] == "\\u27a2"]  # mend 105: the heading, and the figure's own sub-bullet
        if sub and pos > sub[0]:
            a5 = max(i for i in sub if i <= pos)
            b5 = min([hi] + [i for i in sub if i > pos])
            s_st = s_st[:sub[0]] + " " * (a5 - sub[0]) + s_st[a5:b5] + " " * (len(s_st) - b5)
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 105 applied")
