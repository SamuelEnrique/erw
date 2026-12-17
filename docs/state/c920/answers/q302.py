"""Reprint the figures of question q302 of chain 920 from q302.csv alone.

On last winter's coldest days, how much less power did the sun give the lower 48 than in the week before, and what made up for it?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q302.py [q302.csv]
"""
import csv, os, sys

SPEC = [["sum", "coal_b_sum", "coal_b"], ["sum", "coal_c_sum", "coal_c"], ["scale", "coal_b_day", "coal_b_sum", 0.14285714285714285], ["scale", "coal_c_day", "coal_c_sum", 0.25], ["diff", "coal_chg_day", "coal_c_day", "coal_b_day"], ["pct", "coal_pct", "coal_c_day", "coal_b_day"], ["sum", "hydro_b_sum", "hydro_b"], ["sum", "hydro_c_sum", "hydro_c"], ["scale", "hydro_b_day", "hydro_b_sum", 0.14285714285714285], ["scale", "hydro_c_day", "hydro_c_sum", 0.25], ["diff", "hydro_chg_day", "hydro_c_day", "hydro_b_day"], ["pct", "hydro_pct", "hydro_c_day", "hydro_b_day"], ["sum", "natural_gas_b_sum", "natural_gas_b"], ["sum", "natural_gas_c_sum", "natural_gas_c"], ["scale", "natural_gas_b_day", "natural_gas_b_sum", 0.14285714285714285], ["scale", "natural_gas_c_day", "natural_gas_c_sum", 0.25], ["diff", "natural_gas_chg_day", "natural_gas_c_day", "natural_gas_b_day"], ["pct", "natural_gas_pct", "natural_gas_c_day", "natural_gas_b_day"], ["sum", "nuclear_b_sum", "nuclear_b"], ["sum", "nuclear_c_sum", "nuclear_c"], ["scale", "nuclear_b_day", "nuclear_b_sum", 0.14285714285714285], ["scale", "nuclear_c_day", "nuclear_c_sum", 0.25], ["diff", "nuclear_chg_day", "nuclear_c_day", "nuclear_b_day"], ["pct", "nuclear_pct", "nuclear_c_day", "nuclear_b_day"], ["sum", "other_b_sum", "other_b"], ["sum", "other_c_sum", "other_c"], ["scale", "other_b_day", "other_b_sum", 0.14285714285714285], ["scale", "other_c_day", "other_c_sum", 0.25], ["diff", "other_chg_day", "other_c_day", "other_b_day"], ["pct", "other_pct", "other_c_day", "other_b_day"], ["sum", "solar_b_sum", "solar_b"], ["sum", "solar_c_sum", "solar_c"], ["scale", "solar_b_day", "solar_b_sum", 0.14285714285714285], ["scale", "solar_c_day", "solar_c_sum", 0.25], ["diff", "solar_chg_day", "solar_c_day", "solar_b_day"], ["pct", "solar_pct", "solar_c_day", "solar_b_day"], ["sum", "storage_b_sum", "storage_b"], ["sum", "storage_c_sum", "storage_c"], ["scale", "storage_b_day", "storage_b_sum", 0.14285714285714285], ["scale", "storage_c_day", "storage_c_sum", 0.25], ["diff", "storage_chg_day", "storage_c_day", "storage_b_day"], ["pct", "storage_pct", "storage_c_day", "storage_b_day"], ["sum", "wind_b_sum", "wind_b"], ["sum", "wind_c_sum", "wind_c"], ["scale", "wind_b_day", "wind_b_sum", 0.14285714285714285], ["scale", "wind_c_day", "wind_c_sum", 0.25], ["diff", "wind_chg_day", "wind_c_day", "wind_b_day"], ["pct", "wind_pct", "wind_c_day", "wind_b_day"], ["mean", "hdd_cold", "hdd_c"], ["mean", "hdd_before", "hdd_b"]]
EXPECTED = {"coal_b_sum": 9912700.0, "coal_c_sum": 7152889.0, "coal_b_day": 1416100.0, "coal_c_day": 1788222.25, "coal_chg_day": 372122.25, "coal_pct": 26.277964126827193, "hydro_b_sum": 2191336.0, "hydro_c_sum": 1293721.0, "hydro_b_day": 313048.0, "hydro_c_day": 323430.25, "hydro_chg_day": 10382.25, "hydro_pct": 3.316504178272983, "natural_gas_b_sum": 24446487.0, "natural_gas_c_sum": 16719732.0, "natural_gas_b_day": 3492355.2857142854, "natural_gas_c_day": 4179933.0, "natural_gas_chg_day": 687577.7142857146, "natural_gas_pct": 19.688080336450795, "nuclear_b_sum": 12355136.0, "nuclear_c_sum": 7091609.0, "nuclear_b_day": 1765019.4285714284, "nuclear_c_day": 1772902.25, "nuclear_chg_day": 7882.821428571595, "nuclear_pct": 0.44661386163618033, "other_b_sum": 935733.0, "other_c_sum": 1639592.0, "other_b_day": 133676.14285714284, "other_c_day": 409898.0, "other_chg_day": 276221.85714285716, "other_pct": 206.63511920601286, "solar_b_sum": 2888905.0, "solar_c_sum": 1579924.0, "solar_b_day": 412700.71428571426, "solar_c_day": 394981.0, "solar_chg_day": -17719.71428571426, "solar_pct": -4.293599131850989, "storage_b_sum": -49156.0, "storage_c_sum": -1503.0, "storage_b_day": -7022.285714285714, "storage_c_day": -375.75, "storage_chg_day": 6646.535714285714, "storage_pct": -94.64917812678004, "wind_b_sum": 6464127.0, "wind_c_sum": 2835278.0, "wind_b_day": 923446.7142857142, "wind_c_day": 708819.5, "wind_chg_day": -214627.2142857142, "wind_pct": -23.241970648163313, "hdd_cold": 40.5, "hdd_before": 31.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q302.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
