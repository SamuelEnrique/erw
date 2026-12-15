"""Chain 910 (find C910-F9): EIA's natural gas CO2 for California over CAISO's own gas MWh, day by day (csv module only).

    <python> runs\\c910\\ci_gas_ratio_days.py <folder of the tables> <first day YYYY-MM-DD> <last day YYYY-MM-DD>

For each UTC day in the span: the hours that hold both, the day's tCO2 per MWh, and the lowest and highest hourly ratio with their hours.
Reads eia930_all_emissions (eia930:CISO, co2_emissions_natural_gas) and CAISO's own supply (caiso_fuel_supply, then
caiso_fuel_supply_history for hours the first does not hold; caiso:ISO, natural_gas_mw).
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, first, last = sys.argv[1:4]


def read(table, entity, variable):
    out = {}
    with open(os.path.join(folder, table + ".csv"), encoding="utf-8", newline="") as f:
        rows = csv.reader(line for line in f if not line.startswith("#"))
        head = next(rows)
        e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
        for r in rows:
            if r[e] == entity and r[v] == variable and first <= r[t][:10] <= last and r[x] != "":
                out[r[t]] = float(r[x])
    return out


co2 = read("eia930_all_emissions", "eia930:CISO", "co2_emissions_natural_gas")
gas = read("caiso_fuel_supply", "caiso:ISO", "natural_gas_mw")
for ts, v in read("caiso_fuel_supply_history", "caiso:ISO", "natural_gas_mw").items():
    gas.setdefault(ts, v)
days = {}
for ts, c in co2.items():
    if gas.get(ts):
        days.setdefault(ts[:10], []).append((int(ts[11:13]), c, gas[ts]))
for d in sorted(days):
    g = days[d]
    ratios = [(h, c / m) for h, c, m in g if m > 0]
    lo, hi = min(ratios, key=lambda z: z[1]), max(ratios, key=lambda z: z[1])
    print(f"{d}: hours {len(g):2d} | tCO2 per MWh {sum(c for _, c, _ in g) / sum(m for _, _, m in g):.4f} | lowest {lo[0]:02d}Z {lo[1]:.3f} | highest {hi[0]:02d}Z {hi[1]:.3f}")
