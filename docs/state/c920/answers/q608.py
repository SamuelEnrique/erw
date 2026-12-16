"""Reprint the figures of question q608 of chain 920 from q608.csv alone.

How much of the electricity American utilities handle is lost on the way to their customers?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q608.py [q608.csv]
"""
import csv, os, sys

SPEC = [["sum", "losses_mwh_2015", "energy_losses_2015"], ["count", "utilities_with_losses_2015", "energy_losses_2015"], ["sum", "retail_mwh_2015", "retail_sales_2015"], ["sum", "disp_mwh_2015", "total_disposition_2015"], ["share", "losses_of_disposition_pct_2015", "losses_mwh_2015", "disp_mwh_2015"], ["sum", "rep_losses_2015", "rep_energy_losses_2015"], ["sum", "rep_retail_2015", "rep_retail_sales_2015"], ["sum", "losses_mwh_2025", "energy_losses_2025"], ["count", "utilities_with_losses_2025", "energy_losses_2025"], ["sum", "retail_mwh_2025", "retail_sales_2025"], ["sum", "disp_mwh_2025", "total_disposition_2025"], ["share", "losses_of_disposition_pct_2025", "losses_mwh_2025", "disp_mwh_2025"], ["sum", "rep_losses_2025", "rep_energy_losses_2025"], ["sum", "rep_retail_2025", "rep_retail_sales_2025"]]
EXPECTED = {"losses_mwh_2015": 190442688.0, "utilities_with_losses_2015": 1931.0, "retail_mwh_2015": 3717621159.0, "disp_mwh_2015": 7357934605.0, "losses_of_disposition_pct_2015": 2.58826285124343, "rep_losses_2015": 190442688.0, "rep_retail_2015": 3127161053.0, "losses_mwh_2025": 192321238.0, "utilities_with_losses_2025": 1349.0, "retail_mwh_2025": 3931687560.0, "disp_mwh_2025": 7119096999.0, "losses_of_disposition_pct_2025": 2.7014836014597754, "rep_losses_2025": 192321238.0, "rep_retail_2025": 3190458463.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q608.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
