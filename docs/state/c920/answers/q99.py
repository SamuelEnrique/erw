"""Reprint the figures of question q99 of chain 920 from q99.csv alone.

How often this year did Texas's real-time price pass $1,000, against 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q99.py [q99.csv]
"""
import csv, os, sys

SPEC = [["count", "rt25_days", "rt25_k"], ["max", "rt25_max", "rt25"], ["argmax", "rt25_max_day", "rt25"], ["count", "rt25_n", "rt25"], ["count", "rt26_days", "rt26_k"], ["max", "rt26_max", "rt26"], ["argmax", "rt26_max_day", "rt26"], ["count", "rt26_n", "rt26"], ["max", "da25_max", "da25"], ["argmax", "da25_max_day", "da25"], ["count", "da25_n", "da25"], ["count", "da26_days", "da26_k"], ["max", "da26_max", "da26"], ["argmax", "da26_max_day", "da26"], ["count", "da26_n", "da26"]]
EXPECTED = {"rt25_days": 5.0, "rt25_max": 3553.1, "rt25_max_day": "2025-04-07", "rt25_n": 347.0, "rt26_days": 2.0, "rt26_max": 1281.45, "rt26_max_day": "2026-01-28", "rt26_n": 347.0, "da25_max": 813.12, "da25_max_day": "2025-02-20", "da25_n": 347.0, "da26_days": 2.0, "da26_max": 1817.08, "da26_max_day": "2026-01-26", "da26_n": 345.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q99.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
