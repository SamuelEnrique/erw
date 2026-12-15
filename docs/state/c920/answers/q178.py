"""Reprint the figures of question q178 of chain 920 from q178.csv alone.

Does Texas's wind blow harder at night than in the day?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q178.py [q178.csv]
"""
import csv, os, sys

SPEC = [["mean", "m00", "h00"], ["mean", "m01", "h01"], ["mean", "m02", "h02"], ["mean", "m03", "h03"], ["mean", "m04", "h04"], ["mean", "m05", "h05"], ["mean", "m06", "h06"], ["mean", "m07", "h07"], ["mean", "m08", "h08"], ["mean", "m09", "h09"], ["mean", "m10", "h10"], ["mean", "m11", "h11"], ["mean", "m12", "h12"], ["mean", "m13", "h13"], ["mean", "m14", "h14"], ["mean", "m15", "h15"], ["mean", "m16", "h16"], ["mean", "m17", "h17"], ["mean", "m18", "h18"], ["mean", "m19", "h19"], ["mean", "m20", "h20"], ["mean", "m21", "h21"], ["mean", "m22", "h22"], ["mean", "m23", "h23"], ["count", "n00", "h00"]]
EXPECTED = {"m00": 17249.152298850575, "m01": 16882.96275071633, "m02": 16435.749279538904, "m03": 15776.324712643678, "m04": 15175.169540229885, "m05": 14584.08908045977, "m06": 14056.813218390804, "m07": 13391.781609195403, "m08": 11929.698275862069, "m09": 11082.80459770115, "m10": 10897.379310344828, "m11": 10534.76724137931, "m12": 10186.92816091954, "m13": 10154.752873563219, "m14": 10413.55459770115, "m15": 10879.540229885057, "m16": 11510.330459770115, "m17": 12276.28735632184, "m18": 13300.03735632184, "m19": 14483.80459770115, "m20": 15473.669540229885, "m21": 16462.313218390806, "m22": 17107.545977011494, "m23": 17318.91091954023, "n00": 348.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q178.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
