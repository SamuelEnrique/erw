"""Reprint the figures of question q602 of chain 920 from q602.csv alone.

How much of Britain's power plant capacity can its grid count on at the winter peak?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q602.py [q602.csv]
"""
import csv, os, sys

SPEC = [["val", "derated_all_mw_2010", "all_2010"], ["val", "derated_all_mw_2015", "all_2015"], ["val", "derated_all_mw_2025", "all_2025"], ["argmax", "derated_all_max_year", "all_y"], ["max", "derated_all_max_mw", "all_y"], ["val", "derated_renewables_mw_2025", "ren"], ["val", "derated_fossil_mw_2025", "fos"], ["val", "derated_mpp_mw_2025", "mpp"], ["val", "uk_max_load_mw_2025", "maxload"], ["ratio", "derated_all_over_max_load_2025", "derated_all_mw_2025", "uk_max_load_mw_2025"], ["val", "max_demand_share_pct_2025", "share_2025"], ["argmax", "max_demand_share_max_year", "share_y"], ["count", "max_demand_share_years", "share_y"]]
EXPECTED = {"derated_all_mw_2010": 90393.3079, "derated_all_mw_2015": 79539.6466, "derated_all_mw_2025": 74509.6045, "derated_all_max_year": "2010", "derated_all_max_mw": 90393.3079, "derated_renewables_mw_2025": 27729.8133, "derated_fossil_mw_2025": 38152.7912, "derated_mpp_mw_2025": 61931.2117, "uk_max_load_mw_2025": 51538.393, "derated_all_over_max_load_2025": 1.4457106666092598, "max_demand_share_pct_2025": 83.2188, "max_demand_share_max_year": "2002", "max_demand_share_years": 30.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q602.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
