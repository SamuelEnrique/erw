"""Reprint the figures of question q419 of chain 920 from q419.csv alone.

How much of Brazil's electricity comes from water?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q419.py [q419.csv]
"""
import csv, os, sys

SPEC = [["sum", "br_total", "br"], ["sum", "br_hydro", "brh"], ["share", "hydro_share_br_2025", "br_hydro", "br_total"], ["sum", "us_hydro", "ush"], ["sum", "us_all", "usall"], ["share", "hydro_share_us_2025", "us_hydro", "us_all"], ["sum", "br_thermal", "br_thermal"], ["share", "thermal_share_br_2025", "br_thermal", "br_total"], ["sum", "br_wind", "br_wind"], ["share", "wind_share_br_2025", "br_wind", "br_total"], ["sum", "br_solar", "br_solar"], ["share", "solar_share_br_2025", "br_solar", "br_total"]]
EXPECTED = {"br_total": 700393164.4015, "br_hydro": 403804854.433, "hydro_share_br_2025": 57.65402561831958, "us_hydro": 241302575.78, "us_all": 4425028525.98, "hydro_share_us_2025": 5.4531304004771215, "br_thermal": 89377242.6395, "thermal_share_br_2025": 12.76101012720115, "br_wind": 115378410.9, "wind_share_br_2025": 16.47337763477363, "br_solar": 91832656.429, "solar_share_br_2025": 13.11158661970564}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q419.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
