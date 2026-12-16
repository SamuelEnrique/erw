"""Reprint the figures of question q613 of chain 920 from q613.csv alone.

How much of Serbia's electricity comes from coal, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q613.py [q613.csv]
"""
import csv, os, sys

SPEC = [["val", "gross_mwh_2024", "tot"], ["val", "thermal_mwh", "th"], ["sum", "thermal_chp_mwh", "thchp"], ["val", "hydro_mwh", "hy"], ["share", "thermal_share_pct_2024", "thermal_mwh", "gross_mwh_2024"], ["share", "thermal_chp_share_pct_2024", "thermal_chp_mwh", "gross_mwh_2024"], ["share", "hydro_share_pct_2024", "hydro_mwh", "gross_mwh_2024"], ["val", "imports_mwh_2024", "imp"], ["val", "exports_mwh_2024", "exp"]]
EXPECTED = {"gross_mwh_2024": 37488627.0, "thermal_mwh": 23219626.0, "thermal_chp_mwh": 24827568.0, "hydro_mwh": 10511634.0, "thermal_share_pct_2024": 61.93778715875617, "thermal_chp_share_pct_2024": 66.22693330433253, "hydro_share_pct_2024": 28.039527827999677, "imports_mwh_2024": 6936172.0, "exports_mwh_2024": 6416312.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q613.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
