"""Reprint the figures of question q407 of chain 920 from q407.csv alone.

How much oil still moves by train, against the years of the oil-train boom?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q407.py [q407.csv]
"""
import csv, os, sys

SPEC = [["sum", "kbbl_2010", "y2010"], ["sum", "kbbl_2011", "y2011"], ["sum", "kbbl_2012", "y2012"], ["sum", "kbbl_2013", "y2013"], ["sum", "kbbl_2014", "y2014"], ["sum", "kbbl_2015", "y2015"], ["sum", "kbbl_2016", "y2016"], ["sum", "kbbl_2017", "y2017"], ["sum", "kbbl_2018", "y2018"], ["sum", "kbbl_2019", "y2019"], ["sum", "kbbl_2020", "y2020"], ["sum", "kbbl_2021", "y2021"], ["sum", "kbbl_2022", "y2022"], ["sum", "kbbl_2023", "y2023"], ["sum", "kbbl_2024", "y2024"], ["sum", "kbbl_2025", "y2025"], ["sum", "kbbl_2026", "y2026"]]
EXPECTED = {"kbbl_2010": 5653.0, "kbbl_2011": 19715.0, "kbbl_2012": 103620.0, "kbbl_2013": 214518.0, "kbbl_2014": 289117.0, "kbbl_2015": 258058.0, "kbbl_2016": 137726.0, "kbbl_2017": 85039.0, "kbbl_2018": 99852.0, "kbbl_2019": 125018.0, "kbbl_2020": 93063.0, "kbbl_2021": 64842.0, "kbbl_2022": 52068.0, "kbbl_2023": 65158.0, "kbbl_2024": 86534.0, "kbbl_2025": 77835.0, "kbbl_2026": 52280.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q407.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
