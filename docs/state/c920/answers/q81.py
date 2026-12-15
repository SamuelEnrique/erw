"""Reprint the figures of question q81 of chain 920 from q81.csv alone.

Did Texas use more electricity in the first two weeks of this December than in the same days of last December?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q81.py [q81.csv]
"""
import csv, os, sys

SPEC = [["sum", "dec26_mwh", "d26"], ["sum", "dec25_mwh", "d25"], ["count", "days26", "d26"], ["count", "days25", "d25"], ["pct", "dec_pct", "dec26_mwh", "dec25_mwh"], ["max", "max26_mwh", "d26"], ["argmax", "max26_day", "d26"], ["max", "max25_mwh", "d25"], ["argmax", "max25_day", "d25"]]
EXPECTED = {"dec26_mwh": 16043835.0, "dec25_mwh": 16087545.0, "days26": 13.0, "days25": 13.0, "dec_pct": -0.27170087169919865, "max26_mwh": 1277823.0, "max26_day": "2026-12-08", "max25_mwh": 1341780.0, "max25_day": "2025-12-02"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q81.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
