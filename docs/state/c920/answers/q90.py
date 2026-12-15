"""Reprint the figures of question q90 of chain 920 from q90.csv alone.

Did heating oil and propane get dearer this winter than last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q90.py [q90.csv]
"""
import csv, os, sys

SPEC = [["mean", "oil26", "oil26"], ["mean", "oil25", "oil25"], ["pct", "oil_pct", "oil26", "oil25"], ["count", "oil26_weeks", "oil26"], ["mean", "oil_winter", "oil_w"], ["count", "oil_winter_weeks", "oil_w"], ["mean", "propane26", "propane26"], ["mean", "propane25", "propane25"], ["pct", "propane_pct", "propane26", "propane25"], ["count", "propane26_weeks", "propane26"], ["mean", "propane_winter", "propane_w"], ["count", "propane_winter_weeks", "propane_w"]]
EXPECTED = {"oil26": 6.126, "oil25": 3.5413333333333337, "oil_pct": 72.98569277108433, "oil26_weeks": 3.0, "oil_winter": 4.011269230769231, "oil_winter_weeks": 26.0, "propane26": 2.6359999999999997, "propane25": 2.425, "propane_pct": 8.701030927835053, "propane26_weeks": 3.0, "propane_winter": 2.5526153846153843, "propane_winter_weeks": 26.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q90.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
