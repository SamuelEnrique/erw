"""Chain 910 (find C910-F9): EIA's natural gas CO2 for California set beside CAISO's own gas generation, hour by hour (csv module only).

    <python> runs\\c910\\ci_gas_ratio.py <folder of the tables> <first month YYYY-MM> <last month YYYY-MM> [<day YYYY-MM-DD> ...]

Reads eia930_all_emissions (eia930:CISO, co2_emissions_natural_gas, tCO2 in the hour) and caiso_fuel_supply (caiso:ISO, the variable
whose name holds "natural_gas", MW, hourly). For each month in the span: the hours that hold both, the sum of EIA's gas CO2, the sum of
CAISO's gas MWh, and the one over the other (tCO2 per MWh; a gas plant's is near 0.4). The same split at 16 December 2025 08:00 UTC
within that month. For each day named: the same hour by hour, with CAISO's solar beside it.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, first, last, days = sys.argv[1], sys.argv[2], sys.argv[3], set(sys.argv[4:])
JOIN = "2025-12-16T08:00:00Z"


def read(table, entity, want):
    out, names = {}, set()
    with open(os.path.join(folder, table + ".csv"), encoding="utf-8", newline="") as f:
        rows = csv.reader(line for line in f if not line.startswith("#"))
        head = next(rows)
        e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
        for r in rows:
            if r[e] != entity or not first <= r[t][:7] <= last or r[x] == "":
                continue
            names.add(r[v])
            for key, word in want.items():
                if word in r[v]:
                    out.setdefault(r[t], {})[key] = float(r[x])
    return out, sorted(names)


eia, eia_names = read("eia930_all_emissions", "eia930:CISO", {"co2_gas": "co2_emissions_natural_gas", "co2_generated": "co2_emissions_generated"})
own, own_names = read("caiso_fuel_supply", "caiso:ISO", {"gas_mw": "natural_gas", "solar_mw": "solar"})
# the months before caiso_fuel_supply begins are in caiso_fuel_supply_history (the same publisher's daily files); an hour held by both keeps the first
older, _ = read("caiso_fuel_supply_history", "caiso:ISO", {"gas_mw": "natural_gas", "solar_mw": "solar"})
print("hours of CAISO's supply: caiso_fuel_supply", len(own), "| caiso_fuel_supply_history", len(older), "| in both", len(set(own) & set(older)))
for ts, b in older.items():
    own.setdefault(ts, b)
print("EIA variables:", ", ".join(eia_names))
print("CAISO variables:", ", ".join(own_names))
groups = {}
for ts, a in eia.items():
    b = own.get(ts, {})
    if "co2_gas" not in a or "gas_mw" not in b:
        continue
    m = ts[:7]
    keys = [m] + ([m + (" before the join hour" if ts < JOIN else " from the join hour")] if m == JOIN[:7] else [])
    for k in keys:
        g = groups.setdefault(k, [0, 0.0, 0.0])
        g[0] += 1
        g[1] += a["co2_gas"]
        g[2] += b["gas_mw"]
print("month | hours with both | EIA gas tCO2 | CAISO gas MWh | tCO2 per MWh")
for k in sorted(groups):
    n, c, mwh = groups[k]
    print(f"{k:32s} | {n:4d} | {c:12,.0f} | {mwh:12,.0f} | {(c / mwh if mwh else float('nan')):.4f}")
for ts in sorted(eia):
    if ts[:10] in days:
        a, b = eia[ts], own.get(ts, {})
        ratio = a["co2_gas"] / b["gas_mw"] if b.get("gas_mw") else float("nan")
        print(f"{ts[:16]} | EIA gas tCO2 {a.get('co2_gas', float('nan')):8.1f} | CAISO gas MW {b.get('gas_mw', float('nan')):8.1f} | "
              f"CAISO solar MW {b.get('solar_mw', float('nan')):8.1f} | tCO2 per MWh {ratio:.4f}")
