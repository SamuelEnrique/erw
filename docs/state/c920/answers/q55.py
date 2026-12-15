"""Reprint the figures of question q55 of chain 920 from q55.csv alone.

Is the US pumping more oil than ever?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q55.py [q55.csv]
"""
import csv, os, sys

SPEC = [["mean", "c2015_kbd", "c2015"], ["mean", "c2016_kbd", "c2016"], ["mean", "c2017_kbd", "c2017"], ["mean", "c2018_kbd", "c2018"], ["mean", "c2019_kbd", "c2019"], ["mean", "c2020_kbd", "c2020"], ["mean", "c2021_kbd", "c2021"], ["mean", "c2022_kbd", "c2022"], ["mean", "c2023_kbd", "c2023"], ["mean", "c2024_kbd", "c2024"], ["mean", "c2025_kbd", "c2025"], ["mean", "c2026_kbd", "c2026"], ["pct", "c_pct", "c2026_kbd", "c2025_kbd"], ["max", "best_month_kbd", "allmonths"], ["argmax", "best_month", "allmonths"]]
EXPECTED = {"c2015_kbd": 9478.0, "c2016_kbd": 8927.857142857143, "c2017_kbd": 9127.142857142857, "c2018_kbd": 10476.142857142857, "c2019_kbd": 12001.714285714286, "c2020_kbd": 11676.42857142857, "c2021_kbd": 11164.42857142857, "c2022_kbd": 11784.857142857143, "c2023_kbd": 12784.0, "c2024_kbd": 13136.42857142857, "c2025_kbd": 13490.857142857143, "c2026_kbd": 13760.857142857143, "c_pct": 2.001355415307726, "best_month_kbd": 13995.0, "best_month": "2025-10"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q55.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
