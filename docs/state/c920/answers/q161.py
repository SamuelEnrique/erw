"""Reprint the figures of question q161 of chain 920 from q161.csv alone.

In which week of 2026 was a gallon of regular gasoline cheapest, in which dearest, and how far apart were they?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q161.py [q161.csv]
"""
import csv, os, sys

SPEC = [["min", "lo25", "w25"], ["argmin", "lo25_wk", "w25"], ["max", "hi25", "w25"], ["argmax", "hi25_wk", "w25"], ["diff", "gap25", "hi25", "lo25"], ["pct", "gap25_pct", "hi25", "lo25"], ["count", "n25", "w25"], ["min", "lo26", "w26"], ["argmin", "lo26_wk", "w26"], ["max", "hi26", "w26"], ["argmax", "hi26_wk", "w26"], ["diff", "gap26", "hi26", "lo26"], ["pct", "gap26_pct", "hi26", "lo26"], ["count", "n26", "w26"]]
EXPECTED = {"lo25": 2.811, "lo25_wk": "2025-12-29", "hi25": 3.243, "hi25_wk": "2025-04-07", "gap25": 0.43199999999999994, "gap25_pct": 15.36819637139808, "n25": 52.0, "lo26": 2.779, "lo26_wk": "2026-01-12", "hi26": 4.5, "hi26_wk": "2026-05-11", "gap26": 1.721, "gap26_pct": 61.92875134940628, "n26": 49.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q161.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
