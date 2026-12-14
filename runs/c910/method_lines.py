"""Chain 910: gather each builder's method line (section 7 of its report) into one text, for the method note.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_lines.py > runs\\c910\\method_lines.txt
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "state", "c910", "modules")
for name in ("battery_month_revenue", "ercot_as_price_year", "battery_fleet_years", "queue_outcomes", "caiso_curtailment_hours", "spot_price_years"):
    s = open(os.path.join(M, name + ".md"), encoding="utf-8").read()
    m = re.search(r"\n## 7\.[^\n]*\n(.*?)(?=\n## |\Z)", s, re.S)
    body = (m.group(1) if m else "NOT FOUND").strip()
    print(body)
    print()
