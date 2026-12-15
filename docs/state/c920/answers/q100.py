"""Reprint the figures of question q100 of chain 920 from q100.csv alone.

What was the cleanest day of 2026 on the whole US grid, in CO2 for each unit of power, and the dirtiest?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q100.py [q100.csv]
"""
import csv, os, sys

SPEC = [["min", "min26", "c26"], ["argmin", "min26_day", "c26"], ["max", "max26", "c26"], ["argmax", "max26_day", "c26"], ["mean", "mean26", "c26"], ["min", "min25", "c25full"], ["argmin", "min25_day", "c25full"], ["max", "max25", "c25full"], ["argmax", "max25_day", "c25full"], ["mean", "mean25_same", "c25"], ["ratio", "max_over_min26", "max26", "min26"], ["pct", "mean_pct", "mean26", "mean25_same"]]
EXPECTED = {"min26": 246.9406, "min26_day": "2026-03-22", "max26": 424.6793, "max26_day": "2026-01-25", "mean26": 329.3742864864865, "min25": 265.5781, "min25_day": "2025-04-13", "max25": 424.1132, "max25_day": "2025-01-07", "mean25_same": 343.67475405405406, "max_over_min26": 1.7197629713380467, "mean_pct": -4.161046861567952}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q100.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
