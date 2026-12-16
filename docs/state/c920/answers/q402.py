"""Reprint the figures of question q402 of chain 920 from q402.csv alone.

How does Alaska make its electricity in the darkest month of the year, against midsummer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q402.py [q402.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_total_06", "all06"], ["sum", "mwh_natural_gas_06", "natural_gas06"], ["share", "share_natural_gas_06", "mwh_natural_gas_06", "mwh_total_06"], ["sum", "mwh_hydro_06", "hydro06"], ["share", "share_hydro_06", "mwh_hydro_06", "mwh_total_06"], ["sum", "mwh_oil_06", "oil06"], ["share", "share_oil_06", "mwh_oil_06", "mwh_total_06"], ["sum", "mwh_coal_06", "coal06"], ["share", "share_coal_06", "mwh_coal_06", "mwh_total_06"], ["sum", "mwh_wind_06", "wind06"], ["share", "share_wind_06", "mwh_wind_06", "mwh_total_06"], ["sum", "mwh_total_12", "all12"], ["sum", "mwh_natural_gas_12", "natural_gas12"], ["share", "share_natural_gas_12", "mwh_natural_gas_12", "mwh_total_12"], ["sum", "mwh_hydro_12", "hydro12"], ["share", "share_hydro_12", "mwh_hydro_12", "mwh_total_12"], ["sum", "mwh_oil_12", "oil12"], ["share", "share_oil_12", "mwh_oil_12", "mwh_total_12"], ["sum", "mwh_coal_12", "coal12"], ["share", "share_coal_12", "mwh_coal_12", "mwh_total_12"], ["sum", "mwh_wind_12", "wind12"], ["share", "share_wind_12", "mwh_wind_12", "mwh_total_12"], ["pct", "december_over_june", "mwh_total_12", "mwh_total_06"]]
EXPECTED = {"mwh_total_06": 432641.122, "mwh_natural_gas_06": 149537.419, "share_natural_gas_06": 34.56384781657441, "mwh_hydro_06": 159996.767, "share_hydro_06": 36.98140534130734, "mwh_oil_06": 56630.783, "share_oil_06": 13.089551621493808, "mwh_coal_06": 53126.123, "share_coal_06": 12.279489927913048, "mwh_wind_06": 10889.381, "share_wind_06": 2.51695468744647, "mwh_total_12": 557744.742, "mwh_natural_gas_12": 224084.185, "share_natural_gas_12": 40.17683505118548, "mwh_hydro_12": 169725.452, "share_hydro_12": 30.430668228513753, "mwh_oil_12": 84235.30099999999, "share_oil_12": 15.102840897781157, "mwh_coal_12": 61916.165, "share_coal_12": 11.10116516347186, "mwh_wind_12": 14880.101999999999, "share_wind_12": 2.667905383857478, "december_over_june": 28.91625729465448}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q402.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
