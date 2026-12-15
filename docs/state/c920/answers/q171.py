"""Reprint the figures of question q171 of chain 920 from q171.csv alone.

How many of the country's nuclear reactors are older than 50 years?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q171.py [q171.csv]
"""
import csv, os, sys

SPEC = [["count", "n", "yr"], ["count", "n_old", "old"], ["share", "old_share", "n_old", "n"], ["mean", "mean_year", "yr"], ["min", "oldest", "yr"], ["argmin", "oldest_at", "yr"], ["max", "newest", "yr"], ["argmax", "newest_at", "yr"], ["sum", "mw", "mw"], ["sum", "mw_old", "mw_old"], ["share", "mw_old_share", "mw_old", "mw"]]
EXPECTED = {"n": 96.0, "n_old": 35.0, "old_share": 36.45833333333333, "mean_year": 1981.5208333333333, "oldest": 1969.0, "oldest_at": "Nine Mile Point Nuclear Station; NY", "newest": 2024.0, "newest_at": "Vogtle; GA", "mw": 103698.4, "mw_old": 32061.6, "mw_old_share": 30.918124098346745}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q171.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
