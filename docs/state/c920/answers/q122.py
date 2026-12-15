"""Reprint the figures of question q122 of chain 920 from q122.csv alone.

What did natural gas cost at the main US trading hub in 2026, against 2025, and what was its dearest day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q122.py [q122.csv]
"""
import csv, os, sys

SPEC = [["mean", "hh26", "hh26"], ["mean", "hh25", "hh25"], ["pct", "hh_pct", "hh26", "hh25"], ["max", "hh_max26", "hh26"], ["argmax", "hh_max26_day", "hh26"], ["min", "hh_min26", "hh26"], ["argmin", "hh_min26_day", "hh26"], ["max", "hh_max25", "hh25"], ["argmax", "hh_max25_day", "hh25"], ["count", "hh_days26", "hh26"]]
EXPECTED = {"hh26": 3.386059322033898, "hh25": 3.4896551724137934, "hh_pct": -2.9686557915187373, "hh_max26": 30.72, "hh_max26_day": "2026-01-23", "hh_min26": 2.42, "hh_min26_day": "2026-10-30", "hh_max25": 9.86, "hh_max25_day": "2025-01-17", "hh_days26": 236.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q122.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
