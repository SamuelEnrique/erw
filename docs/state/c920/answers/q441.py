"""Reprint the figures of question q441 of chain 920 from q441.csv alone.

When the Christmas lights go on at five in the evening, how much CO2 comes with each extra kilowatt-hour, against the same kilowatt-hour at one in the afternoon?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q441.py [q441.csv]
"""
import csv, os, sys

SPEC = [["mean", "dec_17_texas", "dec17_texas"], ["mean", "dec_13_texas", "dec13_texas"], ["ratio", "dec_ratio_texas", "dec_17_texas", "dec_13_texas"], ["count", "days_texas", "dec17_texas"], ["mean", "year_mean_texas", "year_texas"], ["mean", "dec_17_california", "dec17_california"], ["mean", "dec_13_california", "dec13_california"], ["ratio", "dec_ratio_california", "dec_17_california", "dec_13_california"], ["count", "days_california", "dec17_california"], ["mean", "year_mean_california", "year_california"]]
EXPECTED = {"dec_17_texas": 555.5163580645161, "dec_13_texas": 520.8695322580645, "dec_ratio_texas": 1.0665172824685123, "days_texas": 31.0, "year_mean_texas": 557.0070069634703, "dec_17_california": 438.4561677419355, "dec_13_california": 422.2819096774194, "dec_ratio_california": 1.0383020387420139, "days_california": 31.0, "year_mean_california": 428.7962460844749}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q441.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
