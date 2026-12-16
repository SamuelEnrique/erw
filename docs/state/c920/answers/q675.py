"""Reprint the figures of question q675 of chain 920 from q675.csv alone.

In which month of 2026 did the central plains' grid buy the most power a day ahead?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q675.py [q675.csv]
"""
import csv, os, sys

SPEC = [["sum", "s2026-01", "m2026-01"], ["sum", "s2026-02", "m2026-02"], ["sum", "s2026-03", "m2026-03"], ["sum", "s2026-04", "m2026-04"], ["sum", "s2026-05", "m2026-05"], ["sum", "s2026-06", "m2026-06"], ["sum", "s2026-07", "m2026-07"], ["sum", "s2026-08", "m2026-08"], ["sum", "s2026-09", "m2026-09"], ["sum", "s2026-10", "m2026-10"], ["sum", "s2026-11", "m2026-11"]]
EXPECTED = {"s2026-01": 28658282.2, "s2026-02": 23931149.9, "s2026-03": 25939273.3, "s2026-04": 24547945.7, "s2026-05": 26085032.3, "s2026-06": 29149748.0, "s2026-07": 34153217.2, "s2026-08": 34081902.3, "s2026-09": 31275651.7, "s2026-10": 26980064.5, "s2026-11": 26125843.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q675.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
