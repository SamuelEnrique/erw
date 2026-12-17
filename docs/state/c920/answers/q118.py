"""Reprint the figures of question q118 of chain 920 from q118.csv alone.

What does the government expect households to pay for electricity in 2027?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q118.py [q118.csv]
"""
import csv, os, sys

SPEC = [["mean", "p25_usd", "y25"], ["mean", "p26_usd", "y26"], ["mean", "p27_usd", "y27"], ["scale", "p25", "p25_usd", 100], ["scale", "p26", "p26_usd", 100], ["scale", "p27", "p27_usd", 100], ["pct", "p27_pct", "p27", "p26"], ["pct", "p26_pct", "p26", "p25"], ["count", "fc27_months", "forecast27"], ["count", "months26", "y26"], ["count", "months27", "y27"]]
EXPECTED = {"p25_usd": 0.1726333333333333, "p26_usd": 0.181968125, "p27_usd": 0.1870050333333333, "p25": 17.263333333333332, "p26": 18.1968125, "p27": 18.70050333333333, "p27_pct": 2.76801683445016, "p26_pct": 5.407293879127262, "fc27_months": 12.0, "months26": 12.0, "months27": 12.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q118.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
