"""Reprint the figures of question q674 of chain 920 from q674.csv alone.

How many utilities sell electricity in America, and how many of them serve fewer than a thousand customers?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q674.py [q674.csv]
"""
import csv, os, sys

SPEC = [["val", "utilities_2015", "utilities_2015"], ["val", "utilities_2016", "utilities_2016"], ["val", "utilities_2017", "utilities_2017"], ["val", "utilities_2018", "utilities_2018"], ["val", "utilities_2019", "utilities_2019"], ["val", "utilities_2020", "utilities_2020"], ["val", "utilities_2021", "utilities_2021"], ["val", "utilities_2022", "utilities_2022"], ["val", "utilities_2023", "utilities_2023"], ["val", "utilities_2024", "utilities_2024"], ["val", "utilities_2025", "utilities_2025"]]
EXPECTED = {"utilities_2015": 2273.0, "utilities_2016": 2280.0, "utilities_2017": 2290.0, "utilities_2018": 2296.0, "utilities_2019": 3339.0, "utilities_2020": 1696.0, "utilities_2021": 1698.0, "utilities_2022": 1704.0, "utilities_2023": 1717.0, "utilities_2024": 1703.0, "utilities_2025": 1720.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q674.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
