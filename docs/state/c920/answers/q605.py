"""Reprint the figures of question q605 of chain 920 from q605.csv alone.

How much new generating capacity does Texas's grid expect to add by 2030, and of what kind?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q605.py [q605.csv]
"""
import csv, os, sys

SPEC = [["sum", "planned_mw_diesel", "p_diesel"], ["sum", "planned_mw_gas", "p_gas"], ["sum", "planned_mw_solar", "p_solar"], ["sum", "planned_mw_storage", "p_storage"], ["sum", "planned_mw_wind", "p_wind"], ["sum", "planned_mw_total", "p_all"], ["count", "planned_units", "p_all"], ["share", "storage_share_pct", "planned_mw_storage", "planned_mw_total"], ["sum", "operating_mw_total", "o_all"], ["sum", "operating_mw_gas", "o_gas"], ["sum", "operating_mw_storage", "o_storage"]]
EXPECTED = {"planned_mw_diesel": 19.9, "planned_mw_gas": 3395.99, "planned_mw_solar": 29441.27, "planned_mw_storage": 22965.85, "planned_mw_wind": 4792.98, "planned_mw_total": 60615.99, "planned_units": 313.0, "storage_share_pct": 37.88744521041395, "operating_mw_total": 171187.99, "operating_mw_gas": 57828.28, "operating_mw_storage": 15592.57}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q605.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
