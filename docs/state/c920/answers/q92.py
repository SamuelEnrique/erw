"""Reprint the figures of question q92 of chain 920 from q92.csv alone.

Which power plants are planned to close in 2027, and how much coal is among them?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q92.py [q92.csv]
"""
import csv, os, sys

SPEC = [["sum", "all_mw", "r_all"], ["count", "all_units", "r_all"], ["max", "largest_mw", "r_all"], ["argmax", "largest", "r_all"], ["sum", "biomass_mw", "r_biomass"], ["count", "biomass_units", "r_biomass"], ["share", "biomass_share_pct", "biomass_mw", "all_mw"], ["sum", "coal_mw", "r_coal"], ["count", "coal_units", "r_coal"], ["share", "coal_share_pct", "coal_mw", "all_mw"], ["sum", "hydro_mw", "r_hydro"], ["count", "hydro_units", "r_hydro"], ["share", "hydro_share_pct", "hydro_mw", "all_mw"], ["sum", "natural_gas_mw", "r_natural_gas"], ["count", "natural_gas_units", "r_natural_gas"], ["share", "natural_gas_share_pct", "natural_gas_mw", "all_mw"], ["sum", "petroleum_mw", "r_petroleum"], ["count", "petroleum_units", "r_petroleum"], ["share", "petroleum_share_pct", "petroleum_mw", "all_mw"], ["sum", "solar_mw", "r_solar"], ["count", "solar_units", "r_solar"], ["share", "solar_share_pct", "solar_mw", "all_mw"], ["sum", "storage_mw", "r_storage"], ["count", "storage_units", "r_storage"], ["share", "storage_share_pct", "storage_mw", "all_mw"], ["sum", "wind_mw", "r_wind"], ["count", "wind_units", "r_wind"], ["share", "wind_share_pct", "wind_mw", "all_mw"], ["sum", "ret26_mw", "ret26"]]
EXPECTED = {"all_mw": 10776.7, "all_units": 70.0, "largest_mw": 806.0, "largest": "CA Ormond Beach", "biomass_mw": 18.5, "biomass_units": 19.0, "biomass_share_pct": 0.17166665120120259, "coal_mw": 7077.5, "coal_units": 19.0, "coal_share_pct": 65.67409318251413, "hydro_mw": 2.9, "hydro_units": 2.0, "hydro_share_pct": 0.026909907485593916, "natural_gas_mw": 3581.0, "natural_gas_units": 18.0, "natural_gas_share_pct": 33.22909610548683, "petroleum_mw": 12.0, "petroleum_units": 6.0, "petroleum_share_pct": 0.11135134131969897, "solar_mw": 3.8000000000000003, "solar_units": 4.0, "solar_share_pct": 0.03526125808457135, "storage_mw": 1.0, "storage_units": 1.0, "storage_share_pct": 0.009279278443308246, "wind_mw": 80.0, "wind_units": 1.0, "wind_share_pct": 0.7423422754646598, "ret26_mw": 2233.8}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q92.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
