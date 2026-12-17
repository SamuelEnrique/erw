"""Reprint the figures of question q455 of chain 920 from q455.csv alone.

How fast do the utilities themselves expect their busiest hour to grow over the next ten years, in their newest filings against five years earlier?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q455.py [q455.csv]
"""
import csv, os, sys

SPEC = [["count", "areas_2007", "r2007"], ["count", "areas_2008", "r2008"], ["count", "areas_2009", "r2009"], ["count", "areas_2010", "r2010"], ["count", "areas_2011", "r2011"], ["count", "areas_2012", "r2012"], ["count", "areas_2013", "r2013"], ["count", "areas_2014", "r2014"], ["count", "areas_2015", "r2015"], ["count", "areas_2016", "r2016"], ["count", "areas_2017", "r2017"], ["count", "areas_2018", "r2018"], ["count", "areas_2019", "r2019"], ["count", "areas_2020", "r2020"], ["count", "areas_2021", "r2021"], ["count", "areas_2022", "r2022"], ["count", "areas_2023", "r2023"], ["count", "areas_2024", "r2024"], ["count", "areas_2025", "r2025"]]
EXPECTED = {"areas_2007": 147.0, "areas_2008": 148.0, "areas_2009": 124.0, "areas_2010": 123.0, "areas_2011": 119.0, "areas_2012": 119.0, "areas_2013": 117.0, "areas_2014": 98.0, "areas_2015": 98.0, "areas_2016": 97.0, "areas_2017": 95.0, "areas_2018": 95.0, "areas_2019": 93.0, "areas_2020": 93.0, "areas_2021": 86.0, "areas_2022": 89.0, "areas_2023": 88.0, "areas_2024": 88.0, "areas_2025": 87.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q455.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
