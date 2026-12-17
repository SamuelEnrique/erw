"""Reprint the figures of question q547 of chain 920 from q547.csv alone.

How much of Italy's electricity comes from the sun, against five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q547.py [q547.csv]
"""
import csv, os, sys

SPEC = [["sum", "_solar_mw_2026", "solar_2026"], ["scale", "solar_mwh_jja_2026", "_solar_mw_2026", 0.25], ["sum", "_load_mw_2026", "load_2026"], ["scale", "load_mwh_jja_2026", "_load_mw_2026", 0.25], ["share", "solar_share_pct_jja_2026", "solar_mwh_jja_2026", "load_mwh_jja_2026"], ["sum", "_solar_mw_2021", "solar_2021"], ["scale", "solar_mwh_jja_2021", "_solar_mw_2021", 1.0], ["sum", "_load_mw_2021", "load_2021"], ["scale", "load_mwh_jja_2021", "_load_mw_2021", 1.0], ["share", "solar_share_pct_jja_2021", "solar_mwh_jja_2021", "load_mwh_jja_2021"]]
EXPECTED = {"_solar_mw_2026": 55296561.0, "solar_mwh_jja_2026": 13824140.25, "_load_mw_2026": 314049332.0, "load_mwh_jja_2026": 78512333.0, "solar_share_pct_jja_2026": 17.60760344492629, "_solar_mw_2021": 7185128.0, "solar_mwh_jja_2021": 7185128.0, "_load_mw_2021": 76512019.0, "load_mwh_jja_2021": 76512019.0, "solar_share_pct_jja_2021": 9.390848776321011}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q547.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
