"""Reprint the figures of question q395 of chain 920 from q395.csv alone.

How many miles of high-voltage power lines cross the country, and how many of them carry the highest voltages?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q395.py [q395.csv]
"""
import csv, os, sys

SPEC = [["sum", "km_all", "all"], ["count", "n_lines", "all"], ["sum", "km_500_and_up", "hv"], ["scale", "miles_all", "km_all", 0.621371192237334], ["scale", "miles_500_and_up", "km_500_and_up", 0.621371192237334], ["sum", "km_220_287", "v_220_287"], ["sum", "km_345", "v_345"], ["sum", "km_500", "v_500"], ["sum", "km_735", "v_735"], ["sum", "km_DC", "v_DC"]]
EXPECTED = {"km_all": 299994.05, "n_lines": 10692.0, "km_500_and_up": 50528.54, "miles_all": 186407.66051260635, "miles_500_and_up": 31396.97914181182, "km_220_287": 141269.06, "km_345": 105747.58, "km_500": 46650.33, "km_735": 3878.21, "km_DC": 2448.87}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q395.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
