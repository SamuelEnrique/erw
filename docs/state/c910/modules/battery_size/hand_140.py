"""Chain 910 (session 23140): EIA-860M's operating batteries (eia860m_operating_generators, technology Batteries) of a state, optionally of
an operating year, with a size on each generator or on each plant's batteries summed; csv alone.

    <python> runs/c910/hand_140.py <eia860m_operating_generators.csv> <state> <year or -> <generator|plant> <op: ge|le> <MW>
"""
import csv
import sys

path, state, year, of, op, lim = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], float(sys.argv[6])
rows = []
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["technology"] != "Batteries" or r["state"] != state:
            continue
        if year != "-" and str(r["operating_year"])[:4] != year:
            continue
        ent = r["entity_id"]
        rows.append((ent.split(":")[1] if ent.count(":") >= 2 else ent, float(r["nameplate_mw"]),
                     float(r["energy_capacity_mwh"]) if r["energy_capacity_mwh"].strip() else None))
plant = {}
for p, mw, _ in rows:
    plant[p] = plant.get(p, 0.0) + mw
keep = [x for x in rows if ((plant[x[0]] if of == "plant" else x[1]) >= lim if op == "ge" else (plant[x[0]] if of == "plant" else x[1]) <= lim)]
print("all generators", len(rows), "all MW", round(sum(x[1] for x in rows), 3))
print("meeting: generators", len(keep), "plants", len({x[0] for x in keep}), "MW", round(sum(x[1] for x in keep), 3),
      "MWh", round(sum(x[2] for x in keep if x[2] is not None), 3), "with MWh", sum(1 for x in keep if x[2] is not None))
