"""Reprint the figures of question q559 of chain 920 from q559.csv alone.

How much oil comes from federal land and waters, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q559.py [q559.csv]
"""
import csv, os, sys

SPEC = [["sum", "onshore_bbl_2025", "onshore_2025"], ["sum", "offshore_bbl_2025", "offshore_2025"], ["sum", "federal_bbl_2025", "fed_2025"], ["sum", "onshore_bbl_2015", "onshore_2015"], ["sum", "offshore_bbl_2015", "offshore_2015"], ["sum", "federal_bbl_2015", "fed_2015"], ["pct", "change_pct", "federal_bbl_2025", "federal_bbl_2015"], ["pct", "onshore_change_pct", "onshore_bbl_2025", "onshore_bbl_2015"]]
EXPECTED = {"onshore_bbl_2025": 620549906.0, "offshore_bbl_2025": 713673419.0, "federal_bbl_2025": 1334223325.0, "onshore_bbl_2015": 183791557.0, "offshore_bbl_2015": 565026980.0, "federal_bbl_2015": 748818537.0, "change_pct": 78.17712290421038, "onshore_change_pct": 237.63787419244724}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q559.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
