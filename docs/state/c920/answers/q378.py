"""Reprint the figures of question q378 of chain 920 from q378.csv alone.

Did the world prices of oil, natural gas and coal fall in 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q378.py [q378.csv]
"""
import csv, os, sys

SPEC = [["mean", "crude_oil_average_2022", "crude_oil_average_2022"], ["mean", "crude_oil_average_2025", "crude_oil_average_2025"], ["mean", "crude_oil_average_2026", "crude_oil_average_2026"], ["pct", "crude_oil_average_vs_2025", "crude_oil_average_2026", "crude_oil_average_2025"], ["pct", "crude_oil_average_vs_2022", "crude_oil_average_2026", "crude_oil_average_2022"], ["mean", "natural_gas_us_2022", "natural_gas_us_2022"], ["mean", "natural_gas_us_2025", "natural_gas_us_2025"], ["mean", "natural_gas_us_2026", "natural_gas_us_2026"], ["pct", "natural_gas_us_vs_2025", "natural_gas_us_2026", "natural_gas_us_2025"], ["pct", "natural_gas_us_vs_2022", "natural_gas_us_2026", "natural_gas_us_2022"], ["mean", "natural_gas_europe_2022", "natural_gas_europe_2022"], ["mean", "natural_gas_europe_2025", "natural_gas_europe_2025"], ["mean", "natural_gas_europe_2026", "natural_gas_europe_2026"], ["pct", "natural_gas_europe_vs_2025", "natural_gas_europe_2026", "natural_gas_europe_2025"], ["pct", "natural_gas_europe_vs_2022", "natural_gas_europe_2026", "natural_gas_europe_2022"], ["mean", "liquefied_natural_gas_japan_2022", "liquefied_natural_gas_japan_2022"], ["mean", "liquefied_natural_gas_japan_2025", "liquefied_natural_gas_japan_2025"], ["mean", "liquefied_natural_gas_japan_2026", "liquefied_natural_gas_japan_2026"], ["pct", "liquefied_natural_gas_japan_vs_2025", "liquefied_natural_gas_japan_2026", "liquefied_natural_gas_japan_2025"], ["pct", "liquefied_natural_gas_japan_vs_2022", "liquefied_natural_gas_japan_2026", "liquefied_natural_gas_japan_2022"], ["mean", "coal_australian_2022", "coal_australian_2022"], ["mean", "coal_australian_2025", "coal_australian_2025"], ["mean", "coal_australian_2026", "coal_australian_2026"], ["pct", "coal_australian_vs_2025", "coal_australian_2026", "coal_australian_2025"], ["pct", "coal_australian_vs_2022", "coal_australian_2026", "coal_australian_2022"]]
EXPECTED = {"crude_oil_average_2022": 101.04444444444444, "crude_oil_average_2025": 69.19999999999999, "crude_oil_average_2026": 86.64444444444445, "crude_oil_average_vs_2025": 25.208734746307027, "crude_oil_average_vs_2022": -14.25115460743347, "natural_gas_us_2022": 6.668888888888889, "natural_gas_us_2025": 3.451111111111111, "natural_gas_us_2026": 3.5233333333333334, "natural_gas_us_vs_2025": 2.092723760463633, "natural_gas_us_vs_2022": -47.16761079640119, "natural_gas_europe_2022": 41.47555555555556, "natural_gas_europe_2025": 12.527777777777779, "natural_gas_europe_2026": 16.916666666666668, "natural_gas_europe_vs_2025": 35.033259423503324, "natural_gas_europe_vs_2022": -59.212923274753535, "liquefied_natural_gas_japan_2022": 17.68, "liquefied_natural_gas_japan_2025": 12.317777777777778, "liquefied_natural_gas_japan_2026": 13.102222222222222, "liquefied_natural_gas_japan_vs_2025": 6.368392567201875, "liquefied_natural_gas_japan_vs_2022": -25.89240824534942, "coal_australian_2022": 336.4111111111111, "coal_australian_2025": 108.1, "coal_australian_2026": 131.92222222222222, "coal_australian_vs_2025": 22.037208346181526, "coal_australian_vs_2022": -60.78541467120257}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q378.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
