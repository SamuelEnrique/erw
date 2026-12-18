"""Chain 940 (session 26017): Part E's read of PPL Electric's testimony (PA PUC, 23 April 2025): "PPL Electric's current
summer peak is 7.5 GW" was taken as load. A summer or winter peak is a peak.
    python -I runs/c940/mend_reader12.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
OLD = 'PEAK2 = re.compile(r"\\b(?:system|record|all-time) peak'
NEW = 'PEAK2 = re.compile(r"\\b(?:system|record|all-time|summer|winter) peak'  # session 26017
s = open(P, encoding="utf-8").read()
if s.count(OLD) != 1:
    raise SystemExit(f"edit not applied: {s.count(OLD)} matches")
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s.replace(OLD, NEW))
print("1 edit applied")
