"""Reprint the figures of question q385 of chain 920 from q385.csv alone.

How many days could the country's coal power plants keep running on the coal in their yards going into this winter, against five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q385.py [q385.csv]
"""
import csv, os, sys

SPEC = [["val", "tons_newest", "newest"], ["val", "tons_five_years_before", "five"], ["pct", "newest_vs_five", "tons_newest", "tons_five_years_before"], ["val", "tons_oct_2025", "o25"], ["val", "tons_oct_2020", "o20"], ["max", "oct_max", "octs"], ["argmax", "oct_max_at", "octs"], ["min", "oct_min", "octs"], ["argmin", "oct_min_at", "octs"]]
EXPECTED = {"tons_newest": 108804763.0, "tons_five_years_before": 94974288.0, "newest_vs_five": 14.562336071421766, "tons_oct_2025": 109329195.0, "tons_oct_2020": 132057870.0, "oct_max": 199476596.0, "oct_max_at": "2009-10", "oct_min": 81879539.0, "oct_min_at": "2021-10"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q385.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
