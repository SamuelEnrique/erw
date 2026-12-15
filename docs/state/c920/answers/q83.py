"""Reprint the figures of question q83 of chain 920 from q83.csv alone.

On a winter day in Texas, how much of the power does the sun give at its best hour, against a summer day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q83.py [q83.csv]
"""
import csv, os, sys

SPEC = [["mean", "w_sol_mw", "w_sol"], ["mean", "w_dem_mw", "w_dem"], ["share", "w_share_pct", "w_sol_mw", "w_dem_mw"], ["count", "w_days", "w_sol"], ["mean", "s_sol_mw", "s_sol"], ["mean", "s_dem_mw", "s_dem"], ["share", "s_share_pct", "s_sol_mw", "s_dem_mw"], ["count", "s_days", "s_sol"], ["ratio", "w_over_s", "w_sol_mw", "s_sol_mw"]]
EXPECTED = {"w_sol_mw": 19343.65168539326, "w_dem_mw": 52158.10112359551, "w_share_pct": 37.086571920162356, "w_days": 89.0, "s_sol_mw": 29800.07608695652, "s_dem_mw": 78867.0, "s_share_pct": 37.78522840599556, "s_days": 92.0, "w_over_s": 0.6491141710158239}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q83.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
