"""Reprint the figures of question q618 of chain 920 from q618.csv alone.

How much of Mauritius's electricity comes from sugar cane?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q618.py [q618.csv]
"""
import csv, os, sys

SPEC = [["val", "generation_bagasse_2022", "generation_bagasse_2022"], ["val", "generation_bagasse_2025", "generation_bagasse_2025"], ["val", "generation_total_2022", "generation_total_2022"], ["val", "generation_total_2025", "generation_total_2025"], ["val", "generation_coal_2025", "generation_coal_2025"], ["val", "generation_fuel_oil_diesel_2025", "generation_fuel_oil_diesel_2025"], ["share", "bagasse_share_pct_2022", "generation_bagasse_2022", "generation_total_2022"], ["share", "bagasse_share_pct_2025", "generation_bagasse_2025", "generation_total_2025"], ["val", "bagasse_mwh_2025", "generation_bagasse_2025"], ["val", "renewable_share_pct_2025", "renewable_share_2025"], ["share", "coal_share_pct_2025", "generation_coal_2025", "generation_total_2025"], ["share", "oil_share_pct_2025", "generation_fuel_oil_diesel_2025", "generation_total_2025"]]
EXPECTED = {"generation_bagasse_2022": 282951.597, "generation_bagasse_2025": 295021.703, "generation_total_2022": 3119225.643, "generation_total_2025": 3551556.36, "generation_coal_2025": 1116796.864, "generation_fuel_oil_diesel_2025": 1760523.173, "bagasse_share_pct_2022": 9.07121283883341, "bagasse_share_pct_2025": 8.306828699742216, "bagasse_mwh_2025": 295021.703, "renewable_share_pct_2025": 17.8, "coal_share_pct_2025": 31.445280626209748, "oil_share_pct_2025": 49.57046980383552}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q618.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
