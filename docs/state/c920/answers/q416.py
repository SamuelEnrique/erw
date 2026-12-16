"""Reprint the figures of question q416 of chain 920 from q416.csv alone.

Do the country's power and gas utilities make more in winter or in summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q416.py [q416.csv]
"""
import csv, os, sys

SPEC = [["val", "i_utilities_2025", "utilities2025"], ["val", "i_utilities_2026", "utilities2026"], ["pct", "change_utilities", "i_utilities_2026", "i_utilities_2025"], ["val", "i_all_industry_2025", "all_industry2025"], ["val", "i_all_industry_2026", "all_industry2026"], ["pct", "change_all_industry", "i_all_industry_2026", "i_all_industry_2025"], ["val", "i_electric_2025", "electric2025"], ["val", "i_electric_2026", "electric2026"], ["pct", "change_electric", "i_electric_2026", "i_electric_2025"], ["val", "i_gas_2025", "gas2025"], ["val", "i_gas_2026", "gas2026"], ["pct", "change_gas", "i_gas_2026", "i_gas_2025"]]
EXPECTED = {"i_utilities_2025": 107.8237, "i_utilities_2026": 117.2504, "change_utilities": 8.742697570200232, "i_all_industry_2025": 101.668, "i_all_industry_2026": 103.9506, "change_all_industry": 2.2451508832670886, "i_electric_2025": 107.1935, "i_electric_2026": 117.451, "change_electric": 9.569143651434086, "i_gas_2025": 111.382, "i_gas_2026": 114.8076, "change_gas": 3.0755418290208336}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q416.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
