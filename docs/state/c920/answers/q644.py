"""Reprint the figures of question q644 of chain 920 from q644.csv alone.

On winter days, do Texas's grid batteries give the most power back in the morning or in the evening, against summer days?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q644.py [q644.csv]
"""
import csv, os, sys

SPEC = [["argmax", "feb_top_label", "feb"], ["max", "feb_top_mwh", "feb"], ["argmax", "feb_morning_label", "feb_m"], ["max", "feb_morning_mwh", "feb_m"], ["argmax", "feb_evening_label", "feb_e"], ["max", "feb_evening_mwh", "feb_e"], ["argmax", "sum_top_label", "sum"], ["max", "sum_top_mwh", "sum"], ["argmax", "sum_morning_label", "sum_m"], ["max", "sum_morning_mwh", "sum_m"], ["argmax", "sum_evening_label", "sum_e"], ["max", "sum_evening_mwh", "sum_e"]]
EXPECTED = {"feb_top_label": "18", "feb_top_mwh": 4908.327604749999, "feb_morning_label": "7", "feb_morning_mwh": 2539.4605681785715, "feb_evening_label": "18", "feb_evening_mwh": 4908.327604749999, "sum_top_label": "20", "sum_top_mwh": 7680.135613147728, "sum_morning_label": "6", "sum_morning_mwh": 818.3396836818182, "sum_evening_label": "20", "sum_evening_mwh": 7680.135613147728}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q644.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
