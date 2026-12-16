"""Reprint the figures of question q436 of chain 920 from q436.csv alone.

Do the grid operators guess the next day's demand worse on holidays than on ordinary days?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q436.py [q436.csv]
"""
import csv, os, sys

SPEC = [["mean", "ape_holiday", "holiday"], ["count", "n_holiday", "holiday"], ["mean", "ape_other", "other"], ["count", "n_other", "other"], ["mean", "ape_newyear", "newyear"], ["count", "n_newyear", "newyear"], ["mean", "ape_july4", "july4"], ["count", "n_july4", "july4"], ["mean", "ape_thanksgiving", "thanksgiving"], ["count", "n_thanksgiving", "thanksgiving"], ["mean", "ape_christmas", "christmas"], ["count", "n_christmas", "christmas"], ["pct", "holiday_worse_pct", "ape_holiday", "ape_other"], ["pct", "christmas_worse_pct", "ape_christmas", "ape_other"]]
EXPECTED = {"ape_holiday": 3.724146341463415, "n_holiday": 410.0, "ape_other": 3.1773946391086714, "n_other": 37158.0, "ape_newyear": 3.5832553191489365, "n_newyear": 94.0, "ape_july4": 3.646388888888889, "n_july4": 108.0, "ape_thanksgiving": 3.7686454545454544, "n_thanksgiving": 110.0, "ape_christmas": 3.895030612244898, "n_christmas": 98.0, "holiday_worse_pct": 17.20754783258902, "christmas_worse_pct": 22.58567331559227}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q436.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
