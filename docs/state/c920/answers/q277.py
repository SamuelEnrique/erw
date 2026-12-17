"""Reprint the figures of question q277 of chain 920 from q277.csv alone.

What is the largest power plant planned to switch on in 2027, and what will it run on?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q277.py [q277.csv]
"""
import csv, os, sys

SPEC = [["sum", "mw27_64550", "p27_64550"], ["sum", "mw27_68396", "p27_68396"], ["sum", "mw27_3407", "p27_3407"], ["sum", "mw27_728", "p27_728"], ["sum", "mw27_69857", "p27_69857"], ["count", "units27_64550", "p27_64550"], ["count", "units27_68396", "p27_68396"], ["count", "units27_3407", "p27_3407"], ["count", "units27_728", "p27_728"], ["count", "units27_69857", "p27_69857"], ["sum", "mw26_66923", "a26_66923"]]
EXPECTED = {"mw27_64550": 2640.0, "mw27_68396": 2400.0, "mw27_3407": 1830.6, "mw27_728": 1448.4, "mw27_69857": 1400.0, "units27_64550": 1.0, "units27_68396": 2.0, "units27_3407": 18.0, "units27_728": 3.0, "units27_69857": 2.0, "mw26_66923": 2561.2}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q277.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
