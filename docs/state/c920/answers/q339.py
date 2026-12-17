"""Reprint the figures of question q339 of chain 920 from q339.csv alone.

Does the price homes pay for a kilowatt-hour jump in January, when new rates start?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q339.py [q339.csv]
"""
import csv, os, sys

SPEC = [["count", "n_m01", "m01"], ["count", "n_m02", "m02"], ["count", "n_m03", "m03"], ["count", "n_m04", "m04"], ["count", "n_m05", "m05"], ["count", "n_m06", "m06"], ["count", "n_m07", "m07"], ["count", "n_m08", "m08"], ["count", "n_m09", "m09"], ["count", "n_m10", "m10"], ["count", "n_m11", "m11"], ["count", "n_m12", "m12"]]
EXPECTED = {"n_m01": 26.0, "n_m02": 26.0, "n_m03": 26.0, "n_m04": 26.0, "n_m05": 26.0, "n_m06": 26.0, "n_m07": 26.0, "n_m08": 26.0, "n_m09": 26.0, "n_m10": 25.0, "n_m11": 25.0, "n_m12": 25.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q339.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
