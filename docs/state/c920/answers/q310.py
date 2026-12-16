"""Reprint the figures of question q310 of chain 920 from q310.csv alone.

Is the country building new gas power plants again: how much gas capacity is planned for 2027 to 2030, against what switched on from 2021 to 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q310.py [q310.csv]
"""
import csv, os, sys

SPEC = [["sum", "on_2021", "on2021"], ["sum", "on_2022", "on2022"], ["sum", "on_2023", "on2023"], ["sum", "on_2024", "on2024"], ["sum", "on_2025", "on2025"], ["sum", "on_2026", "on2026"], ["sum", "pl_2027", "pl2027"], ["count", "pl_units_2027", "pl2027"], ["sum", "uc_2027", "uc2027"], ["sum", "pl_2028", "pl2028"], ["count", "pl_units_2028", "pl2028"], ["sum", "uc_2028", "uc2028"], ["sum", "pl_2029", "pl2029"], ["count", "pl_units_2029", "pl2029"], ["sum", "uc_2029", "uc2029"], ["sum", "pl_2030", "pl2030"], ["count", "pl_units_2030", "pl2030"]]
EXPECTED = {"on_2021": 7370.2, "on_2022": 7056.3, "on_2023": 9881.8, "on_2024": 2438.0, "on_2025": 5258.3, "on_2026": 5035.5, "pl_2027": 10743.0, "pl_units_2027": 116.0, "uc_2027": 4973.7, "pl_2028": 19699.2, "pl_units_2028": 122.0, "uc_2028": 3289.3, "pl_2029": 15747.6, "pl_units_2029": 68.0, "uc_2029": 1445.0, "pl_2030": 18134.0, "pl_units_2030": 153.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q310.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
