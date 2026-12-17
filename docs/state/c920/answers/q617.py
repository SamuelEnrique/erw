"""Reprint the figures of question q617 of chain 920 from q617.csv alone.

How fast is Oman's electricity use growing?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q617.py [q617.csv]
"""
import csv, os, sys

SPEC = [["val", "total_production_2023", "total_production_2023"], ["val", "total_production_2025", "total_production_2025"], ["val", "total_distribution_2023", "total_distribution_2023"], ["val", "total_distribution_2025", "total_distribution_2025"], ["val", "total_connections_2023", "total_connections_2023"], ["val", "total_connections_2025", "total_connections_2025"], ["pct", "production_pct_2025_on_2023", "total_production_2025", "total_production_2023"], ["pct", "distribution_pct_2025_on_2023", "total_distribution_2025", "total_distribution_2023"], ["pct", "connections_pct_2025_on_2023", "total_connections_2025", "total_connections_2023"], ["val", "production_mwh_2025", "total_production_2025"], ["val", "solar_mwh_2023", "solar_production_by_source_2023"], ["val", "solar_mwh_2025", "solar_production_by_source_2025"], ["val", "gas_mwh_2025", "gas_production_by_source_2025"], ["val", "bysource_mwh_2025", "total_production_by_source_2025"], ["share", "gas_share_pct_2025", "gas_mwh_2025", "bysource_mwh_2025"]]
EXPECTED = {"total_production_2023": 44965600.0, "total_production_2025": 50973500.0, "total_distribution_2023": 39296000.0, "total_distribution_2025": 45033100.0, "total_connections_2023": 1449400.0, "total_connections_2025": 1544000.0, "production_pct_2025_on_2023": 13.361102709626916, "distribution_pct_2025_on_2023": 14.599704804560254, "connections_pct_2025_on_2023": 6.526838691872494, "production_mwh_2025": 50973500.0, "solar_mwh_2023": 2100000.0, "solar_mwh_2025": 4400000.0, "gas_mwh_2025": 44500000.0, "bysource_mwh_2025": 50900000.0, "gas_share_pct_2025": 87.42632612966601}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q617.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
