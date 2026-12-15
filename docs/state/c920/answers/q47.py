"""Reprint the figures of question q47 of chain 920 from q47.csv alone.

Does the wind make more electricity in winter than in summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q47.py [q47.csv]
"""
import csv, os, sys

SPEC = [["mean", "wind_winter_month_mwh", "wind_w"], ["mean", "wind_summer_month_mwh", "wind_s"], ["pct", "wind_w_vs_s_pct", "wind_winter_month_mwh", "wind_summer_month_mwh"], ["mean", "sun_winter_month_mwh", "sun_w"], ["mean", "sun_summer_month_mwh", "sun_s"], ["pct", "sun_w_vs_s_pct", "sun_winter_month_mwh", "sun_summer_month_mwh"], ["max", "wind26_max_mwh", "wind26"], ["argmax", "wind26_max_month", "wind26"]]
EXPECTED = {"wind_winter_month_mwh": 43501854.086666666, "wind_summer_month_mwh": 32602976.855, "wind_w_vs_s_pct": 33.429086184794855, "sun_winter_month_mwh": 18461869.94, "sun_summer_month_mwh": 39931365.29, "sun_w_vs_s_pct": -53.765993709653095, "wind26_max_mwh": 52358615.46, "wind26_max_month": "2026-03"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q47.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
