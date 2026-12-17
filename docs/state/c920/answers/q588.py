"""Reprint the figures of question q588 of chain 920 from q588.csv alone.

How much of the Faroe Islands' electricity comes from wind and water, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q588.py [q588.csv]
"""
import csv, os, sys

SPEC = [["val", "total_mwh_2025", "total_2025"], ["val", "wind_mwh_2025", "wind_2025"], ["val", "hydro_mwh_2025", "hydro_2025"], ["val", "thermal_mwh_2025", "thermal_2025"], ["share", "wind_share_pct_2025", "wind_mwh_2025", "total_mwh_2025"], ["share", "hydro_share_pct_2025", "hydro_mwh_2025", "total_mwh_2025"], ["share", "thermal_share_pct_2025", "thermal_mwh_2025", "total_mwh_2025"], ["val", "total_mwh_2015", "total_2015"], ["val", "wind_mwh_2015", "wind_2015"], ["val", "hydro_mwh_2015", "hydro_2015"], ["val", "thermal_mwh_2015", "thermal_2015"], ["share", "wind_share_pct_2015", "wind_mwh_2015", "total_mwh_2015"], ["share", "hydro_share_pct_2015", "hydro_mwh_2015", "total_mwh_2015"], ["share", "thermal_share_pct_2015", "thermal_mwh_2015", "total_mwh_2015"]]
EXPECTED = {"total_mwh_2025": 506249.0, "wind_mwh_2025": 147523.0, "hydro_mwh_2025": 102421.0, "thermal_mwh_2025": 250245.0, "wind_share_pct_2025": 29.1404032403027, "hydro_share_pct_2025": 20.23134860513305, "thermal_share_pct_2025": 49.431208753004945, "total_mwh_2015": 314409.0, "wind_mwh_2015": 55789.0, "hydro_mwh_2015": 133081.0, "thermal_mwh_2015": 125539.0, "wind_share_pct_2015": 17.744084933955452, "hydro_share_pct_2015": 42.32735068016501, "thermal_share_pct_2015": 39.92856438587954}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q588.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
