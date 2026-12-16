"""Reprint the figures of question q469 of chain 920 from q469.csv alone.

How much battery capacity is waiting to connect to the grid, against solar?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q469.py [q469.csv]
"""
import csv, os, sys

SPEC = [["sum", "battery_parts_mw", "battery_parts"], ["sum", "solar_parts_mw", "solar_parts"], ["share", "battery_on_solar_parts", "battery_parts_mw", "solar_parts_mw"], ["sum", "mw_all", "all"], ["count", "n_all", "all"], ["sum", "mw_Battery", "Battery"], ["count", "n_Battery", "Battery"], ["sum", "mw_Solar", "Solar"], ["count", "n_Solar", "Solar"], ["sum", "mw_Solar+Battery", "Solar+Battery"], ["count", "n_Solar+Battery", "Solar+Battery"], ["sum", "mw_Wind", "Wind"], ["count", "n_Wind", "Wind"], ["sum", "mw_Gas", "Gas"], ["count", "n_Gas", "Gas"]]
EXPECTED = {"battery_parts_mw": 544128.1977656098, "solar_parts_mw": 772574.1020234873, "battery_on_solar_parts": 70.43055110706618, "mw_all": 1864769.8021490783, "n_all": 8513.0, "mw_Battery": 385329.80619320984, "n_Battery": 2078.0, "mw_Solar": 396614.7226106874, "n_Solar": 2742.0, "mw_Solar+Battery": 503794.2432052, "n_Solar+Battery": 1716.0, "mw_Wind": 177763.7903991417, "n_Wind": 751.0, "mw_Gas": 240023.853, "n_Gas": 622.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q469.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
