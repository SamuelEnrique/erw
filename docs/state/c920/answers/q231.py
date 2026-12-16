"""Reprint the figures of question q231 of chain 920 from q231.csv alone.

How much less gasoline do Americans buy in January than in July?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q231.py [q231.csv]
"""
import csv, os, sys

SPEC = [["argmin", "low_2017", "all2017"], ["argmax", "high_2017", "all2017"], ["min", "min_2017", "all2017"], ["max", "max_2017", "all2017"], ["argmin", "low_2018", "all2018"], ["argmax", "high_2018", "all2018"], ["min", "min_2018", "all2018"], ["max", "max_2018", "all2018"], ["argmin", "low_2019", "all2019"], ["argmax", "high_2019", "all2019"], ["min", "min_2019", "all2019"], ["max", "max_2019", "all2019"], ["argmin", "low_2020", "all2020"], ["argmax", "high_2020", "all2020"], ["min", "min_2020", "all2020"], ["max", "max_2020", "all2020"], ["argmin", "low_2021", "all2021"], ["argmax", "high_2021", "all2021"], ["min", "min_2021", "all2021"], ["max", "max_2021", "all2021"], ["argmin", "low_2022", "all2022"], ["argmax", "high_2022", "all2022"], ["min", "min_2022", "all2022"], ["max", "max_2022", "all2022"], ["argmin", "low_2023", "all2023"], ["argmax", "high_2023", "all2023"], ["min", "min_2023", "all2023"], ["max", "max_2023", "all2023"], ["argmin", "low_2024", "all2024"], ["argmax", "high_2024", "all2024"], ["min", "min_2024", "all2024"], ["max", "max_2024", "all2024"], ["argmin", "low_2025", "all2025"], ["argmax", "high_2025", "all2025"], ["min", "min_2025", "all2025"], ["max", "max_2025", "all2025"], ["argmin", "low_2026", "all2026"], ["argmax", "high_2026", "all2026"], ["min", "min_2026", "all2026"], ["max", "max_2026", "all2026"], ["val", "jan_2017", "jan2017"], ["val", "jul_2017", "jul2017"], ["pct", "jan_vs_jul_2017", "jan_2017", "jul_2017"], ["val", "jan_2018", "jan2018"], ["val", "jul_2018", "jul2018"], ["pct", "jan_vs_jul_2018", "jan_2018", "jul_2018"], ["val", "jan_2019", "jan2019"], ["val", "jul_2019", "jul2019"], ["pct", "jan_vs_jul_2019", "jan_2019", "jul_2019"], ["val", "jan_2020", "jan2020"], ["val", "jul_2020", "jul2020"], ["pct", "jan_vs_jul_2020", "jan_2020", "jul_2020"], ["val", "jan_2021", "jan2021"], ["val", "jul_2021", "jul2021"], ["pct", "jan_vs_jul_2021", "jan_2021", "jul_2021"], ["val", "jan_2022", "jan2022"], ["val", "jul_2022", "jul2022"], ["pct", "jan_vs_jul_2022", "jan_2022", "jul_2022"], ["val", "jan_2023", "jan2023"], ["val", "jul_2023", "jul2023"], ["pct", "jan_vs_jul_2023", "jan_2023", "jul_2023"], ["val", "jan_2024", "jan2024"], ["val", "jul_2024", "jul2024"], ["pct", "jan_vs_jul_2024", "jan_2024", "jul_2024"], ["val", "jan_2025", "jan2025"], ["val", "jul_2025", "jul2025"], ["pct", "jan_vs_jul_2025", "jan_2025", "jul_2025"], ["val", "jan_2026", "jan2026"], ["val", "jul_2026", "jul2026"], ["pct", "jan_vs_jul_2026", "jan_2026", "jul_2026"]]
EXPECTED = {"low_2017": "2017-01", "high_2017": "2017-06", "min_2017": 8507.0, "max_2017": 9772.0, "low_2018": "2018-01", "high_2018": "2018-06", "min_2018": 8788.0, "max_2018": 9797.0, "low_2019": "2019-01", "high_2019": "2019-08", "min_2019": 8778.0, "max_2019": 9834.0, "low_2020": "2020-04", "high_2020": "2020-02", "min_2020": 5866.0, "max_2020": 9050.0, "low_2021": "2021-01", "high_2021": "2021-06", "min_2021": 7723.0, "max_2021": 9362.0, "low_2022": "2022-01", "high_2022": "2022-05", "min_2022": 8062.0, "max_2022": 9119.0, "low_2023": "2023-01", "high_2023": "2023-06", "min_2023": 8291.0, "max_2023": 9366.0, "low_2024": "2024-01", "high_2024": "2024-05", "min_2024": 8290.0, "max_2024": 9391.0, "low_2025": "2025-01", "high_2025": "2025-06", "min_2025": 8442.0, "max_2025": 9394.0, "low_2026": "2026-01", "high_2026": "2026-04", "min_2026": 8258.0, "max_2026": 9123.0, "jan_2017": 8507.0, "jul_2017": 9595.0, "jan_vs_jul_2017": -11.3392391870766, "jan_2018": 8788.0, "jul_2018": 9640.0, "jan_vs_jul_2018": -8.838174273858924, "jan_2019": 8778.0, "jul_2019": 9533.0, "jan_vs_jul_2019": -7.919857337669145, "jan_2020": 8724.0, "jul_2020": 8460.0, "jan_vs_jul_2020": 3.1205673758865293, "jan_2021": 7723.0, "jul_2021": 9297.0, "jan_vs_jul_2021": -16.930192535226418, "jan_2022": 8062.0, "jul_2022": 8812.0, "jan_vs_jul_2022": -8.511121198365867, "jan_2023": 8291.0, "jul_2023": 8979.0, "jan_vs_jul_2023": -7.66232319857445, "jan_2024": 8290.0, "jul_2024": 9318.0, "jan_vs_jul_2024": -11.032410388495384, "jan_2025": 8442.0, "jul_2025": 9177.0, "jan_vs_jul_2025": -8.0091533180778, "jan_2026": 8258.0, "jul_2026": 8946.0, "jan_vs_jul_2026": -7.690587972278118}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q231.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
