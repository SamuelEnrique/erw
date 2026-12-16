"""Reprint the figures of question q460 of chain 920 from q460.csv alone.

Did Alberta use more electricity in its busiest hour last winter than ever before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q460.py [q460.csv]
"""
import csv, os, sys

SPEC = [["count", "hours", "all"], ["max", "peak_all", "all"], ["argmax", "peak_all_hour", "all"], ["max", "peak_janfeb_2025", "peak_janfeb_2025"], ["argmax", "peak_janfeb_2025_hour", "peak_janfeb_2025"], ["max", "peak_summer_2025", "peak_summer_2025"], ["argmax", "peak_summer_2025_hour", "peak_summer_2025"], ["max", "peak_winter_2025_26", "peak_winter_2025_26"], ["argmax", "peak_winter_2025_26_hour", "peak_winter_2025_26"], ["max", "peak_summer_2026", "peak_summer_2026"], ["argmax", "peak_summer_2026_hour", "peak_summer_2026"]]
EXPECTED = {"hours": 15853.0, "peak_all": 12785.0, "peak_all_hour": "2025-12-12T00:00:00Z", "peak_janfeb_2025": 12211.0, "peak_janfeb_2025_hour": "2025-02-04T01:00:00Z", "peak_summer_2025": 12005.0, "peak_summer_2025_hour": "2025-08-27T23:00:00Z", "peak_winter_2025_26": 12785.0, "peak_winter_2025_26_hour": "2025-12-12T00:00:00Z", "peak_summer_2026": 12390.0, "peak_summer_2026_hour": "2026-07-17T22:00:00Z"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q460.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
