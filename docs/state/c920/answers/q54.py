"""Reprint the figures of question q54 of chain 920 from q54.csv alone.

Did the US send more natural gas abroad by ship this year than last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q54.py [q54.csv]
"""
import csv, os, sys

SPEC = [["sum", "lng2016_mmcf", "lng2016"], ["sum", "lng2017_mmcf", "lng2017"], ["sum", "lng2018_mmcf", "lng2018"], ["sum", "lng2019_mmcf", "lng2019"], ["sum", "lng2020_mmcf", "lng2020"], ["sum", "lng2021_mmcf", "lng2021"], ["sum", "lng2022_mmcf", "lng2022"], ["sum", "lng2023_mmcf", "lng2023"], ["sum", "lng2024_mmcf", "lng2024"], ["sum", "lng2025_mmcf", "lng2025"], ["sum", "lng2026_mmcf", "lng2026"], ["pct", "lng_pct", "lng2026_mmcf", "lng2025_mmcf"]]
EXPECTED = {"lng2016_mmcf": 111342.0, "lng2017_mmcf": 464061.0, "lng2018_mmcf": 762296.0, "lng2019_mmcf": 1229239.0, "lng2020_mmcf": 1579410.0, "lng2021_mmcf": 2609384.0, "lng2022_mmcf": 2910593.0, "lng2023_mmcf": 3147892.0, "lng2024_mmcf": 3200144.0, "lng2025_mmcf": 3892960.0, "lng2026_mmcf": 4702327.0, "lng_pct": 20.790529571328765}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q54.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
