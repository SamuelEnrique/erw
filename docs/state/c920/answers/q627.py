"""Reprint the figures of question q627 of chain 920 from q627.csv alone.

At what hour of the day does California throw away the most solar power?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q627.py [q627.csv]
"""
import csv, os, sys

SPEC = [["sum", "solar_mwh_2026", "t26"], ["count", "months_2026", "t26"], ["sum", "solar_mwh_2025", "t25"], ["sum", "solar_mwh_2025_jan_nov", "t25p"], ["pct", "pct_2026_on_2025_jan_nov", "solar_mwh_2026", "solar_mwh_2025_jan_nov"], ["sum", "h2026_all", "h2026"], ["sum", "h1415", "h1415"], ["share", "h14_h15_share_pct_2026", "h1415", "h2026_all"]]
EXPECTED = {"solar_mwh_2026": 5137254.8, "months_2026": 11.0, "solar_mwh_2025": 3482322.8, "solar_mwh_2025_jan_nov": 3458397.6, "pct_2026_on_2025_jan_nov": 48.54436632734187, "h2026_all": 5137254.6, "h1415": 1247209.3, "h14_h15_share_pct_2026": 24.27773970945493}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q627.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
