"""Reprint the figures of question q404 of chain 920 from q404.csv alone.

Are the rivers running higher or lower than usual this December?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q404.py [q404.csv]
"""
import csv, os, sys

SPEC = [["mean", "cfs_06342500_2015", "q06342500_2015"], ["mean", "cfs_06342500_2016", "q06342500_2016"], ["mean", "cfs_06342500_2017", "q06342500_2017"], ["mean", "cfs_06342500_2018", "q06342500_2018"], ["mean", "cfs_06342500_2019", "q06342500_2019"], ["mean", "cfs_06342500_2020", "q06342500_2020"], ["mean", "cfs_06342500_2021", "q06342500_2021"], ["mean", "cfs_06342500_2022", "q06342500_2022"], ["mean", "cfs_06342500_2023", "q06342500_2023"], ["mean", "cfs_06342500_2024", "q06342500_2024"], ["mean", "cfs_06342500_2025", "q06342500_2025"], ["mean", "cfs_06342500_2026", "q06342500_2026"], ["mean", "cfs_11370500_2015", "q11370500_2015"], ["mean", "cfs_11370500_2016", "q11370500_2016"], ["mean", "cfs_11370500_2017", "q11370500_2017"], ["mean", "cfs_11370500_2018", "q11370500_2018"], ["mean", "cfs_11370500_2019", "q11370500_2019"], ["mean", "cfs_11370500_2020", "q11370500_2020"], ["mean", "cfs_11370500_2021", "q11370500_2021"], ["mean", "cfs_11370500_2022", "q11370500_2022"], ["mean", "cfs_11370500_2023", "q11370500_2023"], ["mean", "cfs_11370500_2024", "q11370500_2024"], ["mean", "cfs_11370500_2025", "q11370500_2025"], ["mean", "cfs_11370500_2026", "q11370500_2026"]]
EXPECTED = {"cfs_06342500_2015": 13209.09090909091, "cfs_06342500_2016": 13786.363636363636, "cfs_06342500_2017": 17827.272727272728, "cfs_06342500_2018": 30290.909090909092, "cfs_06342500_2019": 47195.454545454544, "cfs_06342500_2020": 14181.818181818182, "cfs_06342500_2021": 13772.727272727272, "cfs_06342500_2022": 14045.454545454546, "cfs_06342500_2023": 17804.545454545456, "cfs_06342500_2024": 13545.454545454546, "cfs_06342500_2025": 14390.90909090909, "cfs_06342500_2026": 12900.0, "cfs_11370500_2015": 6742.727272727273, "cfs_11370500_2016": 7117.272727272727, "cfs_11370500_2017": 8054.545454545455, "cfs_11370500_2018": 7486.818181818182, "cfs_11370500_2019": 7252.727272727273, "cfs_11370500_2020": 6276.818181818182, "cfs_11370500_2021": 6775.909090909091, "cfs_11370500_2022": 3891.818181818182, "cfs_11370500_2023": 6405.909090909091, "cfs_11370500_2024": 6658.181818181818, "cfs_11370500_2025": 7249.545454545455, "cfs_11370500_2026": 6047.272727272727}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q404.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
