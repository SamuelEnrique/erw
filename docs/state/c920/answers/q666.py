"""Reprint the figures of question q666 of chain 920 from q666.csv alone.

How often do California's batteries fill and empty in a winter day, against a summer day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q666.py [q666.csv]
"""
import csv, os, sys

SPEC = [["count", "winter_days", "win"], ["count", "summer_days", "sum"], ["mean", "winter_mean_mwh", "win"], ["mean", "summer_mean_mwh", "sum"], ["count", "dec_days_2025", "d25"], ["count", "dec_days_2026", "d26"], ["mean", "dec25_mean", "d25"], ["mean", "dec26_mean", "d26"], ["pct", "dec_pct_2026_on_2025", "dec26_mean", "dec25_mean"]]
EXPECTED = {"winter_days": 90.0, "summer_days": 92.0, "winter_mean_mwh": 37512.47776666666, "summer_mean_mwh": 46866.48732608696, "dec_days_2025": 13.0, "dec_days_2026": 13.0, "dec25_mean": 36476.217923076925, "dec26_mean": 44884.63469230769, "dec_pct_2026_on_2025": 23.051777974796895}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q666.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
