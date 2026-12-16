"""Reprint the figures of question q553 of chain 920 from q553.csv alone.

What is waiting to connect to Texas's grid: batteries, solar, wind or gas?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q553.py [q553.csv]
"""
import csv, os, sys

SPEC = [["sum", "battery_mw", "battery"], ["sum", "solar_mw", "solar"], ["sum", "wind_mw", "wind"], ["sum", "gas_mw", "gas"], ["sum", "other_mw", "other"], ["sum", "all_mw", "all"], ["share", "battery_share_pct", "battery_mw", "all_mw"], ["share", "solar_share_pct", "solar_mw", "all_mw"], ["share", "wind_share_pct", "wind_mw", "all_mw"], ["share", "gas_share_pct", "gas_mw", "all_mw"], ["count", "battery_positions", "battery"], ["count", "solar_positions", "solar"], ["count", "wind_positions", "wind"], ["count", "gas_positions", "gas"]]
EXPECTED = {"battery_mw": 152388.89, "solar_mw": 140923.05, "wind_mw": 44442.39, "gas_mw": 88178.17, "other_mw": 4300.15, "all_mw": 430232.65, "battery_share_pct": 35.42011281570564, "solar_share_pct": 32.75508030364501, "wind_share_pct": 10.329850605248113, "gas_share_pct": 20.4954621644824, "battery_positions": 815.0, "solar_positions": 555.0, "wind_positions": 121.0, "gas_positions": 139.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q553.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
