"""Reprint the figures of question q258 of chain 920 from q258.csv alone.

How many power plants does the country have, and what share of them are solar farms?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q258.py [q258.csv]
"""
import csv, os, sys

SPEC = [["count", "n_unknown", "pl_unknown"], ["sum", "mw_unknown", "pl_unknown"], ["count", "n_biomass", "pl_biomass"], ["sum", "mw_biomass", "pl_biomass"], ["count", "n_coal", "pl_coal"], ["sum", "mw_coal", "pl_coal"], ["count", "n_geothermal", "pl_geothermal"], ["sum", "mw_geothermal", "pl_geothermal"], ["count", "n_hydro", "pl_hydro"], ["sum", "mw_hydro", "pl_hydro"], ["count", "n_natural_gas", "pl_natural_gas"], ["sum", "mw_natural_gas", "pl_natural_gas"], ["count", "n_nuclear", "pl_nuclear"], ["sum", "mw_nuclear", "pl_nuclear"], ["count", "n_other", "pl_other"], ["sum", "mw_other", "pl_other"], ["count", "n_petroleum", "pl_petroleum"], ["sum", "mw_petroleum", "pl_petroleum"], ["count", "n_solar", "pl_solar"], ["sum", "mw_solar", "pl_solar"], ["count", "n_storage", "pl_storage"], ["sum", "mw_storage", "pl_storage"], ["count", "n_wind", "pl_wind"], ["sum", "mw_wind", "pl_wind"]]
EXPECTED = {"n_unknown": 1.0, "mw_unknown": 60.5, "n_biomass": 534.0, "mw_biomass": 11964.0, "n_coal": 187.0, "mw_coal": 177119.2, "n_geothermal": 64.0, "mw_geothermal": 3948.6, "n_hydro": 1317.0, "mw_hydro": 76056.5, "n_natural_gas": 1907.0, "mw_natural_gas": 574428.5, "n_nuclear": 54.0, "mw_nuclear": 103219.8, "n_other": 61.0, "mw_other": 2519.3, "n_petroleum": 594.0, "mw_petroleum": 27276.0, "n_solar": 7598.0, "mw_solar": 190149.9, "n_storage": 652.0, "mw_storage": 60263.8, "n_wind": 1371.0, "mw_wind": 168172.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q258.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
