"""Reprint the figures of question q57 of chain 920 from q57.csv alone.

Did any grid ask people to save electricity this year, and how often against last year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q57.py [q57.csv]
"""
import csv, os, sys

SPEC = [["sum", "ercot_2019", "ercot_2019"], ["sum", "ercot_2020", "ercot_2020"], ["sum", "ercot_2021", "ercot_2021"], ["sum", "ercot_2022", "ercot_2022"], ["sum", "ercot_2023", "ercot_2023"], ["sum", "ercot_2024", "ercot_2024"], ["sum", "ercot_2025", "ercot_2025"], ["sum", "ercot_2026", "ercot_2026"], ["sum", "caiso_2019", "caiso_2019"], ["sum", "caiso_2020", "caiso_2020"], ["sum", "caiso_2021", "caiso_2021"], ["sum", "caiso_2022", "caiso_2022"], ["sum", "caiso_2023", "caiso_2023"], ["sum", "caiso_2024", "caiso_2024"], ["sum", "caiso_2025", "caiso_2025"], ["sum", "caiso_2026", "caiso_2026"], ["count", "caiso_2019_days", "caiso_2019_days"], ["count", "caiso_2020_days", "caiso_2020_days"], ["count", "caiso_2021_days", "caiso_2021_days"], ["count", "caiso_2022_days", "caiso_2022_days"], ["count", "ercot_2019_days", "ercot_2019_days"], ["count", "ercot_2021_days", "ercot_2021_days"], ["count", "ercot_2022_days", "ercot_2022_days"], ["count", "ercot_2023_days", "ercot_2023_days"], ["count", "ercot_2024_days", "ercot_2024_days"]]
EXPECTED = {"ercot_2019": 1.0, "ercot_2020": 0.0, "ercot_2021": 4.0, "ercot_2022": 4.0, "ercot_2023": 13.0, "ercot_2024": 2.0, "ercot_2025": 0.0, "ercot_2026": 0.0, "caiso_2019": 1.0, "caiso_2020": 28.0, "caiso_2021": 8.0, "caiso_2022": 11.0, "caiso_2023": 0.0, "caiso_2024": 0.0, "caiso_2025": 0.0, "caiso_2026": 0.0, "caiso_2019_days": 1.0, "caiso_2020_days": 10.0, "caiso_2021_days": 8.0, "caiso_2022_days": 11.0, "ercot_2019_days": 1.0, "ercot_2021_days": 4.0, "ercot_2022_days": 3.0, "ercot_2023_days": 12.0, "ercot_2024_days": 2.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q57.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
