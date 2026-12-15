"""Reprint the figures of question q148 of chain 920 from q148.csv alone.

What was the quietest hour of 2026 on the grid of the lower 48, and how little did it use?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q148.py [q148.csv]
"""
import csv, os, sys

SPEC = [["min", "dmin", "d26"], ["argmin", "dmin_day", "d26"], ["max", "dmax", "d26"], ["argmax", "dmax_day", "d26"], ["ratio", "dratio", "dmax", "dmin"], ["count", "days", "d26"], ["min", "hmin", "h"], ["argmin", "hmin_at", "h"], ["max", "hmax", "h"], ["argmax", "hmax_at", "h"], ["ratio", "hratio", "hmax", "hmin"], ["count", "hours", "h"]]
EXPECTED = {"dmin": 404560.5, "dmin_day": "2026-05-03", "dmax": 637053.8333333334, "dmax_day": "2026-07-02", "dratio": 1.5746812487460673, "days": 343.0, "hmin": 370103.0, "hmin_at": "2026-11-01T09 UTC (2026-11-01 04:00 Eastern)", "hmax": 735139.0, "hmax_at": "2026-09-01T21 UTC (2026-09-01 17:00 Eastern)", "hratio": 1.9863092166234806, "hours": 2640.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q148.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
