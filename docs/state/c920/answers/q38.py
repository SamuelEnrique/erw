"""Reprint the figures of question q38 of chain 920 from q38.csv alone.

What was the year's busiest hour on the whole US grid, and was it in summer or winter?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q38.py [q38.csv]
"""
import csv, os, sys

SPEC = [["max", "peak_2019", "y2019"], ["max", "peak_2020", "y2020"], ["max", "peak_2021", "y2021"], ["max", "peak_2022", "y2022"], ["max", "peak_2023", "y2023"], ["max", "peak_2024", "y2024"], ["max", "peak_2025", "y2025"], ["max", "peak_2026", "y2026"], ["argmax", "peak_2019_hour", "y2019"], ["argmax", "peak_2020_hour", "y2020"], ["argmax", "peak_2021_hour", "y2021"], ["argmax", "peak_2022_hour", "y2022"], ["argmax", "peak_2023_hour", "y2023"], ["argmax", "peak_2024_hour", "y2024"], ["argmax", "peak_2025_hour", "y2025"], ["argmax", "peak_2026_hour", "y2026"]]
EXPECTED = {"peak_2019": 710116.0, "peak_2020": 776575.0, "peak_2021": 719652.0, "peak_2022": 742599.0, "peak_2023": 741816.0, "peak_2024": 745020.0, "peak_2025": 760649.0, "peak_2026": 753630.0, "peak_2019_hour": "2019-07-19T21:00:00Z", "peak_2020_hour": "2020-07-13T22:00:00Z", "peak_2021_hour": "2021-08-12T20:00:00Z", "peak_2022_hour": "2022-07-20T21:00:00Z", "peak_2023_hour": "2023-07-27T21:00:00Z", "peak_2024_hour": "2024-07-15T21:00:00Z", "peak_2025_hour": "2025-07-29T21:00:00Z", "peak_2026_hour": "2026-07-02T21:00:00Z"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q38.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
