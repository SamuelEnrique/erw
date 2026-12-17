"""Reprint the figures of question q444 of chain 920 from q444.csv alone.

Did the country's coal power plants run harder this year than last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q444.py [q444.csv]
"""
import csv, os, sys

SPEC = [["mean", "cfr_coal_2023", "cf_coal_2023"], ["scale", "cf_coal_2023", "cfr_coal_2023", 100], ["count", "months_coal_2023", "cf_coal_2023"], ["mean", "cfr_coal_2024", "cf_coal_2024"], ["scale", "cf_coal_2024", "cfr_coal_2024", 100], ["count", "months_coal_2024", "cf_coal_2024"], ["mean", "cfr_coal_2025", "cf_coal_2025"], ["scale", "cf_coal_2025", "cfr_coal_2025", 100], ["count", "months_coal_2025", "cf_coal_2025"], ["mean", "cfr_natural_gas_2023", "cf_natural_gas_2023"], ["scale", "cf_natural_gas_2023", "cfr_natural_gas_2023", 100], ["count", "months_natural_gas_2023", "cf_natural_gas_2023"], ["mean", "cfr_natural_gas_2024", "cf_natural_gas_2024"], ["scale", "cf_natural_gas_2024", "cfr_natural_gas_2024", 100], ["count", "months_natural_gas_2024", "cf_natural_gas_2024"], ["mean", "cfr_natural_gas_2025", "cf_natural_gas_2025"], ["scale", "cf_natural_gas_2025", "cfr_natural_gas_2025", 100], ["count", "months_natural_gas_2025", "cf_natural_gas_2025"], ["max", "coal_max_r_2025", "cf_coal_2025"], ["scale", "coal_max_month_2025", "coal_max_r_2025", 100], ["argmax", "coal_max_month_label", "cf_coal_2025"]]
EXPECTED = {"cfr_coal_2023": 0.42425, "cf_coal_2023": 42.425000000000004, "months_coal_2023": 12.0, "cfr_coal_2024": 0.42566666666666664, "cf_coal_2024": 42.56666666666666, "months_coal_2024": 12.0, "cfr_coal_2025": 0.4876666666666667, "cf_coal_2025": 48.766666666666666, "months_coal_2025": 12.0, "cfr_natural_gas_2023": 0.5963333333333333, "cf_natural_gas_2023": 59.633333333333326, "months_natural_gas_2023": 12.0, "cfr_natural_gas_2024": 0.605, "cf_natural_gas_2024": 60.5, "months_natural_gas_2024": 12.0, "cfr_natural_gas_2025": 0.5866666666666667, "cf_natural_gas_2025": 58.666666666666664, "months_natural_gas_2025": 12.0, "coal_max_r_2025": 0.628, "coal_max_month_2025": 62.8, "coal_max_month_label": "Coal, 2025-01"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q444.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
