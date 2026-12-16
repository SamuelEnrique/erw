"""Reprint the figures of question q429 of chain 920 from q429.csv alone.

How much of America's coal comes from its single largest mine?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q429.py [q429.csv]
"""
import csv, os, sys

SPEC = [["sum", "tons_total_2024", "all2024"], ["sum", "tons_top_2024", "top2024"], ["share", "share_top_2024", "tons_top_2024", "tons_total_2024"], ["sum", "tons_second_2024", "sec2024"], ["sum", "ten_2024", "ten2024"], ["share", "share_top10_2024", "ten_2024", "tons_total_2024"], ["sum", "tons_total_2014", "all2014"], ["sum", "tons_top_2014", "top2014"], ["share", "share_top_2014", "tons_top_2014", "tons_total_2014"], ["sum", "tons_second_2014", "sec2014"], ["sum", "ten_2014", "ten2014"], ["share", "share_top10_2014", "ten_2014", "tons_total_2014"]]
EXPECTED = {"tons_total_2024": 512540324.0, "tons_top_2024": 59793304.0, "share_top_2024": 11.666068248710125, "tons_second_2024": 44480976.0, "ten_2024": 200568449.0, "share_top10_2024": 39.13222816006181, "tons_total_2014": 1000048758.0, "tons_top_2014": 117965515.0, "share_top_2014": 11.79597635178504, "tons_second_2014": 101016860.0, "ten_2014": 386504188.0, "share_top10_2014": 38.648534374760956}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q429.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
