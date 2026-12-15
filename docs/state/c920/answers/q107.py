"""Reprint the figures of question q107 of chain 920 from q107.csv alone.

Do Americans burn more jet fuel in December than in the rest of the year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q107.py [q107.csv]
"""
import csv, os, sys

SPEC = [["mean", "dec_kbd", "dec"], ["mean", "other_kbd", "other"], ["pct", "dec_vs_other_pct", "dec_kbd", "other_kbd"], ["count", "decs", "dec"], ["mean", "m01_kbd", "m01"], ["mean", "m02_kbd", "m02"], ["mean", "m03_kbd", "m03"], ["mean", "m04_kbd", "m04"], ["mean", "m05_kbd", "m05"], ["mean", "m06_kbd", "m06"], ["mean", "m07_kbd", "m07"], ["mean", "m08_kbd", "m08"], ["mean", "m09_kbd", "m09"], ["mean", "m10_kbd", "m10"], ["mean", "m11_kbd", "m11"], ["mean", "m12_kbd", "m12"]]
EXPECTED = {"dec_kbd": 1673.5, "other_kbd": 1657.909090909091, "dec_vs_other_pct": 0.9403958984482097, "decs": 4.0, "m01_kbd": 1530.25, "m02_kbd": 1509.5, "m03_kbd": 1609.75, "m04_kbd": 1654.75, "m05_kbd": 1695.75, "m06_kbd": 1764.75, "m07_kbd": 1756.25, "m08_kbd": 1741.5, "m09_kbd": 1647.25, "m10_kbd": 1688.25, "m11_kbd": 1639.0, "m12_kbd": 1673.5}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q107.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
