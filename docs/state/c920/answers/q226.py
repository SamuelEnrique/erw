"""Reprint the figures of question q226 of chain 920 from q226.csv alone.

Did the lower 48 use more electricity on Christmas Eve or on Christmas Day last year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q226.py [q226.csv]
"""
import csv, os, sys

SPEC = [["val", "eve_2019", "eve2019"], ["val", "day_2019", "day2019"], ["pct", "day_vs_eve_2019", "day_2019", "eve_2019"], ["mean", "ord_mean_2019", "ord2019"], ["val", "eve_2020", "eve2020"], ["val", "day_2020", "day2020"], ["pct", "day_vs_eve_2020", "day_2020", "eve_2020"], ["mean", "ord_mean_2020", "ord2020"], ["val", "eve_2021", "eve2021"], ["val", "day_2021", "day2021"], ["pct", "day_vs_eve_2021", "day_2021", "eve_2021"], ["mean", "ord_mean_2021", "ord2021"], ["val", "eve_2022", "eve2022"], ["val", "day_2022", "day2022"], ["pct", "day_vs_eve_2022", "day_2022", "eve_2022"], ["mean", "ord_mean_2022", "ord2022"], ["val", "eve_2023", "eve2023"], ["val", "day_2023", "day2023"], ["pct", "day_vs_eve_2023", "day_2023", "eve_2023"], ["mean", "ord_mean_2023", "ord2023"], ["val", "eve_2024", "eve2024"], ["val", "day_2024", "day2024"], ["pct", "day_vs_eve_2024", "day_2024", "eve_2024"], ["mean", "ord_mean_2024", "ord2024"], ["val", "eve_2025", "eve2025"], ["val", "day_2025", "day2025"], ["pct", "day_vs_eve_2025", "day_2025", "eve_2025"], ["mean", "ord_mean_2025", "ord2025"], ["min", "after_min_2025", "after2025"], ["max", "after_max_2025", "after2025"]]
EXPECTED = {"eve_2019": 9838813.0, "day_2019": 9385768.0, "day_vs_eve_2019": -4.604671315533693, "ord_mean_2019": 10904497.130434783, "eve_2020": 10553480.0, "day_2020": 10802898.0, "day_vs_eve_2020": 2.3633720820051884, "ord_mean_2020": 10834911.956521738, "eve_2021": 10033380.0, "day_2021": 9238457.0, "day_vs_eve_2021": -7.922783747849682, "ord_mean_2021": 10708494.956521738, "eve_2022": 14024834.0, "day_2022": 12760795.0, "day_vs_eve_2022": -9.012862469530836, "ord_mean_2022": 11354020.956521738, "eve_2023": 9811231.0, "day_2023": 9609666.0, "day_vs_eve_2023": -2.0544312940955156, "ord_mean_2023": 10989536.739130436, "eve_2024": 11048979.0, "day_2024": 10406140.0, "day_vs_eve_2024": -5.818085091844239, "ord_mean_2024": 11643290.391304348, "eve_2025": 10531704.0, "day_2025": 9992574.0, "day_vs_eve_2025": -5.119114627604427, "ord_mean_2025": 12123026.304347826, "after_min_2025": 10574573.0, "after_max_2025": 12628074.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q226.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
