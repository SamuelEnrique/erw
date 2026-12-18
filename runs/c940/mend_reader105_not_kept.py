"""Mend 105 (session 26023, eye read 52 K51, and the Known limit of C940-153). NextEra's merger deck of 18 May 2026: "FPL:
Internal forecast, includes 8 GW of large load at FPL through 2032; Dominion Energy VA/NC: ... Dominion Energy South
Carolina winter peak ... Dominion Energy Virginia and North Carolina". The figure is FPL's (Florida), but "South Carolina",
"Virginia" and "North Carolina" in the Dominion companies' names counted as states named, and blocked the named company's
one state (mend 53). Dominion's 130+ GW took VA from "Dominion Energy Virginia" in the same way. A state name right after
"Energy " is part of a company's name (Dominion Energy Virginia, Duke Energy Florida, Dominion Energy South Carolina) and
no longer counts as a state the sentence names; the company is still found by its name in EIA-861's list."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s_st)]''',
     '''    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )(?<!Energy )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s_st)]  # mend 105: not "Dominion Energy Virginia"'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 105 applied")
