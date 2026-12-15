"""Chain 910 (session 23055): a hand count of the days answer's figures, with the csv module only (no pandas, nothing of the module).

    <python> runs\\c910\\days55_handcheck.py <folder of the tables>

Counts, from the daily tables as held: CAISO 2025, wind and solar summed, days above 10,000 MWh and above 20,000 MWh, the MWh on those
days, the year's MWh and the largest day; CAISO 2025 solar, any curtailment; SPP 2024 wind, days at or above 5,000 MWh.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder = sys.argv[1]


def days(table, entity, variables, year):
    out = {}
    with open(os.path.join(folder, table + ".csv"), encoding="utf-8", newline="") as f:
        rows = csv.reader(line for line in f if not line.startswith("#"))
        head = next(rows)
        e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
        for r in rows:
            if r[e] == entity and r[v] in variables and r[t][:4] == year and r[x] != "":
                out.setdefault(r[t][:10], {})[r[v]] = float(r[x])
    return {k: sum(v.values()) for k, v in out.items() if len(v) == len(variables)}, len(out)


def show(label, got, n_any, above, at_least=False):
    on = {k: v for k, v in got.items() if (v >= above if at_least else v > above)}
    top = max(got, key=got.get)
    print(f"{label}: days held {len(got)} (days with any row {n_any}) | counted {len(on)} | MWh on them {sum(on.values()):,.3f} | "
          f"the period {sum(got.values()):,.3f} | largest {top} {got[top]:,.3f}")


both = ["curtailed_solar_mwh", "curtailed_wind_mwh"]
g, n = days("caiso_curtailment_daily", "caiso:ISO", both, "2025")
show("CAISO 2025 wind and solar, more than 10,000 MWh", g, n, 10000)
show("CAISO 2025 wind and solar, more than 20,000 MWh", g, n, 20000)
show("CAISO 2025 wind and solar, above zero", g, n, 0)
g, n = days("caiso_curtailment_daily", "caiso:ISO", ["curtailed_solar_mwh"], "2025")
show("CAISO 2025 solar, above zero", g, n, 0)
g, n = days("spp_curtailment_daily", "spp:SPP", ["curtailed_wind_mwh"], "2024")
show("SPP 2024 wind, at least 5,000 MWh", g, n, 5000, at_least=True)
g, n = days("spp_curtailment_daily", "spp:SPP", both, "2025")
show("SPP 2025 wind and solar, more than 10,000 MWh", g, n, 10000)
