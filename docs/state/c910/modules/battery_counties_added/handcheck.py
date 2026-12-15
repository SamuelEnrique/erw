"""Chain 910 (session 23072): battery nameplate MW by county among EIA-860M's operating generators of a state whose operating year is a
year named, counted with the csv module alone. Usage: bcty_72_handcheck.py <tables folder>"""
import csv
import os
import sys

folder = sys.argv[1]
CASES = [("TX", "2025"), ("CA", "2024"), ("AZ", "2025"), ("TX", "2026")]
by = {c: {} for c in CASES}
with open(os.path.join(folder, "eia860m_operating_generators.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["technology"] != "Batteries":
            continue
        try:
            year = str(int(float(r["operating_year"])))
        except ValueError:
            continue
        key = (r["state"], year)
        if key in by:
            county = (r["county"] or "").strip()
            mw, k = by[key].get(county, (0.0, 0))
            by[key][county] = (mw + float(r["nameplate_mw"]), k + 1)
for key, d in by.items():
    total = sum(mw for mw, _ in d.values())
    top = sorted(((c, mw, k) for c, (mw, k) in d.items() if c), key=lambda x: (-x[1], x[0]))[:5]
    print(f"{key[0]} {key[1]}: {total:.3f} MW in {sum(k for _, k in d.values())} generators, {len([c for c in d if c])} counties; "
          + "; ".join(f"{c} {mw:.3f} ({k})" for c, mw, k in top))
