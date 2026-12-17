"""Reprint the figures of question q82 of chain 920 from q82.csv alone.

In Florida, is the busiest hour of a winter day in the morning?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q82.py [q82.csv]
"""
import csv, os, sys

SPEC = [["count", "w_days", "w_all"], ["count", "w_am_days", "w_am"], ["count", "w_pm_days", "w_pm"], ["share", "w_am_share_pct", "w_am_days", "w_days"], ["max", "w_max_mw", "w_all"], ["argmax", "w_max_hour", "w_all"], ["count", "s_days", "s_all"], ["count", "s_pm_days2", "s_pm"], ["count", "s_pm_days", "s_pm"], ["max", "s_max_mw", "s_all"], ["argmax", "s_max_hour", "s_all"]]
EXPECTED = {"w_days": 90.0, "w_am_days": 21.0, "w_pm_days": 69.0, "w_am_share_pct": 23.333333333333332, "w_max_mw": 26647.0, "w_max_hour": "2026-02-02 07:00", "s_days": 92.0, "s_pm_days2": 92.0, "s_pm_days": 92.0, "s_max_mw": 29959.0, "s_max_hour": "2026-08-17 16:00"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q82.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
