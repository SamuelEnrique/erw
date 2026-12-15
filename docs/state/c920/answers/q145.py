"""Reprint the figures of question q145 of chain 920 from q145.csv alone.

Did the country make more ethanol for gasoline this year than last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q145.py [q145.csv]
"""
import csv, os, sys

SPEC = [["mean", "e2011", "e2011"], ["mean", "e2012", "e2012"], ["mean", "e2013", "e2013"], ["mean", "e2014", "e2014"], ["mean", "e2015", "e2015"], ["mean", "e2016", "e2016"], ["mean", "e2017", "e2017"], ["mean", "e2018", "e2018"], ["mean", "e2019", "e2019"], ["mean", "e2020", "e2020"], ["mean", "e2021", "e2021"], ["mean", "e2022", "e2022"], ["mean", "e2023", "e2023"], ["mean", "e2024", "e2024"], ["mean", "e2025", "e2025"], ["mean", "e2026", "e2026"], ["pct", "pct25", "e2026", "e2025"]]
EXPECTED = {"e2011": 900.7142857142857, "e2012": 887.4285714285714, "e2013": 845.2857142857143, "e2014": 925.2857142857143, "e2015": 960.1428571428571, "e2016": 989.0, "e2017": 1029.5714285714287, "e2018": 1052.2857142857142, "e2019": 1032.7142857142858, "e2020": 873.8571428571429, "e2021": 953.5714285714286, "e2022": 1014.2857142857143, "e2023": 1003.2857142857143, "e2024": 1039.857142857143, "e2025": 1064.0, "e2026": 1096.142857142857, "pct25": 3.0209452201933384}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q145.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
