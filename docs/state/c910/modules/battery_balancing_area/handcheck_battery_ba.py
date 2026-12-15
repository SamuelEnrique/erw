"""Chain 910 (session 23099): EIA-860M's battery rows by balancing authority, all and by operating year 2025 and 2024, with the csv module
alone from eia860m_operating_generators (no pandas, no code of the answer).

    <python> runs/c910/handcheck_battery_ba.py <tables folder>
"""
import csv
import os
import sys

by, vint = {}, set()
with open(os.path.join(sys.argv[1], "eia860m_operating_generators.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["technology"] != "Batteries":
            continue
        vint.add(r["vintage"])
        ba = r["balancing_authority"]
        for key in (("all", ba), (str(r["operating_year"])[:4], ba)):
            s = by.setdefault(key, [0.0, 0, set()])
            s[0] += float(r["nameplate_mw"])
            s[1] += 1
            s[2].add(r["state"])
print("vintages:", sorted(vint))
top = sorted(((k[1], v) for k, v in by.items() if k[0] == "all"), key=lambda x: -x[1][0])[:12]
for ba, (mw, n, st) in top:
    print(f"all years, {ba}: {mw:,.1f} MW, {n} rows, states {sorted(st)[:8]}")
for y in ("2024", "2025"):
    for ba in ("ERCO", "CISO", "SWPP"):
        mw, n, st = by.get((y, ba), [0.0, 0, set()])
        print(f"began {y}, {ba}: {mw:,.3f} MW from {n} rows, states {sorted(st)}")
