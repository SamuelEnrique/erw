"""Reprint the figures of question q579 of chain 920 from q579.csv alone.

Which country of the European Union leans most on a single supplier for its energy?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q579.py [q579.csv]
"""
import csv, os, sys

SPEC = [["max", "top_index_2024", "m2024"], ["argmax", "top_geo_2024", "m2024"], ["min", "low_index_2024", "m2024"], ["argmin", "low_geo_2024", "m2024"], ["count", "members_2024", "m2024"], ["max", "top_index_2021", "m2021"], ["argmax", "top_geo_2021", "m2021"], ["min", "low_index_2021", "m2021"], ["argmin", "low_geo_2021", "m2021"], ["count", "members_2021", "m2021"]]
EXPECTED = {"top_index_2024": 0.3944, "top_geo_2024": "IE", "low_index_2024": 0.0658, "low_geo_2024": "ES", "members_2024": 27.0, "top_index_2021": 0.423, "top_geo_2021": "LT", "low_index_2021": 0.0692, "low_geo_2021": "ES", "members_2021": 27.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q579.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
