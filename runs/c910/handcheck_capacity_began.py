"""Chain 910 (session 23020): the second thirty's d02 by another route: the csv module over EIA-860M's operating
generators, none of the answer's code and no pandas. The technologies of each word are EIA's own names, as the answer
lists them (they are the definition); the rows, the year and the sums are counted here.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_capacity_began.py
"""
import csv

P = r"C:\Users\lossa\Documents\erw\runs\c910\in\eia860m_operating_generators.csv"
TECH = {"solar": {"Solar Photovoltaic", "Solar Thermal without Energy Storage", "Solar Thermal with Energy Storage"},
        "wind": {"Onshore Wind Turbine", "Offshore Wind Turbine"},
        "natural gas": {"Natural Gas Fired Combined Cycle", "Natural Gas Fired Combustion Turbine", "Natural Gas Steam Turbine",
                        "Natural Gas Internal Combustion Engine", "Other Natural Gas"}}
got = {}
months = set()
with open(P, encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        months.add(r["vintage"])
        if str(r["operating_year"])[:4] != "2025":
            continue
        for word, names in TECH.items():
            if r["technology"] in names:
                for place in ("US", r["state"]):
                    n, mw = got.get((place, word), (0, 0.0))
                    got[(place, word)] = (n + 1, mw + float(r["nameplate_mw"]))
print("the table's month(s):", ", ".join(sorted(months)))
for place, word in (("TX", "solar"), ("TX", "wind"), ("US", "natural gas"), ("US", "solar"), ("US", "wind")):
    n, mw = got.get((place, word), (0, 0.0))
    print(f"{place}, {word}, began operating in 2025 and still operating: {n} generators, {mw:,.0f} MW nameplate")
