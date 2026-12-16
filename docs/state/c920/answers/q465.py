"""Reprint the figures of question q465 of chain 920 from q465.csv alone.

How much electricity did the country's grid batteries give back this year, against last year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q465.py [q465.csv]
"""
import csv, os, sys

SPEC = [["count", "us48_hours_2025", "us48_2025"], ["sum", "us48_dis_2025", "us48_dis_2025"], ["sum", "us48_chg_2025", "us48_chg_2025"], ["count", "us48_negative_hours_2025", "us48_chg_2025"], ["count", "us48_hours_2026", "us48_2026"], ["sum", "us48_dis_2026", "us48_dis_2026"], ["sum", "us48_chg_2026", "us48_chg_2026"], ["count", "us48_negative_hours_2026", "us48_chg_2026"], ["count", "erco_hours_2025", "erco_2025"], ["sum", "erco_dis_2025", "erco_dis_2025"], ["count", "erco_hours_2026", "erco_2026"], ["sum", "erco_dis_2026", "erco_dis_2026"], ["sum", "erco_chg_2026", "erco_chg_2026"], ["count", "erco_negative_hours_2026", "erco_chg_2026"]]
EXPECTED = {"us48_hours_2025": 8328.0, "us48_dis_2025": 8615687.0, "us48_chg_2025": -1316611.0, "us48_negative_hours_2025": 2925.0, "us48_hours_2026": 8328.0, "us48_dis_2026": 14971669.0, "us48_chg_2026": -11060003.0, "us48_negative_hours_2026": 4197.0, "erco_hours_2025": 8280.0, "erco_dis_2025": 5181403.0, "erco_hours_2026": 8328.0, "erco_dis_2026": 7448334.0, "erco_chg_2026": -9437314.0, "erco_negative_hours_2026": 5333.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q465.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
