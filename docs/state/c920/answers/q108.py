"""Reprint the figures of question q108 of chain 920 from q108.csv alone.

In which states does energy take the largest share of a low-income household's income?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q108.py [q108.csv]
"""
import csv, os, sys

SPEC = [["max", "low_max_pct", "low_all"], ["argmax", "low_max_state", "low_all"], ["min", "low_min_pct", "low_all"], ["argmin", "low_min_state", "low_all"], ["count", "states", "low_all"], ["mean", "low_mean_of_states", "low_all"], ["sum", "low_households", "hh_low"], ["val", "CA_low_pct", "CA_low"], ["val", "TX_low_pct", "TX_low"], ["val", "OH_low_pct", "OH_low"], ["val", "ME_low_pct", "ME_low"], ["val", "NY_low_pct", "NY_low"], ["val", "FL_low_pct", "FL_low"]]
EXPECTED = {"low_max_pct": 26.3772, "low_max_state": "ME", "low_min_pct": 9.697, "low_min_state": "WA", "states": 51.0, "low_mean_of_states": 18.424811764705883, "low_households": 16354595.5226, "CA_low_pct": 10.9827, "TX_low_pct": 17.0857, "OH_low_pct": 18.9712, "ME_low_pct": 26.3772, "NY_low_pct": 14.6647, "FL_low_pct": 15.5408}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q108.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
