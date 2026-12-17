"""Reprint the figures of question q230 of chain 920 from q230.csv alone.

How much more electricity did the sun make in December 2025 than in December 2020?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q230.py [q230.csv]
"""
import csv, os, sys

SPEC = [["val", "sol_2015_12", "sol_2015-12"], ["val", "sol_2016_12", "sol_2016-12"], ["val", "sol_2017_12", "sol_2017-12"], ["val", "sol_2018_12", "sol_2018-12"], ["val", "sol_2019_12", "sol_2019-12"], ["val", "sol_2020_12", "sol_2020-12"], ["val", "sol_2021_12", "sol_2021-12"], ["val", "sol_2022_12", "sol_2022-12"], ["val", "sol_2023_12", "sol_2023-12"], ["val", "sol_2024_12", "sol_2024-12"], ["val", "sol_2025_12", "sol_2025-12"], ["val", "sol_2025_06", "sol_2025-06"], ["val", "coal_2025_12", "coal_2025-12"], ["ratio", "dec25_over_dec20", "sol_2025_12", "sol_2020_12"], ["ratio", "dec25_over_jun25", "sol_2025_12", "sol_2025_06"], ["ratio", "dec25_over_dec15", "sol_2025_12", "sol_2015_12"], ["ratio", "sol_over_coal_dec25", "sol_2025_12", "coal_2025_12"]]
EXPECTED = {"sol_2015_12": 1569894.98, "sol_2016_12": 2423523.44, "sol_2017_12": 3035004.69, "sol_2018_12": 3109639.79, "sol_2019_12": 3453075.27, "sol_2020_12": 5091422.56, "sol_2021_12": 6090865.26, "sol_2022_12": 6777135.75, "sol_2023_12": 9112507.04, "sol_2024_12": 12600947.21, "sol_2025_12": 15299375.96, "sol_2025_06": 32585659.56, "coal_2025_12": 66614585.13, "dec25_over_dec20": 3.0049314861817327, "dec25_over_jun25": 0.4695125452909507, "dec25_over_dec15": 9.745477343968576, "sol_over_coal_dec25": 0.2296700629470692}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q230.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
