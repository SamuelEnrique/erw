"""Chain 910 (session 23115): US solar nameplate MW by the year each generator began operating, EIA-860M rows, csv module alone.

    <python> runs/c910/hand_115.py <eia860m_operating_generators.csv> <year> [<year> ...]
"""
import csv
import sys

TECH = {"Solar Photovoltaic", "Solar Thermal without Energy Storage", "Solar Thermal with Energy Storage"}
acc = {}
with open(sys.argv[1], encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        y = str(r["operating_year"])[:4]
        if r["technology"] in TECH and y in sys.argv[2:]:
            mw, n = acc.get(y, (0.0, 0))
            acc[y] = (mw + float(r["nameplate_mw"]), n + 1)
for y in sorted(acc):
    print(y, "nameplate_mw", round(acc[y][0], 3), "generators", acc[y][1])
print("apart", round(abs(acc[sys.argv[2]][0] - acc[sys.argv[3]][0]), 3) if len(sys.argv) > 3 else "")
