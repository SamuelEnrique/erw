"""Reprint the figures of question q135 of chain 920 from q135.csv alone.

For how many hours of 2026 did wind and sun make more than a third of the lower 48's power, against 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q135.py [q135.csv]
"""
import csv, os, sys

SPEC = [["count", "hours26", "hit26"], ["count", "hours25", "hit25"], ["count", "held26", "all26"], ["count", "held25", "all25"], ["ratio", "hours_ratio", "hours26", "hours25"], ["max", "max_share26", "sh26"], ["argmax", "max_share26_hour", "sh26"], ["max", "max_share25", "sh25"], ["mean", "mean_share26", "sh26"], ["mean", "mean_share25", "sh25"]]
EXPECTED = {"hours26": 137.0, "hours25": 28.0, "held26": 5691.0, "held25": 5691.0, "hours_ratio": 4.892857142857143, "max_share26": 0.4209040678050854, "max_share26_hour": "2026-10-18T16", "max_share25": 0.37781974631661763, "mean_share26": 0.1794148866533528, "mean_share25": 0.16304662084290333}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q135.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
