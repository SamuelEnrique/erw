"""Reprint the figures of question q445 of chain 920 from q445.csv alone.

What does the government pay to borrow for ten years now, against a year ago and five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q445.py [q445.csv]
"""
import csv, os, sys

SPEC = [["val", "tcm_2y_now", "tcm_2y_now"], ["val", "tcm_2y_1y", "tcm_2y_1y"], ["val", "tcm_2y_5y", "tcm_2y_5y"], ["val", "tcm_10y_now", "tcm_10y_now"], ["val", "tcm_10y_1y", "tcm_10y_1y"], ["val", "tcm_10y_5y", "tcm_10y_5y"], ["val", "tcm_30y_now", "tcm_30y_now"], ["val", "tcm_30y_1y", "tcm_30y_1y"], ["val", "tcm_30y_5y", "tcm_30y_5y"], ["max", "tcm_10y_max", "t10"], ["argmax", "tcm_10y_max_day", "t10"], ["min", "tcm_10y_min", "t10"], ["argmin", "tcm_10y_min_day", "t10"]]
EXPECTED = {"tcm_2y_now": 4.78, "tcm_2y_1y": 3.54, "tcm_2y_5y": 0.67, "tcm_10y_now": 4.93, "tcm_10y_1y": 4.13, "tcm_10y_5y": 1.48, "tcm_30y_now": 5.3, "tcm_30y_1y": 4.78, "tcm_30y_5y": 1.88, "tcm_10y_max": 5.31, "tcm_10y_max_day": "2026-10-05", "tcm_10y_min": 0.52, "tcm_10y_min_day": "2020-08-04"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q445.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
