"""Reprint the figures of question q375 of chain 920 from q375.csv alone.

How many American homes let the utility switch something off on a hot day, and what do they save the grid?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q375.py [q375.csv]
"""
import csv, os, sys

SPEC = [["sum", "enrolled_2015", "customers2015"], ["sum", "potential_mw_2015", "potential2015"], ["sum", "actual_mw_2015", "actual2015"], ["sum", "incentives_2015", "customer2015"], ["mean", "homes_2015", "h2015"], ["share", "share_2015", "enrolled_2015", "homes_2015"], ["ratio", "usd_per_enrolled_2015", "incentives_2015", "enrolled_2015"], ["sum", "enrolled_2025", "customers2025"], ["sum", "potential_mw_2025", "potential2025"], ["sum", "actual_mw_2025", "actual2025"], ["sum", "incentives_2025", "customer2025"], ["mean", "homes_2025", "h2025"], ["share", "share_2025", "enrolled_2025", "homes_2025"], ["ratio", "usd_per_enrolled_2025", "incentives_2025", "enrolled_2025"]]
EXPECTED = {"enrolled_2015": 8122922.0, "potential_mw_2015": 8668.9, "actual_mw_2015": 3430.3, "incentives_2015": 319049000.0, "homes_2015": 129811667.41666667, "share_2015": 6.25746680683734, "usd_per_enrolled_2015": 39.27761463177906, "enrolled_2025": 11487568.0, "potential_mw_2025": 10586.226, "actual_mw_2025": 4977.216, "incentives_2025": 306240555.0, "homes_2025": 144800862.0, "share_2025": 7.933356087341524, "usd_per_enrolled_2025": 26.65843240275052}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q375.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
