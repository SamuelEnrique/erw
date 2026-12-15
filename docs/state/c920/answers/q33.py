"""Reprint the figures of question q33 of chain 920 from q33.csv alone.

What was the most power batteries gave the grid in one hour this year, in California and in Texas?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q33.py [q33.csv]
"""
import csv, os, sys

SPEC = [["max", "tx_2025", "tx2025"], ["max", "tx_2026", "tx2026"], ["argmax", "tx_2026_hour", "tx2026"], ["pct", "tx_pct", "tx_2026", "tx_2025"], ["val", "tx_demand_at_peak", "tx_demand_at_peak"], ["share", "tx_share_of_demand", "tx_2026", "tx_demand_at_peak"], ["max", "ca_2026", "ca2026"], ["argmax", "ca_2026_time", "ca2026"]]
EXPECTED = {"tx_2025": 8664.0, "tx_2026": 11928.0, "tx_2026_hour": "2026-09-03T00:00:00Z", "tx_pct": 37.67313019390581, "tx_demand_at_peak": 83132.0, "tx_share_of_demand": 14.348265409228697, "ca_2026": 13441.0, "ca_2026_time": "2026-08-19T03:10:00Z"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q33.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
