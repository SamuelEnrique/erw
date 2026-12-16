"""Reprint the figures of question q312 of chain 920 from q312.csv alone.

For how many hours of 2026 did Texas's grid batteries give more power than its coal plants?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q312.py [q312.csv]
"""
import csv, os, sys

SPEC = [["count", "hours_2025", "st2025"], ["count", "win_2025", "win2025"], ["share", "win_share_2025", "win_2025", "hours_2025"], ["mean", "coal_mean_2025", "co2025"], ["min", "coal_min_2025", "co2025"], ["max", "st_max_2025", "st2025"], ["argmax", "st_max_at_2025", "st2025"], ["count", "hours_2026", "st2026"], ["count", "win_2026", "win2026"], ["share", "win_share_2026", "win_2026", "hours_2026"], ["mean", "coal_mean_2026", "co2026"], ["min", "coal_min_2026", "co2026"], ["max", "st_max_2026", "st2026"], ["argmax", "st_max_at_2026", "st2026"]]
EXPECTED = {"hours_2025": 8687.0, "win_2025": 1.0, "win_share_2025": 0.011511453896627144, "coal_mean_2025": 7243.9402555542765, "coal_min_2025": 2002.0, "st_max_2025": 8664.0, "st_max_at_2025": "2025-12-23T23:00:00Z", "hours_2026": 8352.0, "win_2026": 98.0, "win_share_2026": 1.1733716475095786, "coal_mean_2026": 7073.035320881226, "coal_min_2026": 1976.0, "st_max_2026": 11928.0, "st_max_at_2026": "2026-09-03T00:00:00Z"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q312.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
