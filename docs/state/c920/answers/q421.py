"""Reprint the figures of question q421 of chain 920 from q421.csv alone.

How much more electricity does France use on a cold December evening than on a summer evening?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q421.py [q421.csv]
"""
import csv, os, sys

SPEC = [["mean", "eve_jul_2020", "eve_jul_2020"], ["max", "max_jul_2020", "day_jul_2020"], ["mean", "mean_jul_2020", "day_jul_2020"], ["mean", "eve_dec_2020", "eve_dec_2020"], ["max", "max_dec_2020", "day_dec_2020"], ["mean", "mean_dec_2020", "day_dec_2020"], ["mean", "eve_jul_2021", "eve_jul_2021"], ["max", "max_jul_2021", "day_jul_2021"], ["mean", "mean_jul_2021", "day_jul_2021"], ["mean", "eve_dec_2021", "eve_dec_2021"], ["max", "max_dec_2021", "day_dec_2021"], ["mean", "mean_dec_2021", "day_dec_2021"], ["mean", "eve_jul_2022", "eve_jul_2022"], ["max", "max_jul_2022", "day_jul_2022"], ["mean", "mean_jul_2022", "day_jul_2022"], ["mean", "eve_dec_2022", "eve_dec_2022"], ["max", "max_dec_2022", "day_dec_2022"], ["mean", "mean_dec_2022", "day_dec_2022"], ["mean", "eve_jul_2023", "eve_jul_2023"], ["max", "max_jul_2023", "day_jul_2023"], ["mean", "mean_jul_2023", "day_jul_2023"], ["mean", "eve_dec_2023", "eve_dec_2023"], ["max", "max_dec_2023", "day_dec_2023"], ["mean", "mean_dec_2023", "day_dec_2023"], ["mean", "eve_jul_2024", "eve_jul_2024"], ["max", "max_jul_2024", "day_jul_2024"], ["mean", "mean_jul_2024", "day_jul_2024"], ["mean", "eve_dec_2024", "eve_dec_2024"], ["max", "max_dec_2024", "day_dec_2024"], ["mean", "mean_dec_2024", "day_dec_2024"], ["mean", "eve_jul_2025", "eve_jul_2025"], ["max", "max_jul_2025", "day_jul_2025"], ["mean", "mean_jul_2025", "day_jul_2025"], ["mean", "eve_dec_2025", "eve_dec_2025"], ["max", "max_dec_2025", "day_dec_2025"], ["mean", "mean_dec_2025", "day_dec_2025"], ["mean", "eve_jul_2026", "eve_jul_2026"], ["max", "max_jul_2026", "day_jul_2026"], ["mean", "mean_jul_2026", "day_jul_2026"], ["ratio", "eve_ratio_2025", "eve_dec_2025", "eve_jul_2025"], ["pct", "eve_dec_over_jul_2025", "eve_dec_2025", "eve_jul_2025"]]
EXPECTED = {"eve_jul_2020": 46653.99193548387, "max_jul_2020": 54749.0, "mean_jul_2020": 44030.49596774193, "eve_dec_2020": 69313.04838709677, "max_dec_2020": 79829.0, "mean_dec_2020": 63700.4495967742, "eve_jul_2021": 46339.459677419356, "max_jul_2021": 54793.0, "mean_jul_2021": 43892.4939516129, "eve_dec_2021": 71536.75, "max_dec_2021": 84231.0, "mean_dec_2021": 66104.97983870968, "eve_jul_2022": 48243.3064516129, "max_jul_2022": 57717.0, "mean_jul_2022": 44966.978494623654, "eve_dec_2022": 66665.67741935483, "max_dec_2022": 84312.0, "mean_dec_2022": 61580.17069892473, "eve_jul_2023": 45889.9435483871, "max_jul_2023": 55616.0, "mean_jul_2023": 42906.89180107527, "eve_dec_2023": 64443.209677419356, "max_dec_2023": 75846.0, "mean_dec_2023": 59346.93548387097, "eve_jul_2024": 46826.653225806454, "max_jul_2024": 54571.0, "mean_jul_2024": 43646.23319892473, "eve_dec_2024": 66927.42741935483, "max_dec_2024": 77000.0, "mean_dec_2024": 61980.210349462366, "eve_jul_2025": 47444.24193548387, "max_jul_2025": 59733.0, "mean_jul_2025": 44254.11962365591, "eve_dec_2025": 65198.540322580644, "max_dec_2025": 75944.0, "mean_dec_2025": 60412.88575268817, "eve_jul_2026": 50460.73387096774, "max_jul_2026": 57941.0, "mean_jul_2026": 46278.585349462366, "eve_ratio_2025": 1.3742139754543787, "eve_dec_over_jul_2025": 37.42139754543787}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q421.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
