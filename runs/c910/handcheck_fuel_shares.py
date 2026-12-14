"""Chain 910 (session 23015): the thirty's i03 by another route: the csv module over the two operators' queue tables,
none of the answer's code and no pandas. The words that make a technology a fuel are the queue card's (they are the
definition); everything else is counted here from the rows.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_fuel_shares.py
"""
import csv

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
FUELS = {"battery storage": ("batter", "storage"), "solar": ("solar", "photovoltaic"), "gas": ("gas", "combined cycle", "combustion turbine", "reciprocating")}

for grid, table in (("ERCOT", "ercot_interconnection_queue"), ("CAISO", "caiso_interconnection_queue")):
    with open(f"{IN}\\{table}.csv", encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(line for line in f if not line.startswith("#")) if r["status"] == "active"]
    total = sum(float(r["capacity_mw"] or 0) for r in rows)
    hybrids = sum("+" in (r["fuel_technology"] or "") for r in rows)
    days = sorted({r["vintage"] for r in rows})
    print(f"{grid}: {len(rows)} active projects, {total:,.0f} MW; {hybrids} name two technologies; report day(s) {', '.join(days)}")
    for name, words in FUELS.items():
        part = [r for r in rows if any(w in (r["fuel_technology"] or "").lower() for w in words)
                and not (name == "gas" and "nuclear" in (r["fuel_technology"] or "").lower())]
        mw = sum(float(r["capacity_mw"] or 0) for r in part)
        alone = sum(float(r["capacity_mw"] or 0) for r in part if "+" not in (r["fuel_technology"] or ""))
        print(f"   {name}: {len(part)} projects ({len(part) / len(rows) * 100:.1f}%), {mw:,.0f} MW ({mw / total * 100:.1f}%); "
              f"hybrids {sum('+' in (r['fuel_technology'] or '') for r in part)}; alone {alone:,.0f} MW ({alone / total * 100:.1f}%)")
