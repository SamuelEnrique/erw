"""Reprint the figures of question q63 of chain 920 from q63.csv alone.

In Texas, was power on New Year's Day 2026 cheaper or dearer than on an ordinary January day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q63.py [q63.csv]
"""
import csv, os, sys

SPEC = [["val", "nyd_da", "nyd_da"], ["mean", "wk_da_mean", "wk_da"], ["pct", "nyd_vs_wk_da_pct", "nyd_da", "wk_da_mean"], ["count", "wk_days", "wk_da"], ["val", "nyd_rt", "nyd_rt"], ["mean", "wk_rt_mean", "wk_rt"], ["pct", "nyd_vs_wk_rt_pct", "nyd_rt", "wk_rt_mean"]]
EXPECTED = {"nyd_da": 20.1671, "wk_da_mean": 20.40872, "nyd_vs_wk_da_pct": -1.1839057030524125, "wk_days": 10.0, "nyd_rt": 18.2406, "wk_rt_mean": 20.08168, "nyd_vs_wk_rt_pct": -9.167958059285864}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q63.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
