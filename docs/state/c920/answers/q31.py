"""Reprint the figures of question q31 of chain 920 from q31.csv alone.

Did Texas set a new record for electricity use this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q31.py [q31.csv]
"""
import csv, os, sys

SPEC = [["max", "peak_2019", "y2019"], ["max", "peak_2020", "y2020"], ["max", "peak_2021", "y2021"], ["max", "peak_2022", "y2022"], ["max", "peak_2023", "y2023"], ["max", "peak_2024", "y2024"], ["max", "peak_2025", "y2025"], ["max", "peak_2026", "y2026"], ["argmax", "peak_2026_hour", "y2026"], ["argmax", "peak_2024_hour", "y2024"], ["pct", "2026_vs_2024_pct", "peak_2026", "peak_2024"]]
EXPECTED = {"peak_2019": 74533.0, "peak_2020": 74166.0, "peak_2021": 73476.0, "peak_2022": 79830.0, "peak_2023": 85432.0, "peak_2024": 85544.0, "peak_2025": 83597.0, "peak_2026": 91075.0, "peak_2026_hour": "2026-07-22T22:00:00Z", "peak_2024_hour": "2024-08-20T22:00:00Z", "2026_vs_2024_pct": 6.465678481249415}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q31.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
