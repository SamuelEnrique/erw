"""Reprint the figures of question q464 of chain 920 from q464.csv alone.

How much power plant capacity was out of service in the coldest hour of last winter, against a summer peak?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q464.py [q464.csv]
"""
import csv, os, sys

SPEC = [["mean", "mean_winter", "winter"], ["max", "max_winter", "winter"], ["count", "hours_winter", "winter"], ["argmax", "max_winter_hour", "winter"], ["mean", "mean_summer", "summer"], ["max", "max_summer", "summer"], ["count", "hours_summer", "summer"], ["argmax", "max_summer_hour", "summer"], ["mean", "mean_feb2021", "feb2021"], ["max", "max_feb2021", "feb2021"], ["count", "hours_feb2021", "feb2021"], ["argmax", "max_feb2021_hour", "feb2021"], ["mean", "mean_winter_before", "winter_before"], ["max", "max_winter_before", "winter_before"], ["count", "hours_winter_before", "winter_before"], ["argmax", "max_winter_before_hour", "winter_before"], ["val", "coldest_temp", "coldest"], ["mean", "coldest_mean", "coldest_day"], ["count", "coldest_hours", "coldest_day"], ["pct", "winter_on_summer", "mean_winter", "mean_summer"]]
EXPECTED = {"mean_winter": 11975.579096759258, "max_winter": 21590.745, "hours_winter": 2160.0, "max_winter_hour": "2025-12-01T15:00:00Z", "mean_summer": 10017.797322463768, "max_summer": 17535.337, "hours_summer": 2208.0, "max_summer_hour": "2026-06-01T03:00:00Z", "mean_feb2021": 18305.27050595238, "max_feb2021": 26192.88, "hours_feb2021": 672.0, "max_feb2021_hour": "2021-02-18T06:00:00Z", "mean_winter_before": 14781.274958796295, "max_winter_before": 22650.737, "hours_winter_before": 2160.0, "max_winter_before_hour": "2024-12-04T07:00:00Z", "coldest_temp": 4.578, "coldest_mean": 12587.510958333332, "coldest_hours": 24.0, "winter_on_summer": 19.543036370933443}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q464.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
