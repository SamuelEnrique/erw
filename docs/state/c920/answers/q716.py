"""Reprint the figures of question q716 of chain 920 from q716.csv alone.

How much colder was the first part of December 2026 than the same days of 2025 where the grids measure their weather?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q716.py [q716.csv]
"""
import csv, os, sys

SPEC = [["mean", "mean_2026_KBOS", "o_KBOS"], ["count", "obs_2026_KBOS", "o_KBOS"], ["mean", "mean_2026_KDFW", "o_KDFW"], ["count", "obs_2026_KDFW", "o_KDFW"], ["mean", "mean_2026_KIND", "o_KIND"], ["count", "obs_2026_KIND", "o_KIND"], ["mean", "mean_2026_KLAX", "o_KLAX"], ["count", "obs_2026_KLAX", "o_KLAX"], ["mean", "mean_2026_KLGA", "o_KLGA"], ["count", "obs_2026_KLGA", "o_KLGA"], ["mean", "mean_2026_KOKC", "o_KOKC"], ["count", "obs_2026_KOKC", "o_KOKC"], ["mean", "mean_2026_KPHL", "o_KPHL"], ["count", "obs_2026_KPHL", "o_KPHL"], ["mean", "mean_2025_KLGA", "p_KLGA"], ["count", "days_2025_KLGA", "p_KLGA"], ["mean", "mean_2025_KBOS", "p_KBOS"], ["count", "days_2025_KBOS", "p_KBOS"]]
EXPECTED = {"mean_2026_KBOS": 43.6224025974026, "obs_2026_KBOS": 308.0, "mean_2026_KDFW": 57.498039215686276, "obs_2026_KDFW": 306.0, "mean_2026_KIND": 44.42857142857143, "obs_2026_KIND": 308.0, "mean_2026_KLAX": 61.19292604501608, "obs_2026_KLAX": 311.0, "mean_2026_KLGA": 48.98838709677419, "obs_2026_KLGA": 310.0, "mean_2026_KOKC": 48.893159609120524, "obs_2026_KOKC": 307.0, "mean_2026_KPHL": 47.37556270096463, "obs_2026_KPHL": 311.0, "mean_2025_KLGA": 34.57480769230769, "days_2025_KLGA": 13.0, "mean_2025_KBOS": 31.83153846153846, "days_2025_KBOS": 13.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q716.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
