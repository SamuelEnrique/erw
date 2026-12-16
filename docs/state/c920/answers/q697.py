"""Reprint the figures of question q697 of chain 920 from q697.csv alone.

Which Canadian province sells the most electricity to the US?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q697.py [q697.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_AB", "p_AB"], ["sum", "mwh_BC", "p_BC"], ["sum", "mwh_MB", "p_MB"], ["sum", "mwh_NB", "p_NB"], ["sum", "mwh_NL", "p_NL"], ["sum", "mwh_NU", "p_NU"], ["sum", "mwh_ON", "p_ON"], ["sum", "mwh_QC", "p_QC"], ["sum", "mwh_SK", "p_SK"], ["sum", "provinces_sum_mwh", "pall"], ["sum", "canada_monthly_2025_mwh", "ca"], ["count", "canada_months_2025", "ca"]]
EXPECTED = {"mwh_AB": 982949.016, "mwh_BC": 6616770.0435, "mwh_MB": 3456569.238, "mwh_NB": 2130206.38, "mwh_NL": 919815.5599999999, "mwh_NU": 2100.0, "mwh_ON": 12477948.2435, "mwh_QC": 4192156.136, "mwh_SK": 861246.5, "provinces_sum_mwh": 31639761.117, "canada_monthly_2025_mwh": 31639761.117, "canada_months_2025": 12.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q697.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
