"""Reprint the figures of question q114 of chain 920 from q114.csv alone.

How many Americans work in clean energy, against fossil fuels?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q114.py [q114.csv]
"""
import csv, os, sys

SPEC = [["sum", "solar_jobs", "solar"], ["sum", "wind_jobs", "wind"], ["sum", "coal_jobs", "coal"], ["sum", "gas_jobs", "gas"], ["sum", "oil_jobs", "oil"], ["sum", "ee_jobs", "ee"], ["sum", "batt_jobs", "batt"], ["sum", "fossil_jobs", "fossil"], ["sum", "sunwind_jobs", "sunwind"], ["ratio", "solar_over_coal", "solar_jobs", "coal_jobs"], ["ratio", "sunwind_over_fossil", "sunwind_jobs", "fossil_jobs"]]
EXPECTED = {"solar_jobs": 359372.6286725152, "wind_jobs": 130286.5544205358, "coal_jobs": 125384.02544314062, "gas_jobs": 369592.98202675505, "oil_jobs": 544854.6971238562, "ee_jobs": 2360303.200493801, "batt_jobs": 80926.74096297171, "fossil_jobs": 1039831.7045937518, "sunwind_jobs": 489659.183093051, "solar_over_coal": 2.866175554680083, "sunwind_over_fossil": 0.47090234018624605}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q114.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
