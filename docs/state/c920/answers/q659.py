"""Reprint the figures of question q659 of chain 920 from q659.csv alone.

In which month does Peru make the most electricity, and did 2025 make more than 2024?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q659.py [q659.csv]
"""
import csv, os, sys

SPEC = [["sum", "total_mwh_2025", "t2025"], ["sum", "total_mwh_2024", "t2024"], ["pct", "pct_2025_on_2024", "total_mwh_2025", "total_mwh_2024"], ["argmax", "top_month_2025", "t2025"], ["sum", "h1_2025", "h2025"], ["sum", "h1_2026", "h2026"], ["count", "months_2026", "h2026"], ["pct", "pct_h1_2026_on_2025", "h1_2026", "h1_2025"]]
EXPECTED = {"total_mwh_2025": 65109261.055, "total_mwh_2024": 63565113.14, "pct_2025_on_2024": 2.429238050122029, "top_month_2025": "2025-03", "h1_2025": 32366680.155, "h1_2026": 33859037.392, "months_2026": 6.0, "pct_h1_2026_on_2025": 4.610782538874192}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q659.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
