"""Reprint the figures of question q132 of chain 920 from q132.csv alone.

How old is the average coal plant still running, against the average gas plant?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q132.py [q132.csv]
"""
import csv, os, sys

SPEC = [["sum", "coal_am", "coal_am"], ["sum", "coal_mw", "coal_mw"], ["ratio", "coal_age", "coal_am", "coal_mw"], ["sum", "gas_am", "gas_am"], ["sum", "gas_mw", "gas_mw"], ["ratio", "gas_age", "gas_am", "gas_mw"], ["min", "coal_oldest_year", "coal_year"], ["argmin", "coal_oldest", "coal_year"], ["max", "coal_newest_year", "coal_year"], ["argmax", "coal_newest", "coal_year"]]
EXPECTED = {"coal_am": 8275972.8, "coal_mw": 181826.5, "coal_age": 45.515768053611545, "gas_am": 15293493.9, "gas_mw": 583052.1, "gas_age": 26.230064002856693, "coal_oldest_year": 1930.0, "coal_oldest": "Neenah Paper Munising Mill; MI", "coal_newest_year": 2025.0, "coal_newest": "Eielson AFB Central Heat & Power Plant; AK"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q132.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
