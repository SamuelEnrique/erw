"""Reprint the figures of question q158 of chain 920 from q158.csv alone.

How much natural gas does the US send to Mexico by pipeline, against what it ships by sea?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q158.py [q158.csv]
"""
import csv, os, sys

SPEC = [["sum", "mx26", "mx2026"], ["sum", "mx25", "mx2025"], ["sum", "mx16", "mx2016"], ["pct", "mx_pct", "mx26", "mx25"], ["sum", "lng26", "lng2026"], ["sum", "lng25", "lng2025"], ["sum", "lng16", "lng2016"], ["pct", "lng_pct", "lng26", "lng25"], ["sum", "cn26", "cn2026"], ["sum", "cn25", "cn2025"], ["sum", "cn16", "cn2016"], ["pct", "cn_pct", "cn26", "cn25"], ["ratio", "lng_over_mx", "lng26", "mx26"], ["ratio", "mx_grow16", "mx26", "mx16"], ["ratio", "lng_grow16", "lng26", "lng16"]]
EXPECTED = {"mx26": 1904581.0, "mx25": 1846149.0, "mx16": 1015128.0, "mx_pct": 3.16507497498848, "lng26": 4733467.0, "lng25": 3911153.0, "lng16": 109039.0, "lng_pct": 21.024848682728603, "cn26": 825008.0, "cn25": 737188.0, "cn16": 555899.0, "cn_pct": 11.912836345681166, "lng_over_mx": 2.4853062169579556, "mx_grow16": 1.8761978784941407, "lng_grow16": 43.410770458276396}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q158.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
