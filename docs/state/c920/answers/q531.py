"""Reprint the figures of question q531 of chain 920 from q531.csv alone.

What does a large solar farm cost to build now, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q531.py [q531.csv]
"""
import csv, os, sys

SPEC = [["count", "lcoe_n_2010", "lcoe_2010"], ["count", "lcoe_n_2011", "lcoe_2011"], ["count", "lcoe_n_2012", "lcoe_2012"], ["count", "lcoe_n_2013", "lcoe_2013"], ["count", "lcoe_n_2014", "lcoe_2014"], ["count", "lcoe_n_2015", "lcoe_2015"], ["count", "lcoe_n_2016", "lcoe_2016"], ["count", "lcoe_n_2017", "lcoe_2017"], ["count", "lcoe_n_2018", "lcoe_2018"], ["count", "lcoe_n_2019", "lcoe_2019"], ["count", "lcoe_n_2020", "lcoe_2020"], ["count", "lcoe_n_2021", "lcoe_2021"], ["count", "lcoe_n_2022", "lcoe_2022"], ["count", "lcoe_n_2023", "lcoe_2023"], ["count", "lcoe_n_2024", "lcoe_2024"], ["count", "ppa_n_2024", "ppa_2024"], ["count", "ppa_n_2014", "ppa_2014"]]
EXPECTED = {"lcoe_n_2010": 10.0, "lcoe_n_2011": 29.0, "lcoe_n_2012": 41.0, "lcoe_n_2013": 38.0, "lcoe_n_2014": 63.0, "lcoe_n_2015": 87.0, "lcoe_n_2016": 147.0, "lcoe_n_2017": 163.0, "lcoe_n_2018": 94.0, "lcoe_n_2019": 102.0, "lcoe_n_2020": 157.0, "lcoe_n_2021": 129.0, "lcoe_n_2022": 139.0, "lcoe_n_2023": 197.0, "lcoe_n_2024": 227.0, "ppa_n_2024": 30.0, "ppa_n_2014": 25.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q531.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
