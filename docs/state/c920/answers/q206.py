"""Reprint the figures of question q206 of chain 920 from q206.csv alone.

Of the natural gas the country burns, how much goes to making electricity, against heating homes?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q206.py [q206.csv]
"""
import csv, os, sys

SPEC = [["sum", "res_01", "res01"], ["sum", "res_25", "res25"], ["sum", "res_26", "res26"], ["sum", "com_01", "com01"], ["sum", "com_25", "com25"], ["sum", "com_26", "com26"], ["sum", "ind_01", "ind01"], ["sum", "ind_25", "ind25"], ["sum", "ind_26", "ind26"], ["sum", "pow_01", "pow01"], ["sum", "pow_25", "pow25"], ["sum", "pow_26", "pow26"], ["sum", "tot_01", "tot01"], ["sum", "tot_25", "tot25"], ["sum", "tot_26", "tot26"], ["share", "res_share_01", "res_01", "tot_01"], ["share", "com_share_01", "com_01", "tot_01"], ["share", "ind_share_01", "ind_01", "tot_01"], ["share", "pow_share_01", "pow_01", "tot_01"], ["share", "res_share_25", "res_25", "tot_25"], ["share", "com_share_25", "com_25", "tot_25"], ["share", "ind_share_25", "ind_25", "tot_25"], ["share", "pow_share_25", "pow_25", "tot_25"], ["share", "res_share_26", "res_26", "tot_26"], ["share", "com_share_26", "com_26", "tot_26"], ["share", "ind_share_26", "ind_26", "tot_26"], ["share", "pow_share_26", "pow_26", "tot_26"], ["ratio", "pow_over_res_25", "pow_25", "res_25"], ["pct", "pow_pct_01_25", "pow_25", "pow_01"], ["pct", "res_pct_01_25", "res_25", "res_01"]]
EXPECTED = {"res_01": 4771340.0, "res_25": 4842571.0, "res_26": 2886921.0, "com_01": 3022710.0, "com_25": 3605656.0, "com_26": 2120897.0, "ind_01": 7344219.0, "ind_25": 8626093.0, "ind_26": 5028700.0, "pow_01": 5342301.0, "pow_25": 13054265.0, "pow_26": 7589883.0, "tot_01": 22238623.0, "tot_25": 33515700.0, "tot_26": 19638973.0, "res_share_01": 21.45519531492575, "com_share_01": 13.592163507605665, "ind_share_01": 33.02461218034948, "pow_share_01": 24.022624961986182, "res_share_25": 14.448664357301205, "com_share_25": 10.758110378121298, "ind_share_25": 25.737469305429993, "pow_share_25": 38.94970118481786, "res_share_26": 14.699959106822948, "com_share_26": 10.799429277691864, "ind_share_26": 25.605717773531232, "pow_share_26": 38.647046360316295, "pow_over_res_25": 2.6957302226441286, "pow_pct_01_25": 144.3565984020743, "res_pct_01_25": 1.4928929818457615}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q206.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
