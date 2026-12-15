"""Reprint the figures of question q32 of chain 920 from q32.csv alone.

What was the largest share of the country's power that wind and sun supplied in a single hour this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q32.py [q32.csv]
"""
import csv, os, sys

SPEC = [["val", "ercot_2019", "ercot_2019"], ["val", "ercot_2020", "ercot_2020"], ["val", "ercot_2021", "ercot_2021"], ["val", "ercot_2022", "ercot_2022"], ["val", "ercot_2023", "ercot_2023"], ["val", "ercot_2024", "ercot_2024"], ["val", "ercot_2025", "ercot_2025"], ["val", "ercot_2026", "ercot_2026"], ["argmax", "ercot_2026_hour", "ercot_2026"], ["val", "caiso_2019", "caiso_2019"], ["val", "caiso_2020", "caiso_2020"], ["val", "caiso_2021", "caiso_2021"], ["val", "caiso_2022", "caiso_2022"], ["val", "caiso_2023", "caiso_2023"], ["val", "caiso_2024", "caiso_2024"], ["val", "caiso_2025", "caiso_2025"], ["val", "caiso_2026", "caiso_2026"], ["argmax", "caiso_2026_hour", "caiso_2026"]]
EXPECTED = {"ercot_2019": 56.02, "ercot_2020": 59.11, "ercot_2021": 66.1, "ercot_2022": 69.99, "ercot_2023": 67.99, "ercot_2024": 74.01, "ercot_2025": 75.91, "ercot_2026": 78.27, "ercot_2026_hour": "2026-03-14T19:00:00Z (eia930)", "caiso_2019": 71.82, "caiso_2020": 70.56, "caiso_2021": 79.88, "caiso_2022": 76.43, "caiso_2023": 69.15, "caiso_2024": 73.65, "caiso_2025": 77.66, "caiso_2026": 87.69, "caiso_2026_hour": "2026-09-13T20:00:00Z (caiso)"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q32.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
