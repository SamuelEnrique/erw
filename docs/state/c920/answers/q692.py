"""Reprint the figures of question q692 of chain 920 from q692.csv alone.

How much reserve power did the central plains' grid buy in 2026, against 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q692.py [q692.csv]
"""
import csv, os, sys

SPEC = [["val", "rampdn_2025", "rampdn_2025"], ["val", "rampdn_2026", "rampdn_2026"], ["val", "rampup_2025", "rampup_2025"], ["val", "rampup_2026", "rampup_2026"], ["val", "regdn_2025", "regdn_2025"], ["val", "regdn_2026", "regdn_2026"], ["val", "regup_2025", "regup_2025"], ["val", "regup_2026", "regup_2026"], ["val", "spin_2025", "spin_2025"], ["val", "spin_2026", "spin_2026"], ["val", "supp_2025", "supp_2025"], ["val", "supp_2026", "supp_2026"], ["val", "uncup_2025", "uncup_2025"], ["val", "uncup_2026", "uncup_2026"], ["sum", "total_2025", "all_2025"], ["sum", "total_2026", "all_2026"], ["pct", "total_pct", "total_2026", "total_2025"]]
EXPECTED = {"rampdn_2025": 3656604.0, "rampdn_2026": 3999733.0, "rampup_2025": 3821056.0, "rampup_2026": 4161959.0, "regdn_2025": 2914020.0, "regdn_2026": 3123782.0, "regup_2025": 3289896.0, "regup_2026": 3224945.0, "spin_2025": 4428455.0, "spin_2026": 4519293.0, "supp_2025": 4706668.0, "supp_2026": 4640988.0, "uncup_2025": 5425772.0, "uncup_2026": 6179549.0, "total_2025": 28242471.0, "total_2026": 29850249.0, "total_pct": 5.692766755430156}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q692.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
