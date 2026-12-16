"""Reprint the figures of question q398 of chain 920 from q398.csv alone.

How much land do America's solar farms cover?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q398.py [q398.csv]
"""
import csv, os, sys

SPEC = [["sum", "m2_all", "all"], ["count", "n_facilities", "all"], ["sum", "mw_ac", "mw"], ["scale", "km2_all", "m2_all", 1e-06], ["scale", "sq_miles_all", "m2_all", 3.861021585424458e-07], ["ratio", "m2_per_mw", "m2_all", "mw_ac"], ["sum", "m2_TX", "s_TX"], ["scale", "km2_TX", "m2_TX", 1e-06], ["sum", "m2_CA", "s_CA"], ["scale", "km2_CA", "m2_CA", 1e-06], ["sum", "m2_FL", "s_FL"], ["scale", "km2_FL", "m2_FL", 1e-06]]
EXPECTED = {"m2_all": 2852104403.0, "n_facilities": 6611.0, "mw_ac": 131573.5, "km2_all": 2852.104403, "sq_miles_all": 1101.2036663867138, "m2_per_mw": 21676.890886082685, "m2_TX": 578802274.0, "km2_TX": 578.802274, "m2_CA": 507222307.0, "km2_CA": 507.222307, "m2_FL": 213004005.0, "km2_FL": 213.00400499999998}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q398.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
