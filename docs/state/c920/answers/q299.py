"""Reprint the figures of question q299 of chain 920 from q299.csv alone.

Was the busiest day of 2026 on the lower 48's grid busier than any day before it?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q299.py [q299.csv]
"""
import csv, os, sys

SPEC = [["max", "max_2019", "d2019"], ["argmax", "day_2019", "d2019"], ["count", "days_2019", "d2019"], ["max", "max_2020", "d2020"], ["argmax", "day_2020", "d2020"], ["count", "days_2020", "d2020"], ["max", "max_2021", "d2021"], ["argmax", "day_2021", "d2021"], ["count", "days_2021", "d2021"], ["max", "max_2022", "d2022"], ["argmax", "day_2022", "d2022"], ["count", "days_2022", "d2022"], ["max", "max_2023", "d2023"], ["argmax", "day_2023", "d2023"], ["count", "days_2023", "d2023"], ["max", "max_2024", "d2024"], ["argmax", "day_2024", "d2024"], ["count", "days_2024", "d2024"], ["max", "max_2025", "d2025"], ["argmax", "day_2025", "d2025"], ["count", "days_2025", "d2025"], ["max", "max_2026", "d2026"], ["argmax", "day_2026", "d2026"], ["count", "days_2026", "d2026"]]
EXPECTED = {"max_2019": 14183758.0, "day_2019": "2019-07-19", "days_2019": 365.0, "max_2020": 13690970.0, "day_2020": "2020-07-20", "days_2020": 366.0, "max_2021": 14192700.0, "day_2021": "2021-08-12", "days_2021": 365.0, "max_2022": 14798640.0, "day_2022": "2022-07-20", "days_2022": 365.0, "max_2023": 14768579.0, "day_2023": "2023-07-27", "days_2023": 365.0, "max_2024": 14842467.0, "day_2024": "2024-07-15", "days_2024": 366.0, "max_2025": 15349589.0, "day_2025": "2025-07-29", "days_2025": 365.0, "max_2026": 15289292.0, "day_2026": "2026-07-02", "days_2026": 344.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q299.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
