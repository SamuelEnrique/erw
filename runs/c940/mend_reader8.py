"""Chain 940 (session 26012): a mend found while ranking Part E's states: "50 GW by 2050 initiative to support the next
generation of the WV economy" (FirstEnergy's slides of 28 July 2026) is a state's initiative, not load.
    python -I runs/c940/mend_reader8.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
OLD = '''r"NextEra Energy Resources|new projects placed (?:into|in) service|\\bownership\\b|existing capacity", re.I)'''
NEW = '''r"NextEra Energy Resources|new projects placed (?:into|in) service|\\bownership\\b|existing capacity|\\binitiative\\b", re.I)'''
s = open(P, encoding="utf-8").read()
if s.count(OLD) != 1:
    raise SystemExit(f"edit not applied: {s.count(OLD)} matches")
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s.replace(OLD, NEW))
print("1 edit applied")
