"""Reprint the figures of question q568 of chain 920 from q568.csv alone.

How fast is public charging for electric cars growing in Europe?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q568.py [q568.csv]
"""
import csv, os, sys

SPEC = [["sum", "total_points_2025", "total2025"], ["sum", "total_points_2021", "total2021"], ["ratio", "total_ratio", "total_points_2025", "total_points_2021"], ["count", "total_members", "total2025"], ["sum", "dc_points_2025", "dc2025"], ["sum", "dc_points_2021", "dc2021"], ["ratio", "dc_ratio", "dc_points_2025", "dc_points_2021"], ["count", "dc_members", "dc2025"], ["max", "top_member_points_2025", "t25all"], ["argmax", "top_member_2025", "t25all"]]
EXPECTED = {"total_points_2025": 602591.0, "total_points_2021": 182197.0, "total_ratio": 3.3073596162395646, "total_members": 14.0, "dc_points_2025": 93772.0, "dc_points_2021": 11075.0, "dc_ratio": 8.466997742663656, "dc_members": 11.0, "top_member_points_2025": 209513.0, "top_member_2025": "NL"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q568.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
