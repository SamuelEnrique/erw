"""Chain 910 (session 23022): the county answer's figures by another route: the csv module over EIA-860M's operating
generators, none of the answer's code and no pandas.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_battery_counties.py
"""
import csv

P = r"C:\Users\lossa\Documents\erw\runs\c910\in\eia860m_operating_generators.csv"
by = {}
blank = {}
with open(P, encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["technology"] != "Batteries" or r["state"] not in ("TX", "CA"):
            continue
        county = (r["county"] or "").strip()
        if not county:
            blank[r["state"]] = blank.get(r["state"], 0) + 1
        mw, k = by.get((r["state"], county), (0.0, 0))
        by[(r["state"], county)] = (mw + float(r["nameplate_mw"]), k + 1)
for state in ("TX", "CA"):
    rank = sorted(((c, mw, k) for (s, c), (mw, k) in by.items() if s == state and c), key=lambda x: (-x[1], x[0]))
    total = sum(mw for (s, _), (mw, _) in by.items() if s == state)
    gens = sum(k for (s, _), (_, k) in by.items() if s == state)
    print(f"{state}: {gens} battery generators, {total:,.0f} MW, in {len(rank)} counties; with no county: {blank.get(state, 0)}")
    print("   the five largest: " + "; ".join(f"{c} {mw:,.0f} MW ({k})" for c, mw, k in rank[:5]))
    for name in (("Harris", "Travis") if state == "TX" else ("Kern",)):
        at = next(i for i, x in enumerate(rank, 1) if x[0] == name)
        c, mw, k = rank[at - 1]
        print(f"   {name}: {mw:,.0f} MW in {k} generators, {mw / total * 100:.1f}% of the state's, rank {at}")
