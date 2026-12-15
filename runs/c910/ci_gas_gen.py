"""Chain 910 (find C910-F9): EIA's own hourly gas generation for California beside CAISO's, where both are held (csv module only).

    <python> runs\\c910\\ci_gas_gen.py <folder of the tables>

Reads eia930_all_generation (eia930:CISO, net_generation_natural_gas_mw), eia930_all_emissions (eia930:CISO, co2_emissions_natural_gas)
and caiso_fuel_supply (caiso:ISO, natural_gas_mw). By month, over the hours all three hold: the hours, EIA's gas MWh, CAISO's gas MWh,
the one over the other, and EIA's gas CO2 over EIA's own gas MWh (the factor EIA's method implies). Prints the months the generation
table holds for the entity first, so the reader sees what could not be counted.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder = sys.argv[1]


def read(table, entity, variable):
    out = {}
    with open(os.path.join(folder, table + ".csv"), encoding="utf-8", newline="") as f:
        rows = csv.reader(line for line in f if not line.startswith("#"))
        head = next(rows)
        e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
        for r in rows:
            if r[e] == entity and r[v] == variable and r[x] != "":
                out[r[t]] = float(r[x])
    return out


eia = read("eia930_all_generation", "eia930:CISO", "net_generation_natural_gas_mw")
co2 = read("eia930_all_emissions", "eia930:CISO", "co2_emissions_natural_gas")
own = read("caiso_fuel_supply", "caiso:ISO", "natural_gas_mw")
print("EIA gas generation held for eia930:CISO:", min(eia)[:16], "to", max(eia)[:16], "|", len(eia), "hours")
months = {}
for ts, g in eia.items():
    if ts in own and ts in co2:
        m = months.setdefault(ts[:7], [0, 0.0, 0.0, 0.0, 0.0])
        m[0] += 1
        m[1] += g
        m[2] += own[ts]
        m[3] += co2[ts]
        m[4] = max(m[4], abs(g - own[ts]))
print("month | hours with all three | EIA gas MWh | CAISO gas MWh | EIA over CAISO | EIA gas tCO2 over EIA gas MWh | largest hourly gap, MW")
for k in sorted(months):
    n, g, o, c, gap = months[k]
    print(f"{k} | {n:4d} | {g:12,.0f} | {o:12,.0f} | {g / o:.4f} | {c / g:.4f} | {gap:,.0f}")
