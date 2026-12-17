"""Reprint the figures of question q642 of chain 920 from q642.csv alone.

In the coldest week of last winter, how much more natural gas did the country use than in an ordinary week of that winter?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q642.py [q642.csv]
"""
import csv, os, sys

SPEC = [["count", "winter_weeks", "win"], ["argmin", "largest_week", "win"], ["min", "largest_change_bcf", "win"], ["scale", "largest_withdrawal_bcf", "largest_change_bcf", -1], ["val", "consumption_mmcf_2025_01", "c2025"], ["val", "consumption_mmcf_2026_01", "c2026"], ["argmin", "record_week", "rec"], ["min", "record_change_bcf", "rec"], ["scale", "record_withdrawal_bcf", "record_change_bcf", -1]]
EXPECTED = {"winter_weeks": 13.0, "largest_week": "2026-01-30", "largest_change_bcf": -359.0, "largest_withdrawal_bcf": 359.0, "consumption_mmcf_2025_01": 3921586.0, "consumption_mmcf_2026_01": 3789096.0, "record_week": "2018-01-05", "record_change_bcf": -359.0, "record_withdrawal_bcf": 359.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q642.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
