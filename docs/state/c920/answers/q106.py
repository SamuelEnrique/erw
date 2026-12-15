"""Reprint the figures of question q106 of chain 920 from q106.csv alone.

How much more did a West Coast driver pay for a gallon of gasoline this year than a driver on the Gulf Coast?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q106.py [q106.csv]
"""
import csv, os, sys

SPEC = [["mean", "west", "west"], ["count", "west_weeks", "west"], ["mean", "west25", "west25"], ["mean", "gulf", "gulf"], ["count", "gulf_weeks", "gulf"], ["mean", "gulf25", "gulf25"], ["mean", "us", "us"], ["count", "us_weeks", "us"], ["mean", "us25", "us25"], ["mean", "ca", "ca"], ["count", "ca_weeks", "ca"], ["mean", "ca25", "ca25"], ["mean", "tx", "tx"], ["count", "tx_weeks", "tx"], ["mean", "tx25", "tx25"], ["mean", "west_x_ca", "west_x_ca"], ["count", "west_x_ca_weeks", "west_x_ca"], ["mean", "west_x_ca25", "west_x_ca25"], ["diff", "west_minus_gulf", "west", "gulf"], ["diff", "ca_minus_tx", "ca", "tx"], ["diff", "west_minus_us", "west", "us"], ["pct", "west_over_gulf_pct", "west", "gulf"], ["diff", "west_minus_gulf25", "west25", "gulf25"], ["max", "ca_max", "ca"], ["argmax", "ca_max_week", "ca"]]
EXPECTED = {"west": 4.986979591836735, "west_weeks": 49.0, "west25": 4.116395833333333, "gulf": 3.399714285714286, "gulf_weeks": 49.0, "gulf25": 2.695604166666667, "us": 3.854428571428571, "us_weeks": 49.0, "us25": 3.1162916666666667, "ca": 5.365285714285714, "ca_weeks": 49.0, "ca25": 4.432270833333333, "tx": 3.358469387755102, "tx_weeks": 49.0, "tx25": 2.6794166666666666, "west_x_ca": 4.538755102040817, "west_x_ca_weeks": 49.0, "west_x_ca25": 3.7712083333333335, "west_minus_gulf": 1.587265306122449, "ca_minus_tx": 2.006816326530612, "west_minus_us": 1.132551020408164, "west_over_gulf_pct": 46.68819708739029, "west_minus_gulf25": 1.4207916666666658, "ca_max": 6.227, "ca_max_week": "2026-10-05"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q106.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
