"""Reprint the figures of question q502 of chain 920 from q502.csv alone.

Which state stores the most natural gas for the winter, and how full was it going into December?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q502.py [q502.csv]
"""
import csv, os, sys

SPEC = [["val", "us_working_gas", "us_wg"], ["val", "us_working_capacity", "us_wc"], ["share", "us_full_pct", "us_working_gas", "us_working_capacity"], ["val", "top_working_gas", "top_wg"], ["val", "top_capacity", "top_wc"], ["share", "top_full_pct", "top_working_gas", "top_capacity"], ["share", "top_share_pct", "top_working_gas", "us_working_gas"], ["count", "states_held", "st_wg"], ["sum", "sum_states_working_gas", "st_wg"], ["argmax", "top_state", "st_wg"]]
EXPECTED = {"us_working_gas": 3901202.0, "us_working_capacity": 4819020.0, "us_full_pct": 80.95426040979287, "top_working_gas": 601745.0, "top_capacity": 688390.0, "top_full_pct": 87.41338485451561, "top_share_pct": 15.424605031987577, "states_held": 31.0, "sum_states_working_gas": 3901204.0, "top_state": "SMI"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q502.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
