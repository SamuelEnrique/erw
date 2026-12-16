"""Reprint the figures of question q522 of chain 920 from q522.csv alone.

In which month do American homes use the most energy, and how much more than in May?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q522.py [q522.csv]
"""
import csv, os, sys

SPEC = [["sum", "elec_year", "elec"], ["max", "elec_max", "elec"], ["argmax", "elec_max_month_label", "elec"], ["argmin", "elec_min_month_label", "elec"], ["val", "elec_may", "elec_may"], ["ratio", "elec_max_over_may", "elec_max", "elec_may"], ["sum", "gas_year", "gas"], ["max", "gas_max", "gas"], ["argmax", "gas_max_month_label", "gas"], ["argmin", "gas_min_month_label", "gas"], ["val", "gas_may", "gas_may"], ["ratio", "gas_max_over_may", "gas_max", "gas_may"]]
EXPECTED = {"elec_year": 1519150969.1, "elec_max": 168524834.54, "elec_max_month_label": "7", "elec_min_month_label": "4", "elec_may": 105340693.31, "elec_max_over_may": 1.5998075315876235, "gas_year": 4842571.0, "gas_max": 1036216.0, "gas_max_month_label": "1", "gas_min_month_label": "8", "gas_may": 189284.0, "gas_max_over_may": 5.4743982587012106}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q522.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
