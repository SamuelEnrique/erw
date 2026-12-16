"""Reprint the figures of question q303 of chain 920 from q303.csv alone.

For how many hours of 2026 did the lower 48 use more than 90% of its busiest hour?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q303.py [q303.csv]
"""
import csv, os, sys

SPEC = [["max", "max_2025", "d2025"], ["argmax", "max_day_2025", "d2025"], ["mean", "mean_2025", "d2025"], ["count", "days_2025", "d2025"], ["count", "hi_days_2025", "hi2025"], ["share", "mean_share_2025", "mean_2025", "max_2025"], ["share", "hi_share_2025", "hi_days_2025", "days_2025"], ["max", "max_2026", "d2026"], ["argmax", "max_day_2026", "d2026"], ["mean", "mean_2026", "d2026"], ["count", "days_2026", "d2026"], ["count", "hi_days_2026", "hi2026"], ["share", "mean_share_2026", "mean_2026", "max_2026"], ["share", "hi_share_2026", "hi_days_2026", "days_2026"]]
EXPECTED = {"max_2025": 15349589.0, "max_day_2025": "2025-07-29", "mean_2025": 11776186.320547946, "days_2025": 365.0, "hi_days_2025": 42.0, "mean_share_2025": 76.71988038603473, "hi_share_2025": 11.506849315068493, "max_2026": 15289292.0, "max_day_2026": "2026-07-02", "mean_2026": 12096973.433139535, "days_2026": 344.0, "hi_days_2026": 71.0, "mean_share_2026": 79.12055988687726, "hi_share_2026": 20.63953488372093}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q303.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
