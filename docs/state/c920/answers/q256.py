"""Reprint the figures of question q256 of chain 920 from q256.csv alone.

What is the country's largest power plant, and how much electricity does it make?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q256.py [q256.csv]
"""
import csv, os, sys

SPEC = [["sum", "p0_mw", "p0"], ["count", "p0_units", "p0"], ["sum", "p1_mw", "p1"], ["count", "p1_units", "p1"], ["sum", "p2_mw", "p2"], ["count", "p2_units", "p2"], ["sum", "p3_mw", "p3"], ["count", "p3_units", "p3"], ["sum", "p4_mw", "p4"], ["count", "p4_units", "p4"], ["val", "g0_mwh", "g0"], ["val", "g1_mwh", "g1"], ["val", "g2_mwh", "g2"], ["val", "g3_mwh", "g3"], ["val", "g4_mwh", "g4"], ["sum", "us_mwh", "us_mwh"], ["mean", "us_cus", "us_cus"], ["ratio", "mwh_home", "us_mwh", "us_cus"], ["ratio", "g0_homes", "g0_mwh", "mwh_home"]]
EXPECTED = {"p0_mw": 6809.0, "p0_units": 33.0, "p1_mw": 4658.0, "p1_units": 4.0, "p2_mw": 4263.0, "p2_units": 12.0, "p3_mw": 4209.6, "p3_units": 3.0, "p4_mw": 4008.4, "p4_units": 9.0, "g0_mwh": 33871811.0, "g1_mwh": 32388118.0, "g2_mwh": 29403219.0, "g3_mwh": 21838861.0, "g4_mwh": 21698342.0, "us_mwh": 1482873585.88, "us_cus": 143144073.08333334, "mwh_home": 10.359308310423193, "g0_homes": 3269698.12896864}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q256.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
