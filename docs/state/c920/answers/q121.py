"""Reprint the figures of question q121 of chain 920 from q121.csv alone.

What did a barrel of crude oil cost in 2026, against 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q121.py [q121.csv]
"""
import csv, os, sys

SPEC = [["mean", "wti26", "wti26"], ["mean", "wti25", "wti25"], ["pct", "wti_pct", "wti26", "wti25"], ["count", "wti_days26", "wti26"], ["count", "wti_days25", "wti25"], ["mean", "brent26", "brent26"], ["mean", "brent25", "brent25"], ["pct", "brent_pct", "brent26", "brent25"], ["count", "brent_days26", "brent26"], ["count", "brent_days25", "brent25"], ["max", "wti_max26", "wti26"], ["argmax", "wti_max26_day", "wti26"], ["min", "wti_min26", "wti26"], ["argmin", "wti_min26_day", "wti26"]]
EXPECTED = {"wti26": 87.13000000000001, "wti25": 65.93672413793104, "wti_pct": 32.14183922412555, "wti_days26": 237.0, "wti_days25": 232.0, "brent26": 96.35865546218487, "brent25": 69.59189075630252, "brent_pct": 38.46247661184323, "brent_days26": 238.0, "brent_days25": 238.0, "wti_max26": 114.58, "wti_max26_day": "2026-04-07", "wti_min26": 56.01, "wti_min26_day": "2026-01-07"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q121.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
