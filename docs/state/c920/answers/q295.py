"""Reprint the figures of question q295 of chain 920 from q295.csv alone.

In which month of the year do the country's dams make the most electricity?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q295.py [q295.csv]
"""
import csv, os, sys

SPEC = [["mean", "avg_01", "m01"], ["val", "last_01", "l01"], ["mean", "avg_02", "m02"], ["val", "last_02", "l02"], ["mean", "avg_03", "m03"], ["val", "last_03", "l03"], ["mean", "avg_04", "m04"], ["val", "last_04", "l04"], ["mean", "avg_05", "m05"], ["val", "last_05", "l05"], ["mean", "avg_06", "m06"], ["val", "last_06", "l06"], ["mean", "avg_07", "m07"], ["val", "last_07", "l07"], ["mean", "avg_08", "m08"], ["val", "last_08", "l08"], ["mean", "avg_09", "m09"], ["val", "last_09", "l09"], ["mean", "avg_10", "m10"], ["val", "last_10", "l10"], ["mean", "avg_11", "m11"], ["val", "last_11", "l11"], ["mean", "avg_12", "m12"], ["val", "last_12", "l12"]]
EXPECTED = {"avg_01": 23526683.698400002, "last_01": 20623811.76, "avg_02": 21109495.3328, "last_02": 18852480.02, "avg_03": 23875748.4948, "last_03": 22699906.0, "avg_04": 23963566.2416, "last_04": 23472703.91, "avg_05": 27054734.8248, "last_05": 25471243.47, "avg_06": 26262318.037199996, "last_06": 22908912.09, "avg_07": 24184433.9584, "last_07": 20370286.53, "avg_08": 21201121.1616, "last_08": 19215558.62, "avg_09": 17333394.8428, "last_09": 15000283.0, "avg_10": 17148724.393600002, "last_10": 14815230.19, "avg_11": 18860964.9544, "last_11": 16391713.15, "avg_12": 22001577.776, "last_12": 21480447.04}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q295.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
