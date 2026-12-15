"""Reprint the figures of question q64 of chain 920 from q64.csv alone.

How many hours in 2026 did Texas wholesale power cost less than nothing, against 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q64.py [q64.csv]
"""
import csv, os, sys

SPEC = [["sum", "hubavg_2026_h", "hubavg_2026"], ["sum", "hubavg_2025_h", "hubavg_2025"], ["pct", "hubavg_pct", "hubavg_2026_h", "hubavg_2025_h"], ["sum", "west_2026_h", "west_2026"], ["sum", "west_2025_h", "west_2025"], ["pct", "west_pct", "west_2026_h", "west_2025_h"], ["count", "days_2026", "hubavg_2026"], ["count", "days_2025", "hubavg_2025"]]
EXPECTED = {"hubavg_2026_h": 173.5, "hubavg_2025_h": 209.75, "hubavg_pct": -17.282479141835516, "west_2026_h": 1054.25, "west_2025_h": 618.75, "west_pct": 70.3838383838384, "days_2026": 347.0, "days_2025": 347.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q64.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
