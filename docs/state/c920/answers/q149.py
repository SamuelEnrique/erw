"""Reprint the figures of question q149 of chain 920 from q149.csv alone.

Does the country use more electricity than ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q149.py [q149.csv]
"""
import csv, os, sys

SPEC = [["sum", "u2016", "u2016"], ["sum", "u2025", "u2025"], ["sum", "u2026", "u2026"], ["pct", "pct16", "u2026", "u2016"], ["pct", "pct25", "u2026", "u2025"], ["sum", "res2016", "res2016"], ["sum", "res2026", "res2026"], ["pct", "res_pct", "res2026", "res2016"], ["sum", "com2016", "com2016"], ["sum", "com2026", "com2026"], ["pct", "com_pct", "com2026", "com2016"], ["sum", "ind2016", "ind2016"], ["sum", "ind2026", "ind2026"], ["pct", "ind_pct", "ind2026", "ind2016"]]
EXPECTED = {"u2016": 2877741753.13, "u2025": 3114844003.21, "u2026": 3189191158.9700003, "pct16": 10.822701707032945, "pct25": 2.386866105762664, "res2016": 1095025240.41, "res2026": 1204880777.0, "res_pct": 10.032237845847991, "com2016": 1038996621.01, "com2026": 1184249966.17, "com_pct": 13.98015568316291, "ind2016": 738080144.41, "ind2026": 794629421.12, "ind_pct": 7.661671586519092}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q149.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
