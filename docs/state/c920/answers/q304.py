"""Reprint the figures of question q304 of chain 920 from q304.csv alone.

Was summer 2026 hotter than summer 2025, counted in cooling degree days, and than the summers before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q304.py [q304.csv]
"""
import csv, os, sys

SPEC = [["sum", "summer_2024", "s2024"], ["count", "summer_days_2024", "s2024"], ["sum", "ytd_2024", "t2024"], ["count", "ytd_days_2024", "t2024"], ["sum", "summer_2025", "s2025"], ["count", "summer_days_2025", "s2025"], ["sum", "ytd_2025", "t2025"], ["count", "ytd_days_2025", "t2025"], ["sum", "summer_2026", "s2026"], ["count", "summer_days_2026", "s2026"], ["sum", "ytd_2026", "t2026"], ["count", "ytd_days_2026", "t2026"], ["pct", "summer_pct_2026_2024", "summer_2026", "summer_2024"], ["pct", "ytd_pct_2026_2024", "ytd_2026", "ytd_2024"], ["pct", "summer_pct_2026_2025", "summer_2026", "summer_2025"], ["pct", "ytd_pct_2026_2025", "ytd_2026", "ytd_2025"]]
EXPECTED = {"summer_2024": 942.0, "summer_days_2024": 92.0, "ytd_2024": 1352.0, "ytd_days_2024": 295.0, "summer_2025": 911.0, "summer_days_2025": 92.0, "ytd_2025": 1299.0, "ytd_days_2025": 294.0, "summer_2026": 958.0, "summer_days_2026": 92.0, "ytd_2026": 1464.0, "ytd_days_2026": 294.0, "summer_pct_2026_2024": 1.698513800424628, "ytd_pct_2026_2024": 8.284023668639051, "summer_pct_2026_2025": 5.159165751920969, "ytd_pct_2026_2025": 12.702078521939963}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q304.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
