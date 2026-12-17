"""Reprint the figures of question q162 of chain 920 from q162.csv alone.

When did a gallon of diesel last cost less than a gallon of regular gasoline?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q162.py [q162.csv]
"""
import csv, os, sys

SPEC = [["val", "d_last", "d_last"], ["val", "g_last", "g_last"], ["count", "n_cheaper", "d_cheaper"], ["count", "n_all", "d_all"], ["share", "cheaper_share", "n_cheaper", "n_all"], ["mean", "d26", "d26"], ["mean", "g26", "g26"], ["diff", "gap26", "d26", "g26"], ["val", "d_now", "d_now"], ["val", "g_now", "g_now"], ["diff", "gap_now", "d_now", "g_now"]]
EXPECTED = {"d_last": 2.561, "g_last": 2.637, "n_cheaper": 322.0, "n_all": 1708.0, "cheaper_share": 18.852459016393443, "d26": 5.208469387755102, "g26": 3.854428571428571, "gap26": 1.3540408163265307, "d_now": 5.286, "g_now": 3.464, "gap_now": 1.8219999999999996}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q162.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
