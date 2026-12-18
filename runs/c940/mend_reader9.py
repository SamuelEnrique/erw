"""Chain 940 (session 26013): a mend found while ranking Part E's states. FirstEnergy's EEI slides of 8 November 2024:
"• 2024 Data Center Peak load 160MW+ • 42 large load studies >500MW in 2024 estimated at +30,000MW": "studies" was
nearer the 160 MW figure of the bullet before, so it was that figure's and neither took it. A figure on the other side
of a figure's bullet does not claim stage words.
    python -I runs/c940/mend_reader9.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
OLD = "and (pos is None or all(abs(mm.start() - pos) < abs(mm.start() - o) for o in others))"
NEW = ("and (pos is None or all(abs(mm.start() - pos) < abs(mm.start() - o)\n"
       "                                  or any(min(mm.start(), o) < f < max(mm.start(), o) for f in fb) for o in others))  # session 26013")
s = open(P, encoding="utf-8").read()
if s.count(OLD) != 1:
    raise SystemExit(f"edit not applied: {s.count(OLD)} matches")
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s.replace(OLD, NEW))
print("1 edit applied")
