"""Reprint the figures of question q563 of chain 920 from q563.csv alone.

When did the Texas grid set its four official peaks this year: which months and hours, and did any come in winter?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q563.py [q563.csv]
"""
import csv, os, sys

SPEC = [["count", "intervals", "all"], ["count", "start_16_or_17", "h1617"], ["count", "start_before_16", "hlt16"], ["max", "max_mw_2025", "y2025"], ["argmax", "max_interval_2025", "y2025"], ["max", "max_mw_2018", "y2018"], ["argmax", "max_interval_2018", "y2018"], ["pct", "max_change_pct", "max_mw_2025", "max_mw_2018"]]
EXPECTED = {"intervals": 28.0, "start_16_or_17": 27.0, "start_before_16": 1.0, "max_mw_2025": 83968.463332, "max_interval_2025": "2025-08-18 17:00", "max_mw_2018": 73538.700008, "max_interval_2018": "2018-07-19 17:00", "max_change_pct": 14.182686562130398}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q563.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
