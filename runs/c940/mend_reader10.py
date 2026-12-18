"""Chain 940 (session 26015): after mend 9 gave FirstEnergy's "42 large load studies >500MW in 2024 estimated at
+30,000MW" its stage, the next bullet's "Projected data center growth through 2033 of +4,000MW" inherited it. A
figure does not take the stage of the figure before it across a bullet mark.
    python -I runs/c940/mend_reader10.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
OLD = '    if inherit and inherit[0] != "not stated" and \\\n'
NEW = '    if inherit and inherit[0] != "not stated" and not BULLET.search(before) and \\\n'  # session 26015
s = open(P, encoding="utf-8").read()
if s.count(OLD) != 1:
    raise SystemExit(f"edit not applied: {s.count(OLD)} matches")
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s.replace(OLD, NEW))
print("1 edit applied")
