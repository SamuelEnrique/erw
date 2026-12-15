"""Reprint the figures of question q34 of chain 920 from q34.csv alone.

What was the dearest hour of the year for power in Texas, and when was it?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q34.py [q34.csv]
"""
import csv, os, sys

SPEC = [["max", "dearest_day_2024", "mean2024"], ["argmax", "dearest_day_2024_date", "mean2024"], ["max", "dearest_interval_2024", "max2024"], ["argmax", "dearest_interval_2024_date", "max2024"], ["min", "cheapest_day_2024", "mean2024"], ["argmin", "cheapest_day_2024_date", "mean2024"], ["mean", "mean_day_2024", "mean2024"], ["max", "dearest_day_2025", "mean2025"], ["argmax", "dearest_day_2025_date", "mean2025"], ["max", "dearest_interval_2025", "max2025"], ["argmax", "dearest_interval_2025_date", "max2025"], ["min", "cheapest_day_2025", "mean2025"], ["argmin", "cheapest_day_2025_date", "mean2025"], ["mean", "mean_day_2025", "mean2025"], ["max", "dearest_day_2026", "mean2026"], ["argmax", "dearest_day_2026_date", "mean2026"], ["max", "dearest_interval_2026", "max2026"], ["argmax", "dearest_interval_2026_date", "max2026"], ["min", "cheapest_day_2026", "mean2026"], ["argmin", "cheapest_day_2026_date", "mean2026"], ["mean", "mean_day_2026", "mean2026"]]
EXPECTED = {"dearest_day_2024": 345.9856, "dearest_day_2024_date": "2024-05-08", "dearest_interval_2024": 4981.33, "dearest_interval_2024_date": "2024-05-08", "cheapest_day_2024": -2.3852, "cheapest_day_2024_date": "2024-04-13", "mean_day_2024": 26.825160382513662, "dearest_day_2025": 136.1603, "dearest_day_2025_date": "2025-05-16", "dearest_interval_2025": 3553.1, "dearest_interval_2025_date": "2025-04-07", "cheapest_day_2025": -10.6556, "cheapest_day_2025_date": "2025-01-05", "mean_day_2025": 32.49130821917808, "dearest_day_2026": 262.8035, "dearest_day_2026_date": "2026-01-25", "dearest_interval_2026": 1281.45, "dearest_interval_2026_date": "2026-01-28", "cheapest_day_2026": 3.31, "cheapest_day_2026_date": "2026-02-24", "mean_day_2026": 31.815169452449567}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q34.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
