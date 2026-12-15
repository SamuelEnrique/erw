"""Reprint the figures of question q130 of chain 920 from q130.csv alone.

How many more dollars does the richest group of households spend on home energy than the poorest, and as a share of income?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q130.py [q130.csv]
"""
import csv, os, sys

SPEC = [["sum", "ami_0_30_ch", "ami_0_30_ch"], ["sum", "ami_0_30_ih", "ami_0_30_ih"], ["sum", "ami_0_30_h", "ami_0_30_h"], ["ratio", "ami_0_30_cost", "ami_0_30_ch", "ami_0_30_h"], ["ratio", "ami_0_30_income", "ami_0_30_ih", "ami_0_30_h"], ["share", "ami_0_30_burden", "ami_0_30_ch", "ami_0_30_ih"], ["count", "ami_0_30_states", "ami_0_30_h"], ["sum", "ami_150_up_ch", "ami_150_up_ch"], ["sum", "ami_150_up_ih", "ami_150_up_ih"], ["sum", "ami_150_up_h", "ami_150_up_h"], ["ratio", "ami_150_up_cost", "ami_150_up_ch", "ami_150_up_h"], ["ratio", "ami_150_up_income", "ami_150_up_ih", "ami_150_up_h"], ["share", "ami_150_up_burden", "ami_150_up_ch", "ami_150_up_ih"], ["count", "ami_150_up_states", "ami_150_up_h"], ["ratio", "rich_over_poor_cost", "ami_150_up_cost", "ami_0_30_cost"], ["diff", "rich_minus_poor_cost", "ami_150_up_cost", "ami_0_30_cost"], ["ratio", "poor_over_rich_burden", "ami_0_30_burden", "ami_150_up_burden"]]
EXPECTED = {"ami_0_30_ch": 32693382562.938946, "ami_0_30_ih": 202595800236.85168, "ami_0_30_h": 16354595.5226, "ami_0_30_cost": 1999.0333920371672, "ami_0_30_income": 12387.698610882164, "ami_0_30_burden": 16.137245947209966, "ami_0_30_states": 51.0, "ami_150_up_ch": 98535632524.55429, "ami_150_up_ih": 7242104078823.996, "ami_150_up_h": 35025283.8559, "ami_150_up_cost": 2813.271490673615, "ami_150_up_income": 206767.89112171796, "ami_150_up_burden": 1.3605939855610987, "ami_150_up_states": 51.0, "rich_over_poor_cost": 1.4073159067176348, "rich_minus_poor_cost": 814.2380986364478, "poor_over_rich_burden": 11.86044192349938}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q130.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
