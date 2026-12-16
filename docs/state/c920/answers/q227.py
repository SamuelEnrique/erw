"""Reprint the figures of question q227 of chain 920 from q227.csv alone.

On last winter's coldest day, how much of the country's power came from coal, against an ordinary winter day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q227.py [q227.csv]
"""
import csv, os, sys

SPEC = [["max", "hdd_max", "hdd_all"], ["val", "hdd_cold", "hdd_cold"], ["mean", "hdd_ord", "hdd_ord"], ["sum", "coal_cold_mwh", "coal_cold"], ["sum", "all_cold_mwh", "all_cold"], ["share", "coal_cold_pct", "coal_cold_mwh", "all_cold_mwh"], ["sum", "coal_ord2_mwh", "coal_ord"], ["sum", "all_ord2_mwh", "all_ord"], ["share", "coal_ord_pct", "coal_ord2_mwh", "all_ord2_mwh"], ["scale", "coal_ord_mwh", "coal_ord2_mwh", 0.5], ["pct", "coal_mwh_pct", "coal_cold_mwh", "coal_ord_mwh"], ["sum", "gas_cold_mwh", "gas_cold"], ["share", "gas_cold_pct", "gas_cold_mwh", "all_cold_mwh"], ["sum", "gas_ord2_mwh", "gas_ord"], ["share", "gas_ord_pct", "gas_ord2_mwh", "all_ord2_mwh"], ["scale", "all_ord_mwh", "all_ord2_mwh", 0.5], ["pct", "all_mwh_pct", "all_cold_mwh", "all_ord_mwh"]]
EXPECTED = {"hdd_max": 41.0, "hdd_cold": 41.0, "hdd_ord": 26.0, "coal_cold_mwh": 2877034.0, "all_cold_mwh": 13042653.0, "coal_cold_pct": 22.058656317851895, "coal_ord2_mwh": 3905200.0, "all_ord2_mwh": 22235282.0, "coal_ord_pct": 17.563078354481853, "coal_ord_mwh": 1952600.0, "coal_mwh_pct": 47.343746799139616, "gas_cold_mwh": 5396459.0, "gas_cold_pct": 41.37547015933031, "gas_ord2_mwh": 8163542.0, "gas_ord_pct": 36.71436233639852, "all_ord_mwh": 11117641.0, "all_mwh_pct": 17.31493218750273}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q227.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
