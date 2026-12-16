"""Reprint the figures of question q562 of chain 920 from q562.csv alone.

Which state's mines sent the most coal to American power plants in 2025, and to how many states?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q562.py [q562.csv]
"""
import csv, os, sys

SPEC = [["sum", "all_tons_2025", "all_2025"], ["sum", "top_tons_2025", "top_2025"], ["sum", "second_tons_2025", "sec_2025"], ["share", "top_share_pct_2025", "top_tons_2025", "all_tons_2025"], ["sum", "all_tons_2015", "all_2015"], ["sum", "top_tons_2015", "top_2015"], ["sum", "second_tons_2015", "sec_2015"], ["share", "top_share_pct_2015", "top_tons_2015", "all_tons_2015"]]
EXPECTED = {"all_tons_2025": 372433981.0, "top_tons_2025": 201337574.0, "second_tons_2025": 27718542.0, "top_share_pct_2025": 54.05993659853503, "all_tons_2015": 716146504.0, "top_tons_2015": 367941743.0, "second_tons_2015": 38989653.0, "top_share_pct_2015": 51.377998907329726}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q562.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
