"""Reprint the figures of question q293 of chain 920 from q293.csv alone.

How much more does a gallon of regular gasoline cost on the West Coast than on the Gulf Coast?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q293.py [q293.csv]
"""
import csv, os, sys

SPEC = [["mean", "US_2025", "US_2025"], ["mean", "East_Coast_2025", "East Coast_2025"], ["mean", "Midwest_2025", "Midwest_2025"], ["mean", "Gulf_Coast_2025", "Gulf Coast_2025"], ["mean", "Rocky_Mountain_2025", "Rocky Mountain_2025"], ["mean", "West_Coast_2025", "West Coast_2025"], ["mean", "California_2025", "California_2025"], ["mean", "West_Coast_without_California_2025", "West Coast without California_2025"], ["diff", "gap_2025", "West_Coast_2025", "Gulf_Coast_2025"], ["pct", "gap_pct_2025", "West_Coast_2025", "Gulf_Coast_2025"], ["mean", "US_2026", "US_2026"], ["mean", "East_Coast_2026", "East Coast_2026"], ["mean", "Midwest_2026", "Midwest_2026"], ["mean", "Gulf_Coast_2026", "Gulf Coast_2026"], ["mean", "Rocky_Mountain_2026", "Rocky Mountain_2026"], ["mean", "West_Coast_2026", "West Coast_2026"], ["mean", "California_2026", "California_2026"], ["mean", "West_Coast_without_California_2026", "West Coast without California_2026"], ["diff", "gap_2026", "West_Coast_2026", "Gulf_Coast_2026"], ["pct", "gap_pct_2026", "West_Coast_2026", "Gulf_Coast_2026"]]
EXPECTED = {"US_2025": 3.097480769230769, "East_Coast_2025": 2.980173076923077, "Midwest_2025": 2.9441346153846153, "Gulf_Coast_2025": 2.677057692307692, "Rocky_Mountain_2025": 3.021826923076923, "West_Coast_2025": 4.094096153846154, "California_2025": 4.4096730769230765, "West_Coast_without_California_2025": 3.748673076923077, "gap_2025": 1.417038461538462, "gap_pct_2025": 52.932682982896, "US_2026": 3.854428571428571, "East_Coast_2026": 3.722387755102041, "Midwest_2026": 3.6573877551020404, "Gulf_Coast_2026": 3.399714285714286, "Rocky_Mountain_2026": 3.794204081632653, "West_Coast_2026": 4.986979591836735, "California_2026": 5.365285714285714, "West_Coast_without_California_2026": 4.538755102040817, "gap_2026": 1.587265306122449, "gap_pct_2026": 46.68819708739029}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q293.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
