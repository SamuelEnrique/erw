"""Reprint the figures of question q676 of chain 920 from q676.csv alone.

Which part of the country ran its oil refineries hardest in 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q676.py [q676.csv]
"""
import csv, os, sys

SPEC = [["mean", "util_East_Coast_PADD_1", "util_East_Coast_PADD_1"], ["mean", "util_Gulf_Coast_PADD_3", "util_Gulf_Coast_PADD_3"], ["mean", "util_Midwest_PADD_2", "util_Midwest_PADD_2"], ["mean", "util_Rocky_Mountains_PADD_4", "util_Rocky_Mountains_PADD_4"], ["mean", "util_US", "util_US"], ["mean", "util_West_Coast_PADD_5", "util_West_Coast_PADD_5"]]
EXPECTED = {"util_East_Coast_PADD_1": 0.8517142857142856, "util_Gulf_Coast_PADD_3": 0.9425714285714285, "util_Midwest_PADD_2": 0.9322857142857143, "util_Rocky_Mountains_PADD_4": 0.9177142857142856, "util_US": 0.9272857142857143, "util_West_Coast_PADD_5": 0.8858571428571429}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q676.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
