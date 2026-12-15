"""Reprint the figures of question q194 of chain 920 from q194.csv alone.

How much of the crude oil America's refineries run comes from abroad, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q194.py [q194.csv]
"""
import csv, os, sys

SPEC = [["mean", "imp16", "imp16"], ["mean", "run16", "run16"], ["mean", "net16", "net16"], ["share", "imp_share16", "imp16", "run16"], ["share", "net_share16", "net16", "run16"], ["count", "n16", "run16"], ["mean", "imp26", "imp26"], ["mean", "run26", "run26"], ["mean", "net26", "net26"], ["share", "imp_share26", "imp26", "run26"], ["share", "net_share26", "net26", "run26"], ["count", "n26", "run26"]]
EXPECTED = {"imp16": 7899.207547169812, "run16": 16242.66037735849, "net16": 7414.132075471698, "imp_share16": 48.63247376754203, "net_share16": 45.64604506418574, "n16": 53.0, "imp26": 6163.104166666667, "run26": 16706.979166666668, "net26": 1964.2083333333333, "imp_share26": 36.88939876673296, "net_share26": 11.75681320805302, "n26": 48.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q194.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
