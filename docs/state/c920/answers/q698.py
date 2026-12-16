"""Reprint the figures of question q698 of chain 920 from q698.csv alone.

How many power plants did Brazil switch on in 2026, and how many of them were solar?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q698.py [q698.csv]
"""
import csv, os, sys

SPEC = [["count", "n_all_2025", "all_2025"], ["count", "n_all_2026", "all_2026"], ["sum", "mw_all_2025", "all_2025"], ["sum", "mw_all_2026", "all_2026"], ["count", "n_solar_2025", "sol_2025"], ["count", "n_solar_2026", "sol_2026"], ["sum", "mw_solar_2025", "sol_2025"], ["sum", "mw_solar_2026", "sol_2026"]]
EXPECTED = {"n_all_2025": 209.0, "n_all_2026": 145.0, "mw_all_2025": 7354.26634, "mw_all_2026": 5074.8871, "n_solar_2025": 141.0, "n_solar_2026": 124.0, "mw_solar_2025": 2853.14086, "mw_solar_2026": 3529.5103}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q698.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
