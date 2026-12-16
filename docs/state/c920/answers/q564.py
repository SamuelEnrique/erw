"""Reprint the figures of question q564 of chain 920 from q564.csv alone.

How much power could America get from the dams it already has that make none?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q564.py [q564.csv]
"""
import csv, os, sys

SPEC = [["count", "dams", "all"], ["sum", "total_mw", "all"], ["sum", "mwh_year", "mwh"], ["max", "top_mw", "all"], ["argmax", "top_name", "all"], ["sum", "top10_mw", "top10"], ["share", "top10_share_pct", "top10_mw", "total_mw"], ["count", "dams_over_100mw", "over100"], ["count", "border_dams", "border"], ["sum", "border_mw", "border"]]
EXPECTED = {"dams": 597.0, "total_mw": 10801.259791, "mwh_year": 40380065.62756, "top_mw": 496.049783, "top_name": "OHIO RIVER LOCKS & DAM 53", "top10_mw": 3063.470846, "top10_share_pct": 28.36216242620694, "dams_over_100mw": 23.0, "border_dams": 36.0, "border_mw": 3504.26269}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q564.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
