"""Reprint the figures of question q90 of chain 920 from q90.csv alone.

Did heating oil and propane get dearer this winter than last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q90.py [q90.csv]
"""
import csv, os, sys

SPEC = [["mean", "oil26", "oil26"], ["mean", "oil25", "oil25"], ["pct", "oil_pct", "oil26", "oil25"], ["count", "oil26_weeks", "oil26"], ["mean", "oil_winter", "oil_w"], ["count", "oil_winter_weeks", "oil_w"], ["mean", "oil12", "oil12"], ["mean", "oil13", "oil13"], ["mean", "oil14", "oil14"], ["mean", "oil15", "oil15"], ["mean", "oil16", "oil16"], ["mean", "oil17", "oil17"], ["mean", "oil18", "oil18"], ["mean", "oil19", "oil19"], ["mean", "oil20", "oil20"], ["mean", "oil21", "oil21"], ["mean", "oil22", "oil22"], ["mean", "oil23", "oil23"], ["mean", "oil24", "oil24"], ["mean", "propane26", "propane26"], ["mean", "propane25", "propane25"], ["pct", "propane_pct", "propane26", "propane25"], ["count", "propane26_weeks", "propane26"], ["mean", "propane_winter", "propane_w"], ["count", "propane_winter_weeks", "propane_w"], ["mean", "propane12", "propane12"], ["mean", "propane13", "propane13"], ["mean", "propane14", "propane14"], ["mean", "propane15", "propane15"], ["mean", "propane16", "propane16"], ["mean", "propane17", "propane17"], ["mean", "propane18", "propane18"], ["mean", "propane19", "propane19"], ["mean", "propane20", "propane20"], ["mean", "propane21", "propane21"], ["mean", "propane22", "propane22"], ["mean", "propane23", "propane23"], ["mean", "propane24", "propane24"]]
EXPECTED = {"oil26": 6.126, "oil25": 3.5413333333333337, "oil_pct": 72.98569277108433, "oil26_weeks": 3.0, "oil_winter": 4.011269230769231, "oil_winter_weeks": 26.0, "oil12": 4.005, "oil13": 3.8366666666666664, "oil14": 3.502, "oil15": 2.4303333333333335, "oil16": 2.349, "oil17": 2.659333333333333, "oil18": 3.3346666666666667, "oil19": 2.957333333333333, "oil20": 2.1373333333333333, "oil21": 3.275, "oil22": 5.257333333333333, "oil23": 4.329, "oil24": 3.4979999999999998, "propane26": 2.6359999999999997, "propane25": 2.425, "propane_pct": 8.701030927835053, "propane26_weeks": 3.0, "propane_winter": 2.5526153846153843, "propane_winter_weeks": 26.0, "propane12": 2.199666666666667, "propane13": 2.3573333333333335, "propane14": 2.3815, "propane15": 1.9223333333333332, "propane16": 2.018333333333333, "propane17": 2.299, "propane18": 2.387, "propane19": 1.8419999999999999, "propane20": 1.7796666666666667, "propane21": 2.646, "propane22": 2.6633333333333336, "propane23": 2.3863333333333334, "propane24": 2.416}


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
