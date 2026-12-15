"""Chain 910 (session 23135): EIA-860M operating generators of a technology in a state that began operating in a year, at or above a size
(each generator's nameplate MW), and the plants they are at; csv alone.

    <python> runs/c910/hand_135.py <eia860m_operating_generators.csv> <state code> <year> <floor MW>
"""
import csv
import sys

path, state, year, floor = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
TECH = {"Solar Photovoltaic", "Solar Thermal without Energy Storage", "Solar Thermal with Energy Storage"}
rows = []
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["state"] == state and r["technology"] in TECH and r["operating_year"][:4] == year:
            rows.append(r)
print(state, year, "all generators", len(rows), f"MW {sum(float(r['nameplate_mw']) for r in rows):.3f}")
big = [r for r in rows if float(r["nameplate_mw"]) >= floor]
print(f"generators at or above {floor} MW:", len(big), f"MW {sum(float(r['nameplate_mw']) for r in big):.3f}",
      f"net summer {sum(float(r['net_summer_mw'] or 0) for r in big):.3f}", "plants", len({r["plant_id"] for r in big}))
for r in sorted(big, key=lambda r: -float(r["nameplate_mw"])):
    print("  ", r["entity_id"], r["name"], r["nameplate_mw"], r["net_summer_mw"], r["operating_year"], r["operating_month"], r["vintage"])
plants = {}
for r in rows:
    plants[r["plant_id"]] = plants.get(r["plant_id"], 0.0) + float(r["nameplate_mw"])
pb = {p: v for p, v in plants.items() if v >= floor}
print(f"plants whose {year} generators total at or above {floor} MW:", len(pb), f"MW {sum(pb.values()):.3f}")
