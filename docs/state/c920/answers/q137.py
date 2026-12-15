"""Reprint the figures of question q137 of chain 920 from q137.csv alone.

Does the United States now sell more oil and fuel abroad than it buys?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q137.py [q137.csv]
"""
import csv, os, sys

SPEC = [["mean", "t2010", "t2010"], ["mean", "t2011", "t2011"], ["mean", "t2012", "t2012"], ["mean", "t2013", "t2013"], ["mean", "t2014", "t2014"], ["mean", "t2015", "t2015"], ["mean", "t2016", "t2016"], ["mean", "t2017", "t2017"], ["mean", "t2018", "t2018"], ["mean", "t2019", "t2019"], ["mean", "t2020", "t2020"], ["mean", "t2021", "t2021"], ["mean", "t2022", "t2022"], ["mean", "t2023", "t2023"], ["mean", "t2024", "t2024"], ["mean", "t2025", "t2025"], ["mean", "t26", "t26"], ["mean", "c26", "c26"], ["mean", "p26", "p26"], ["count", "months26", "t26"]]
EXPECTED = {"t2010": 9439.916666666666, "t2011": 8447.083333333334, "t2012": 7393.916666666667, "t2013": 6236.0, "t2014": 5068.25, "t2015": 4708.0, "t2016": 4795.833333333333, "t2017": 3765.0, "t2018": 2343.0, "t2019": 664.3333333333334, "t2020": -634.3333333333334, "t2021": -58.0, "t2022": -1187.1666666666667, "t2023": -1698.5833333333333, "t2024": -2274.25, "t2025": -2850.3333333333335, "t26": -4227.857142857143, "c26": 1716.7142857142858, "p26": -5944.857142857143, "months26": 7.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q137.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
