"""Reprint the figures of question q587 of chain 920 from q587.csv alone.

Does Hong Kong use more electricity in summer or in winter?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q587.py [q587.csv]
"""
import csv, os, sys

SPEC = [["mean", "total_summer_mean_mwh", "tot_s"], ["mean", "total_winter_mean_mwh", "tot_w"], ["ratio", "total_ratio_summer_winter", "total_summer_mean_mwh", "total_winter_mean_mwh"], ["mean", "domestic_summer_mean_mwh", "dom_s"], ["mean", "domestic_winter_mean_mwh", "dom_w"], ["ratio", "domestic_ratio_summer_winter", "domestic_summer_mean_mwh", "domestic_winter_mean_mwh"], ["count", "months_2025", "tot_y"], ["argmax", "top_month", "tot_y"], ["argmin", "low_month", "tot_y"]]
EXPECTED = {"total_summer_mean_mwh": 4662644.666666667, "total_winter_mean_mwh": 2992471.6666666665, "total_ratio_summer_winter": 1.5581249168051161, "domestic_summer_mean_mwh": 1379841.6666666667, "domestic_winter_mean_mwh": 710811.0, "domestic_ratio_summer_winter": 1.9412215999283449, "months_2025": 12.0, "top_month": "07", "low_month": "02"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q587.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
