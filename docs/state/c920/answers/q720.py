"""Reprint the figures of question q720 of chain 920 from q720.csv alone.

How much of Canada's electricity is lost on the way to its users, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q720.py [q720.csv]
"""
import csv, os, sys

SPEC = [["val", "available_mwh_2015", "total_electricity_available_for_use_within_specific_geographic_border_2015"], ["val", "unallocated_mwh_2015", "unallocated_electricity_2015"], ["share", "unallocated_pct_2015", "unallocated_mwh_2015", "available_mwh_2015"], ["val", "sales_mwh_2015", "total_sales_of_electricity_to_ultimate_customers_2015"], ["val", "used_by_producers_mwh_2015", "electricity_used_by_producers_2015"], ["val", "available_mwh_2025", "total_electricity_available_for_use_within_specific_geographic_border_2025"], ["val", "unallocated_mwh_2025", "unallocated_electricity_2025"], ["share", "unallocated_pct_2025", "unallocated_mwh_2025", "available_mwh_2025"], ["val", "sales_mwh_2025", "total_sales_of_electricity_to_ultimate_customers_2025"], ["val", "used_by_producers_mwh_2025", "electricity_used_by_producers_2025"]]
EXPECTED = {"available_mwh_2015": 574388760.0, "unallocated_mwh_2015": 15156838.0, "unallocated_pct_2015": 2.6387769147850317, "sales_mwh_2015": 488979196.0, "used_by_producers_mwh_2015": 70252726.0, "available_mwh_2025": 633063861.0, "unallocated_mwh_2025": 56131542.0, "unallocated_pct_2025": 8.866647657210052, "sales_mwh_2025": 516285690.0, "used_by_producers_mwh_2025": 60646629.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q720.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
