"""Reprint the figures of question q284 of chain 920 from q284.csv alone.

Over a year, how much of the time do the country's nuclear plants run at full power, against gas, coal, wind and sun?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q284.py [q284.csv]
"""
import csv, os, sys

SPEC = [["val", "cf_coal_all_2015", "coal:all_2015"], ["val", "cf_coal_all_2025", "coal:all_2025"], ["val", "cf_geothermal_all_2015", "geothermal:all_2015"], ["val", "cf_geothermal_all_2025", "geothermal:all_2025"], ["val", "cf_hydroelectric_all_2015", "hydroelectric:all_2015"], ["val", "cf_hydroelectric_all_2025", "hydroelectric:all_2025"], ["val", "cf_natural_gas_combined_cycle_2015", "natural_gas:combined_cycle_2015"], ["val", "cf_natural_gas_combined_cycle_2025", "natural_gas:combined_cycle_2025"], ["val", "cf_natural_gas_gas_turbine_2015", "natural_gas:gas_turbine_2015"], ["val", "cf_natural_gas_gas_turbine_2025", "natural_gas:gas_turbine_2025"], ["val", "cf_natural_gas_internal_combustion_2015", "natural_gas:internal_combustion_2015"], ["val", "cf_natural_gas_internal_combustion_2025", "natural_gas:internal_combustion_2025"], ["val", "cf_natural_gas_steam_turbine_2015", "natural_gas:steam_turbine_2015"], ["val", "cf_natural_gas_steam_turbine_2025", "natural_gas:steam_turbine_2025"], ["val", "cf_nuclear_all_2015", "nuclear:all_2015"], ["val", "cf_nuclear_all_2025", "nuclear:all_2025"], ["val", "cf_other_biomass_all_2015", "other_biomass:all_2015"], ["val", "cf_other_biomass_all_2025", "other_biomass:all_2025"], ["val", "cf_other_fossil_gas_all_2015", "other_fossil_gas:all_2015"], ["val", "cf_other_fossil_gas_all_2025", "other_fossil_gas:all_2025"], ["val", "cf_petroleum_gas_turbine_2015", "petroleum:gas_turbine_2015"], ["val", "cf_petroleum_gas_turbine_2025", "petroleum:gas_turbine_2025"], ["val", "cf_petroleum_internal_combustion_2015", "petroleum:internal_combustion_2015"], ["val", "cf_petroleum_internal_combustion_2025", "petroleum:internal_combustion_2025"], ["val", "cf_petroleum_steam_turbine_2015", "petroleum:steam_turbine_2015"], ["val", "cf_petroleum_steam_turbine_2025", "petroleum:steam_turbine_2025"], ["val", "cf_solar_photovoltaic_2015", "solar:photovoltaic_2015"], ["val", "cf_solar_photovoltaic_2025", "solar:photovoltaic_2025"], ["val", "cf_solar_thermal_2015", "solar:thermal_2015"], ["val", "cf_solar_thermal_2025", "solar:thermal_2025"], ["val", "cf_wind_all_2015", "wind:all_2015"], ["val", "cf_wind_all_2025", "wind:all_2025"], ["val", "cf_wood_all_2015", "wood:all_2015"], ["val", "cf_wood_all_2025", "wood:all_2025"]]
EXPECTED = {"cf_coal_all_2015": 0.543, "cf_coal_all_2025": 0.488, "cf_geothermal_all_2015": 0.719, "cf_geothermal_all_2025": 0.659, "cf_hydroelectric_all_2015": 0.357, "cf_hydroelectric_all_2025": 0.344, "cf_natural_gas_combined_cycle_2015": 0.558, "cf_natural_gas_combined_cycle_2025": 0.587, "cf_natural_gas_gas_turbine_2015": 0.098, "cf_natural_gas_gas_turbine_2025": 0.136, "cf_natural_gas_internal_combustion_2015": 0.119, "cf_natural_gas_internal_combustion_2025": 0.18, "cf_natural_gas_steam_turbine_2015": 0.113, "cf_natural_gas_steam_turbine_2025": 0.196, "cf_nuclear_all_2015": 0.923, "cf_nuclear_all_2025": 0.911, "cf_other_biomass_all_2015": 0.626, "cf_other_biomass_all_2025": 0.584, "cf_other_fossil_gas_all_2015": 0.608, "cf_other_fossil_gas_all_2025": 0.542, "cf_petroleum_gas_turbine_2015": 0.013, "cf_petroleum_gas_turbine_2025": 0.017, "cf_petroleum_internal_combustion_2015": 0.021, "cf_petroleum_internal_combustion_2025": 0.019, "cf_petroleum_steam_turbine_2015": 0.14, "cf_petroleum_steam_turbine_2025": 0.105, "cf_solar_photovoltaic_2015": 0.255, "cf_solar_photovoltaic_2025": 0.24, "cf_solar_thermal_2015": 0.217, "cf_solar_thermal_2025": 0.236, "cf_wind_all_2015": 0.322, "cf_wind_all_2025": 0.338, "cf_wood_all_2015": 0.593, "cf_wood_all_2025": 0.558}


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines))


def compute(rows, spec):
    by = {}
    for r in rows:
        by.setdefault(r["role"], []).append(r)
    f = {}
    for s in spec:
        op, name = s[0], s[1]
        if op in ("sum", "mean", "val", "max", "min", "count", "argmax", "argmin"):
            vals = [float(r["value"]) for r in by[s[2]]]
            if op == "sum": f[name] = sum(vals)
            elif op == "mean": f[name] = sum(vals) / len(vals)
            elif op == "val":
                assert len(vals) == 1, (name, len(vals)); f[name] = vals[0]
            elif op == "max": f[name] = max(vals)
            elif op == "min": f[name] = min(vals)
            elif op == "count": f[name] = len(vals)
            elif op == "argmax":
                f[name] = max(by[s[2]], key=lambda r: float(r["value"]))["label"]
            elif op == "argmin":
                f[name] = min(by[s[2]], key=lambda r: float(r["value"]))["label"]
        elif op == "pct": f[name] = (f[s[2]] / f[s[3]] - 1) * 100
        elif op == "share": f[name] = f[s[2]] / f[s[3]] * 100
        elif op == "diff": f[name] = f[s[2]] - f[s[3]]
        elif op == "ratio": f[name] = f[s[2]] / f[s[3]]
        elif op == "scale": f[name] = f[s[2]] * s[3]
        elif op == "rank":
            key = [float(r["value"]) for r in by[s[2]] if r["label"] == s[3]]
            assert len(key) == 1, (name, s[3])
            f[name] = 1 + sum(1 for r in by[s[2]] if float(r["value"]) < key[0])
        else:
            raise ValueError(op)
    return f


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q284.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
