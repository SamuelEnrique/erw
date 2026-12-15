"""Reprint the figures of question q08 of chain 920 from q08.csv alone.

Is New Year's Day the quietest day of the year on the grid?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q08.py [q08.csv]
"""
import csv, os, sys

SPEC = [["argmin", "quietest_2019", "y2019"], ["argmin", "quietest_2020", "y2020"], ["argmin", "quietest_2021", "y2021"], ["argmin", "quietest_2022", "y2022"], ["argmin", "quietest_2023", "y2023"], ["argmin", "quietest_2024", "y2024"], ["argmin", "quietest_2025", "y2025"], ["rank", "nyd_2019_rank", "y2019", "2019-01-01 Tue"], ["rank", "nyd_2020_rank", "y2020", "2020-01-01 Wed"], ["rank", "nyd_2021_rank", "y2021", "2021-01-01 Fri"], ["rank", "nyd_2022_rank", "y2022", "2022-01-01 Sat"], ["rank", "nyd_2023_rank", "y2023", "2023-01-01 Sun"], ["rank", "nyd_2024_rank", "y2024", "2024-01-01 Mon"], ["rank", "nyd_2025_rank", "y2025", "2025-01-01 Wed"], ["count", "days_2025", "y2025"]]
EXPECTED = {"quietest_2019": "2019-04-21 Sun", "quietest_2020": "2020-04-05 Sun", "quietest_2021": "2021-04-04 Sun", "quietest_2022": "2022-10-30 Sun", "quietest_2023": "2023-04-09 Sun", "quietest_2024": "2024-03-31 Sun", "quietest_2025": "2025-04-20 Sun", "nyd_2019_rank": 73.0, "nyd_2020_rank": 121.0, "nyd_2021_rank": 126.0, "nyd_2022_rank": 49.0, "nyd_2023_rank": 10.0, "nyd_2024_rank": 133.0, "nyd_2025_rank": 94.0, "days_2025": 365.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q08.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
