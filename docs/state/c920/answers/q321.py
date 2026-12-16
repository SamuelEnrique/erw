"""Reprint the figures of question q321 of chain 920 from q321.csv alone.

What was the biggest jump in the lower 48's electricity use from one day to the next in 2026, and when was it?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q321.py [q321.csv]
"""
import csv, os, sys

SPEC = [["mean", "mean_day", "day"], ["count", "n_days", "day"], ["val", "up_a", "up_a"], ["val", "up_b", "up_b"], ["diff", "up", "up_b", "up_a"], ["pct", "up_pct", "up_b", "up_a"], ["val", "dn_a", "dn_a"], ["val", "dn_b", "dn_b"], ["diff", "dn", "dn_b", "dn_a"], ["pct", "dn_pct", "dn_b", "dn_a"], ["max", "max_day", "day"], ["argmax", "max_day_at", "day"]]
EXPECTED = {"mean_day": 12096973.433139535, "n_days": 344.0, "up_a": 13074252.0, "up_b": 14430613.0, "up": 1356361.0, "up_pct": 10.374291393496172, "dn_a": 11257542.0, "dn_b": 10041399.0, "dn": -1216143.0, "dn_pct": -10.802917723957862, "max_day": 15289292.0, "max_day_at": "2026-07-02"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q321.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
