"""Chain 910 (session 23171): from eia860m_operating_generators alone, the generators whose technology names a word and whose planned
retirement date is in a year: count, plants, nameplate and net summer MW, by state.

    <python> runs/c910/hand_171.py <eia860m_operating_generators.csv> <technology word, e.g. coal> <year>
"""
import csv
import sys

path, word, year = sys.argv[1], sys.argv[2].lower(), sys.argv[3]
units, plants, mw, summer, by = 0, set(), 0.0, 0.0, {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if word in (r["technology"] or "").lower() and (r["planned_retirement_date"] or "")[:4] == year:
            units += 1
            plants.add(r["plant_id"])
            mw += float(r["nameplate_mw"])
            summer += float(r["net_summer_mw"] or 0)
            by[r["state"]] = by.get(r["state"], 0.0) + float(r["nameplate_mw"])
print(word, year, "units", units, "plants", len(plants), "nameplate", round(mw, 3), "net summer", round(summer, 3),
      sorted(((round(v, 3), s) for s, v in by.items()), reverse=True))
