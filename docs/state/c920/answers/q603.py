"""Reprint the figures of question q603 of chain 920 from q603.csv alone.

Which American grid came closest to the limit of its capacity at its peak this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q603.py [q603.csv]
"""
import csv, os, sys

SPEC = [["val", "peak_to_capacity_caiso", "ptc_caiso"], ["val", "peak_to_capacity_ercot", "ptc_ercot"], ["val", "peak_to_capacity_isone", "ptc_isone"], ["val", "peak_to_capacity_miso", "ptc_miso"], ["val", "peak_to_capacity_nyiso", "ptc_nyiso"], ["val", "peak_to_capacity_pjm", "ptc_pjm"], ["val", "peak_to_capacity_spp", "ptc_spp"], ["argmax", "highest_grid", "ptc"], ["argmin", "lowest_grid", "ptc"], ["val", "peak_mw_pjm", "pjm_peak_demand_mw"], ["val", "capacity_mw_pjm", "pjm_capacity_mw"], ["val", "capacity_over_peak_pct_caiso", "caiso_cop"]]
EXPECTED = {"peak_to_capacity_caiso": 0.4857, "peak_to_capacity_ercot": 0.5076, "peak_to_capacity_isone": 0.7316, "peak_to_capacity_miso": 0.6157, "peak_to_capacity_nyiso": 0.7446, "peak_to_capacity_pjm": 0.7621, "peak_to_capacity_spp": 0.5614, "highest_grid": "pjm", "lowest_grid": "caiso", "peak_mw_pjm": 160560.0, "capacity_mw_pjm": 210667.4, "capacity_over_peak_pct_caiso": 105.89}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q603.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
