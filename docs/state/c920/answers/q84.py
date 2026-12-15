"""Reprint the figures of question q84 of chain 920 from q84.csv alone.

How many hours of 2026 did Texas's demand pass 80 GW, against 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q84.py [q84.csv]
"""
import csv, os, sys

SPEC = [["count", "hours26", "h26"], ["count", "hours25", "h25"], ["val", "max26_mw", "max26"], ["argmax", "max26_hour", "max26"], ["val", "max25_mw", "max25"], ["argmax", "max25_hour", "max25"], ["max", "max_2019_2025_mw", "ymax_before"], ["argmax", "max_2019_2025_year", "ymax_before"], ["diff", "above_old_max_mw", "max26_mw", "max_2019_2025_mw"], ["mean", "summer26_degF", "t26"], ["mean", "summer25_degF", "t25"], ["mean", "summer23_degF", "t23"], ["diff", "summer26_vs_25_degF", "summer26_degF", "summer25_degF"], ["diff", "summer26_vs_23_degF", "summer26_degF", "summer23_degF"]]
EXPECTED = {"hours26": 636.0, "hours25": 118.0, "max26_mw": 91075.0, "max26_hour": "2026-07-22 17:00", "max25_mw": 83597.0, "max25_hour": "2025-08-18 17:00", "max_2019_2025_mw": 85544.0, "max_2019_2025_year": "2024", "above_old_max_mw": 5531.0, "summer26_degF": 84.36666666666667, "summer25_degF": 82.33333333333333, "summer23_degF": 85.36666666666667, "summer26_vs_25_degF": 2.0333333333333456, "summer26_vs_23_degF": -1.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q84.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
