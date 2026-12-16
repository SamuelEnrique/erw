"""Reprint the figures of question q684 of chain 920 from q684.csv alone.

Does Canada sell the US more electricity in winter or in summer, and by how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q684.py [q684.csv]
"""
import csv, os, sys

SPEC = [["count", "exp_winter_months", "exp_w"], ["count", "exp_summer_months", "exp_s"], ["mean", "exp_winter_mean", "exp_w"], ["mean", "exp_summer_mean", "exp_s"], ["ratio", "exp_winter_over_summer", "exp_winter_mean", "exp_summer_mean"], ["sum", "exp_winter2526", "exp_w26"], ["sum", "exp_summer2025", "exp_s25"], ["count", "imp_winter_months", "imp_w"], ["count", "imp_summer_months", "imp_s"], ["mean", "imp_winter_mean", "imp_w"], ["mean", "imp_summer_mean", "imp_s"], ["ratio", "imp_winter_over_summer", "imp_winter_mean", "imp_summer_mean"], ["sum", "imp_winter2526", "imp_w26"], ["sum", "imp_summer2025", "imp_s25"]]
EXPECTED = {"exp_winter_months": 30.0, "exp_summer_months": 30.0, "exp_winter_mean": 4837012.333333333, "exp_summer_mean": 5676543.8, "exp_winter_over_summer": 0.8521051723996798, "exp_winter2526": 9066882.0, "exp_summer2025": 8631030.0, "imp_winter_months": 30.0, "imp_summer_months": 30.0, "imp_winter_mean": 1341752.8666666667, "imp_summer_mean": 1150260.9333333333, "imp_winter_over_summer": 1.1664769512587114, "imp_winter2526": 7655058.0, "imp_summer2025": 6113531.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q684.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
