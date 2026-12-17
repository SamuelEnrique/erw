"""Reprint the figures of question q453 of chain 920 from q453.csv alone.

Are more wind turbines being ordered now than a few years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q453.py [q453.csv]
"""
import csv, os, sys

SPEC = [["count", "orders", "all"], ["count", "orders_1997", "o1997"], ["count", "orders_1998", "o1998"], ["count", "orders_2000", "o2000"], ["count", "orders_2001", "o2001"], ["count", "orders_2002", "o2002"], ["count", "orders_2003", "o2003"], ["count", "orders_2004", "o2004"], ["count", "orders_2005", "o2005"], ["count", "orders_2006", "o2006"], ["count", "orders_2007", "o2007"], ["count", "orders_2008", "o2008"], ["count", "orders_2009", "o2009"], ["count", "orders_2010", "o2010"], ["count", "orders_2011", "o2011"], ["count", "orders_2012", "o2012"], ["count", "orders_2013", "o2013"], ["count", "orders_2014", "o2014"], ["count", "orders_2015", "o2015"], ["count", "orders_2016", "o2016"]]
EXPECTED = {"orders": 122.0, "orders_1997": 2.0, "orders_1998": 7.0, "orders_2000": 2.0, "orders_2001": 2.0, "orders_2002": 6.0, "orders_2003": 3.0, "orders_2004": 2.0, "orders_2005": 3.0, "orders_2006": 7.0, "orders_2007": 17.0, "orders_2008": 12.0, "orders_2009": 11.0, "orders_2010": 10.0, "orders_2011": 13.0, "orders_2012": 5.0, "orders_2013": 10.0, "orders_2014": 7.0, "orders_2015": 2.0, "orders_2016": 1.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q453.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
