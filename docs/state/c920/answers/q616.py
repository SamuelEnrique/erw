"""Reprint the figures of question q616 of chain 920 from q616.csv alone.

How much of the electricity Tajikistan makes does it sell abroad?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q616.py [q616.csv]
"""
import csv, os, sys

SPEC = [["val", "exports_mwh_2015", "ex_2015"], ["val", "output_mwh_2015", "out_2015"], ["val", "imports_mwh_2015", "imp_2015"], ["share", "exports_share_pct_2015", "exports_mwh_2015", "output_mwh_2015"], ["val", "exports_mwh_2025", "ex_2025"], ["val", "output_mwh_2025", "out_2025"], ["val", "imports_mwh_2025", "imp_2025"], ["share", "exports_share_pct_2025", "exports_mwh_2025", "output_mwh_2025"], ["argmax", "max_exports_year", "ex_y"], ["max", "max_exports_mwh", "ex_y"]]
EXPECTED = {"exports_mwh_2015": 1400000.0, "output_mwh_2015": 17200000.0, "imports_mwh_2015": 60000.0, "exports_share_pct_2015": 8.13953488372093, "exports_mwh_2025": 5400000.0, "output_mwh_2025": 24000000.0, "imports_mwh_2025": 2700000.0, "exports_share_pct_2025": 22.5, "max_exports_year": "1993", "max_exports_mwh": 6300000.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q616.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
