"""Reprint the figures of question q656 of chain 920 from q656.csv alone.

How much electricity did France's nuclear plants make in the newest year held, against the low of 2022 and against 2019?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q656.py [q656.csv]
"""
import csv, os, sys

SPEC = [["val", "nuclear_mwh_2019", "n2019"], ["val", "nuclear_mwh_2022", "n2022"], ["val", "nuclear_mwh_2024", "n2024"], ["pct", "pct_2024_on_2022", "nuclear_mwh_2024", "nuclear_mwh_2022"], ["pct", "pct_2024_on_2019", "nuclear_mwh_2024", "nuclear_mwh_2019"], ["argmax", "highest_year", "n"], ["max", "highest_mwh", "n"], ["argmin", "lowest_since_1990_year", "n"], ["val", "total_2024", "t2024"], ["share", "share_pct_2024", "nuclear_mwh_2024", "total_2024"]]
EXPECTED = {"nuclear_mwh_2019": 399011587.0, "nuclear_mwh_2022": 294731038.0, "nuclear_mwh_2024": 380451093.0, "pct_2024_on_2022": 29.084162829162217, "pct_2024_on_2019": -4.651617798758312, "highest_year": "2005", "highest_mwh": 451529000.0, "lowest_since_1990_year": "2022", "total_2024": 570904315.0, "share_pct_2024": 66.64008013321812}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q656.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
