"""Reprint the figures of question q526 of chain 920 from q526.csv alone.

How much of Ireland's electricity comes from wind in winter, against summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q526.py [q526.csv]
"""
import csv, os, sys

SPEC = [["sum", "wind_winter", "wind_winter"], ["sum", "total_winter", "total_winter"], ["share", "wind_share_pct_winter", "wind_winter", "total_winter"], ["sum", "wind_summer", "wind_summer"], ["sum", "total_summer", "total_summer"], ["share", "wind_share_pct_summer", "wind_summer", "total_summer"], ["sum", "wind_year", "wind_year"], ["sum", "total_year", "total_year"], ["share", "wind_share_pct_year", "wind_year", "total_year"]]
EXPECTED = {"wind_winter": 3869418.0, "total_winter": 8430072.0, "wind_share_pct_winter": 45.90017736503318, "wind_summer": 2264279.0, "total_summer": 6695931.0, "wind_share_pct_summer": 33.81574571183604, "wind_year": 11765571.0, "total_year": 29724366.0, "wind_share_pct_year": 39.58224373902542}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q526.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
