"""Reprint the figures of question q278 of chain 920 from q278.csv alone.

How many power plants 50 years old or more closed in 2026, and what did they burn?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q278.py [q278.csv]
"""
import csv, os, sys

SPEC = [["count", "units_old", "ret_old"], ["sum", "mw_old", "ret_old"], ["count", "units_all", "ret_all"], ["sum", "mw_all", "ret_all"], ["share", "old_share_mw", "mw_old", "mw_all"], ["count", "units_run_old", "run_old"], ["sum", "mw_run_old", "run_old"], ["count", "units_biomass", "ret_old_biomass"], ["sum", "mw_biomass", "ret_old_biomass"], ["count", "units_hydro", "ret_old_hydro"], ["sum", "mw_hydro", "ret_old_hydro"], ["count", "units_natural_gas", "ret_old_natural_gas"], ["sum", "mw_natural_gas", "ret_old_natural_gas"], ["count", "units_other", "ret_old_other"], ["sum", "mw_other", "ret_old_other"], ["count", "units_petroleum", "ret_old_petroleum"], ["sum", "mw_petroleum", "ret_old_petroleum"]]
EXPECTED = {"units_old": 12.0, "mw_old": 1351.6, "units_all": 56.0, "mw_all": 2233.8, "old_share_mw": 60.50675978153818, "units_run_old": 4611.0, "mw_run_old": 276887.5, "units_biomass": 1.0, "mw_biomass": 5.0, "units_hydro": 2.0, "mw_hydro": 5.0, "units_natural_gas": 7.0, "mw_natural_gas": 1339.6, "units_other": 1.0, "mw_other": 1.0, "units_petroleum": 1.0, "mw_petroleum": 1.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q278.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
