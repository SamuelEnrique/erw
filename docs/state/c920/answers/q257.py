"""Reprint the figures of question q257 of chain 920 from q257.csv alone.

What is the largest battery on the US grid, and where is it?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q257.py [q257.csv]
"""
import csv, os, sys

SPEC = [["sum", "b0_mw", "b0"], ["count", "b0_units", "b0"], ["sum", "b0_mwh", "b0_e"], ["sum", "b1_mw", "b1"], ["count", "b1_units", "b1"], ["sum", "b1_mwh", "b1_e"], ["sum", "b2_mw", "b2"], ["count", "b2_units", "b2"], ["sum", "b2_mwh", "b2_e"], ["sum", "b3_mw", "b3"], ["count", "b3_units", "b3"], ["sum", "b3_mwh", "b3_e"], ["sum", "b4_mw", "b4"], ["count", "b4_units", "b4"], ["sum", "b4_mwh", "b4_e"], ["sum", "all_b_mw", "all_b"], ["share", "b0_share", "b0_mw", "all_b_mw"]]
EXPECTED = {"b0_mw": 680.0, "b0_units": 5.0, "b0_mwh": 2720.0, "b1_mw": 530.0, "b1_units": 2.0, "b1_mwh": 1590.0, "b2_mw": 500.0, "b2_units": 1.0, "b2_mwh": 2000.0, "b3_mw": 450.0, "b3_units": 2.0, "b3_mwh": 1800.0, "b4_mw": 409.0, "b4_units": 1.0, "b4_mwh": 900.0, "all_b_mw": 56226.0, "b0_share": 1.2094049016469248}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q257.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
