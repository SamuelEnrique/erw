"""Chain 910 (session 23080): does EIA-860M's operating table name an operator for its battery generators? Counts only; the csv module.
Usage: operator_check.py <tables folder>"""
import csv
import os
import sys

n = named = 0
with open(os.path.join(sys.argv[1], "eia860m_operating_generators.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if "batter" in (r.get("technology") or "").lower():
            n += 1
            named += bool((r.get("operator") or "").strip())
print(f"battery generators {n}; with an operator named {named}")
