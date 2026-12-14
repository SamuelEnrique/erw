"""Chain 910 (session 23025): the states answer's figures by another route: the csv module over EIA-860M's operating
generators, none of the answer's code and no pandas. The technologies of each word are EIA's own names, as the generator
card lists them (they are the definition).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_capacity_states.py
"""
import csv

P = r"C:\Users\lossa\Documents\erw\runs\c910\in\eia860m_operating_generators.csv"
TECH = {"solar": {"Solar Photovoltaic", "Solar Thermal without Energy Storage", "Solar Thermal with Energy Storage"},
        "wind": {"Onshore Wind Turbine", "Offshore Wind Turbine"}, "nuclear": {"Nuclear"}}
by = {}
with open(P, encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        for word, names in TECH.items():
            if r["technology"] in names:
                mw, k = by.get((word, r["state"]), (0.0, 0))
                by[(word, r["state"])] = (mw + float(r["nameplate_mw"]), k + 1)
for word, top in (("solar", 5), ("wind", 5), ("nuclear", 2)):
    rank = sorted(((s, mw, k) for (w, s), (mw, k) in by.items() if w == word and s), key=lambda x: (-x[1], x[0]))
    total = sum(mw for (w, _), (mw, _) in by.items() if w == word)
    gens = sum(k for (w, _), (_, k) in by.items() if w == word)
    share = sum(mw for _, mw, _ in rank[:top]) / total * 100
    print(f"{word}: {gens} generators, {total:,.0f} MW, in {len(rank)} states and territories; the {top} largest hold {share:.0f}%: "
          + "; ".join(f"{s} {mw:,.0f} MW ({k})" for s, mw, k in rank[:top]))
