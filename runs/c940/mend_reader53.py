"""Chain 940 (session 26023): mend 53 of runs/c925/large_load_rows.py, from eye read 14 (runs/c940/eye14/).
1. K25, NextEra's release of 21 October 2026: "three federal hub projects with two in Texas and one in Pennsylvania,
   totaling approximately 16.5 GW" took the parent's one state (FL) and balancing authority (FPL). A company's or the
   parent's one state is now used only when the sentence names no state or names that one; its balancing authority
   only when that one state was not set aside so (a sentence naming several states of a
   company in one balancing authority keeps it).
2. K46, Black Hills (Bright Horizon) of 5 August 2026: "Progressing toward completion of multiple definitive agreements
   for a 1.8 GW data center project in Wyoming" was not stated (session 26023's eye7 K41 rule keeps it from under
   agreement). Progress toward agreements is a negotiation: asked, as "seeking" in the same filing reads.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader53.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    elif named and len(named[2]) == 1:\n        state, sb = named[2][0], "the named company\'s one state in EIA-861"\n'
     '    elif not named and len(pst) == 1 and slug not in TEXAS:\n        state, sb = pst[0], "the parent\'s one state in EIA-861"\n',
     '    elif named and len(named[2]) == 1 and (not sts or named[2][0] in sts):  # mend 53: not when the sentence names other states\n        state, sb = named[2][0], "the named company\'s one state in EIA-861"\n'
     '    elif not named and len(pst) == 1 and slug not in TEXAS and (not sts or pst[0] in sts):\n        state, sb = pst[0], "the parent\'s one state in EIA-861"\n'),
    ('    isos = [n for n, p in ISO if re.search(p, s + " " + ctx)]\n',
     '    aside = bool(sts) and ((named and len(named[2]) == 1 and named[2][0] not in sts) or (not named and len(pst) == 1 and pst[0] not in sts))  # mend 53\n'
     '    isos = [n for n, p in ISO if re.search(p, s + " " + ctx)]\n'),
    ('    elif named and len(named[3]) == 1:\n        grid, gb = named[3][0], "the named company\'s balancing authority in EIA-861"\n'
     '    elif not named and len(pba) == 1 and slug not in TEXAS:\n',
     '    elif named and len(named[3]) == 1 and not aside:\n        grid, gb = named[3][0], "the named company\'s balancing authority in EIA-861"\n'
     '    elif not named and len(pba) == 1 and slug not in TEXAS and not aside:  # mend 53: its one state was set aside\n'),
    ('    ("asked", r"(?<!agreement )requests?|requested|requesting|seeking|',
     '    ("asked", r"\\bprogress(?:ing)? towards? (?:(?:the )?(?:completion|execution|signing) of )?(?:\\w+ )?(?:definitive )?agreements?|"  # mend 53\n'
     '              r"(?<!agreement )requests?|requested|requesting|seeking|'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 53: {len(EDITS)} edits")
