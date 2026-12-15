"""Reprint the figures of question q39 of chain 920 from q39.csv alone.

Did spending on building data centers set a record this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q39.py [q39.csv]
"""
import csv, os, sys

SPEC = [["sum", "sum_2019", "y2019"], ["sum", "sum_2020", "y2020"], ["sum", "sum_2021", "y2021"], ["sum", "sum_2022", "y2022"], ["sum", "sum_2023", "y2023"], ["sum", "sum_2024", "y2024"], ["sum", "sum_2025", "y2025"], ["sum", "sum_2026", "y2026"], ["pct", "2026_vs_2025_pct", "sum_2026", "sum_2025"]]
EXPECTED = {"sum_2019": 5602000000.0, "sum_2020": 6086000000.0, "sum_2021": 6421000000.0, "sum_2022": 7960000000.0, "sum_2023": 12240000000.0, "sum_2024": 21185000000.0, "sum_2025": 31920000000.0, "sum_2026": 45226000000.0, "2026_vs_2025_pct": 41.68546365914787}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q39.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
