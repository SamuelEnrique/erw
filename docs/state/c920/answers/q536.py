"""Reprint the figures of question q536 of chain 920 from q536.csv alone.

How much of America's coal goes to steel mills and factories, against power plants?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q536.py [q536.csv]
"""
import csv, os, sys

SPEC = [["sum", "total_tons", "all"], ["sum", "tons_coke_plant", "c_coke_plant"], ["sum", "tons_commercial_institutional", "c_commercial_institutional"], ["sum", "tons_electric_power_sector", "c_electric_power_sector"], ["sum", "tons_industrial_plants_excluding_coke", "c_industrial_plants_excluding_coke"], ["share", "share_pct_coke_plant", "tons_coke_plant", "total_tons"], ["share", "share_pct_commercial_institutional", "tons_commercial_institutional", "total_tons"], ["share", "share_pct_electric_power_sector", "tons_electric_power_sector", "total_tons"], ["share", "share_pct_industrial_plants_excluding_coke", "tons_industrial_plants_excluding_coke", "total_tons"]]
EXPECTED = {"total_tons": 787828925.0, "tons_coke_plant": 29899660.0, "tons_commercial_institutional": 1245332.0, "tons_electric_power_sector": 713078347.0, "tons_industrial_plants_excluding_coke": 43605586.0, "share_pct_coke_plant": 3.795197034686179, "share_pct_commercial_institutional": 0.1580713731727989, "share_pct_electric_power_sector": 90.51182615565936, "share_pct_industrial_plants_excluding_coke": 5.534905436481657}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q536.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
