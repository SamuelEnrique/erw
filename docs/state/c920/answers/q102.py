"""Reprint the figures of question q102 of chain 920 from q102.csv alone.

Is there more natural gas in storage going into this winter than in the winters before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q102.py [q102.csv]
"""
import csv, os, sys

SPEC = [["val", "now_bcf", "now"], ["mean", "five_avg_bcf", "five"], ["pct", "vs_five_pct", "now_bcf", "five_avg_bcf"], ["val", "last_bcf", "last"], ["pct", "vs_last_pct", "now_bcf", "last_bcf"], ["max", "five_max_bcf", "five"], ["argmax", "five_max_week", "five"], ["min", "five_min_bcf", "five"], ["argmin", "five_min_week", "five"]]
EXPECTED = {"now_bcf": 3834.0, "five_avg_bcf": 3746.6, "vs_five_pct": 2.332781722094701, "last_bcf": 3913.0, "vs_last_pct": -2.0189113212369048, "five_max_bcf": 3937.0, "five_max_week": "2024-11-29", "five_min_bcf": 3483.0, "five_min_week": "2022-11-25"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q102.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
