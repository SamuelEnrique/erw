"""Reprint the figures of question q41 of chain 920 from q41.csv alone.

When this winter's first hard cold came, how much more electricity did the country use than on a mild autumn day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q41.py [q41.csv]
"""
import csv, os, sys

SPEC = [["val", "cold_mwh", "cold"], ["val", "summer_peak_day_mwh", "summer"], ["mean", "oct25_mean_mwh", "oct25"], ["max", "winter2526_max_mwh", "winter2526"], ["argmax", "winter2526_max_day", "winter2526"], ["pct", "cold_vs_oct_pct", "cold_mwh", "oct25_mean_mwh"], ["share", "cold_share_of_summer_pct", "cold_mwh", "summer_peak_day_mwh"], ["max", "w26_max_mwh", "w26"], ["argmax", "w26_max_day", "w26"], ["max", "w25_max_mwh", "w25"], ["argmax", "w25_max_day", "w25"], ["pct", "w26_vs_w25_max_pct", "w26_max_mwh", "w25_max_mwh"]]
EXPECTED = {"cold_mwh": 14499670.0, "summer_peak_day_mwh": 15289292.0, "oct25_mean_mwh": 10725407.451612903, "winter2526_max_mwh": 14499670.0, "winter2526_max_day": "2026-01-27", "cold_vs_oct_pct": 35.1899222981922, "cold_share_of_summer_pct": 94.83545739070193, "w26_max_mwh": 11736641.0, "w26_max_day": "2026-12-08", "w25_max_mwh": 12599682.0, "w25_max_day": "2025-12-04", "w26_vs_w25_max_pct": -6.849704619529284}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q41.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
