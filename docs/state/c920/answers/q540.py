"""Reprint the figures of question q540 of chain 920 from q540.csv alone.

Which American industry uses the most energy?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q540.py [q540.csv]
"""
import csv, os, sys

SPEC = [["sum", "sum_3digit_tbtu", "three"], ["max", "top_tbtu", "three"], ["argmax", "top_code", "three"], ["val", "all_manufacturing_tbtu", "all"], ["share", "top_share_pct", "top_tbtu", "sum_3digit_tbtu"], ["share", "top_share_of_all_pct", "top_tbtu", "all_manufacturing_tbtu"], ["val", "tbtu_324", "n324"], ["val", "tbtu_325", "n325"], ["val", "tbtu_322", "n322"], ["val", "tbtu_331", "n331"], ["val", "tbtu_311", "n311"], ["share", "share_of_all_pct_324", "tbtu_324", "all_manufacturing_tbtu"], ["share", "share_of_all_pct_331", "tbtu_331", "all_manufacturing_tbtu"]]
EXPECTED = {"sum_3digit_tbtu": 15740.0, "top_tbtu": 3976.0, "top_code": "325", "all_manufacturing_tbtu": 15742.0, "top_share_pct": 25.260482846251588, "top_share_of_all_pct": 25.257273535764195, "tbtu_324": 3543.0, "tbtu_325": 3976.0, "tbtu_322": 2003.0, "tbtu_331": 1449.0, "tbtu_311": 1235.0, "share_of_all_pct_324": 22.506670054630924, "share_of_all_pct_331": 9.204675390674629}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q540.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
