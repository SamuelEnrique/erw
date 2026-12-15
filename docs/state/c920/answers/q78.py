"""Reprint the figures of question q78 of chain 920 from q78.csv alone.

What was Texas's single dearest hour of power in 2026, and what was going on?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q78.py [q78.csv]
"""
import csv, os, sys

SPEC = [["max", "rt_2026_max", "rt_2026"], ["argmax", "rt_2026_day", "rt_2026"], ["max", "rt_2025_max", "rt_2025"], ["argmax", "rt_2025_day", "rt_2025"], ["max", "da_2026_max", "da_2026"], ["argmax", "da_2026_day", "da_2026"], ["max", "da_2025_max", "da_2025"], ["argmax", "da_2025_day", "da_2025"]]
EXPECTED = {"rt_2026_max": 1281.45, "rt_2026_day": "2026-01-28", "rt_2025_max": 3553.1, "rt_2025_day": "2025-04-07", "da_2026_max": 1817.08, "da_2026_day": "2026-01-26", "da_2025_max": 813.12, "da_2025_day": "2025-02-20"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q78.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
