"""Reprint the figures of question q408 of chain 920 from q408.csv alone.

What does the owner of an oil well get for a barrel this year, against the years before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q408.py [q408.csv]
"""
import csv, os, sys

SPEC = [["mean", "usd_TX_2024_jan_sep", "TX2024"], ["mean", "usd_TX_2025_jan_sep", "TX2025"], ["mean", "usd_TX_2026_jan_sep", "TX2026"], ["pct", "change_TX", "usd_TX_2026_jan_sep", "usd_TX_2025_jan_sep"], ["mean", "usd_ND_2024_jan_sep", "ND2024"], ["mean", "usd_ND_2025_jan_sep", "ND2025"], ["mean", "usd_ND_2026_jan_sep", "ND2026"], ["pct", "change_ND", "usd_ND_2026_jan_sep", "usd_ND_2025_jan_sep"]]
EXPECTED = {"usd_TX_2024_jan_sep": 77.32444444444444, "usd_TX_2025_jan_sep": 66.1888888888889, "usd_TX_2026_jan_sep": 84.68444444444444, "change_TX": 27.943595769682705, "usd_ND_2024_jan_sep": 71.73222222222222, "usd_ND_2025_jan_sep": 60.977777777777774, "usd_ND_2026_jan_sep": 79.90777777777777, "change_ND": 31.04409620991253}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q408.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
