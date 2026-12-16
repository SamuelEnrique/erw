"""Reprint the figures of question q467 of chain 920 from q467.csv alone.

And the grid of the central plains (the Southwest Power Pool)?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q467.py [q467.csv]
"""
import csv, os, sys

SPEC = [["mean", "regdn_2025", "regdn_2025"], ["count", "regdn_hours_2025", "regdn_2025"], ["mean", "regdn_2026", "regdn_2026"], ["count", "regdn_hours_2026", "regdn_2026"], ["mean", "regup_2025", "regup_2025"], ["count", "regup_hours_2025", "regup_2025"], ["mean", "regup_2026", "regup_2026"], ["count", "regup_hours_2026", "regup_2026"], ["mean", "spin_2025", "spin_2025"], ["count", "spin_hours_2025", "spin_2025"], ["mean", "spin_2026", "spin_2026"], ["count", "spin_hours_2026", "spin_2026"], ["mean", "supp_2025", "supp_2025"], ["count", "supp_hours_2025", "supp_2025"], ["mean", "supp_2026", "supp_2026"], ["count", "supp_hours_2026", "supp_2026"], ["pct", "regup_change", "regup_2026", "regup_2025"], ["pct", "spin_change", "spin_2026", "spin_2025"]]
EXPECTED = {"regdn_2025": 3.984170138888889, "regdn_hours_2025": 6624.0, "regdn_2026": 3.2883717995169084, "regdn_hours_2026": 6624.0, "regup_2025": 14.16925175120773, "regup_hours_2025": 6624.0, "regup_2026": 14.179828094806762, "regup_hours_2026": 6624.0, "spin_2025": 6.481757336956522, "spin_hours_2025": 6624.0, "spin_2026": 5.3571251509661835, "spin_hours_2026": 6624.0, "supp_2025": 0.9854141002415459, "supp_hours_2025": 6624.0, "supp_2026": 1.443891470410628, "supp_hours_2026": 6624.0, "regup_change": 0.07464292246859294, "spin_change": -17.35072955567332}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q467.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
