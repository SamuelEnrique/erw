"""Reprint the figures of question q609 of chain 920 from q609.csv alone.

How much crude oil did America's refineries run in 2026, against 2019?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q609.py [q609.csv]
"""
import csv, os, sys

SPEC = [["count", "months_2026", "m2026"], ["argmax", "max_month", "d_all"], ["max", "max_kbd", "d_all"], ["val", "kbd_2026_07", "d_2026_07"], ["sum", "kbbl_jan_jul_2019", "jj_2019"], ["scale", "kbd_jan_jul_2019", "kbbl_jan_jul_2019", 0.0047169811320754715], ["sum", "kbbl_jan_jul_2025", "jj_2025"], ["scale", "kbd_jan_jul_2025", "kbbl_jan_jul_2025", 0.0047169811320754715], ["sum", "kbbl_jan_jul_2026", "jj_2026"], ["scale", "kbd_jan_jul_2026", "kbbl_jan_jul_2026", 0.0047169811320754715], ["pct", "pct_2026_on_2019", "kbd_jan_jul_2026", "kbd_jan_jul_2019"], ["pct", "pct_2026_on_2025", "kbd_jan_jul_2026", "kbd_jan_jul_2025"]]
EXPECTED = {"months_2026": 7.0, "max_month": "2018-06", "max_kbd": 17666.0, "kbd_2026_07": 17230.0, "kbbl_jan_jul_2019": 3515972.0, "kbd_jan_jul_2019": 16584.77358490566, "kbbl_jan_jul_2025": 3449511.0, "kbd_jan_jul_2025": 16271.278301886792, "kbbl_jan_jul_2026": 3514968.0, "kbd_jan_jul_2026": 16580.037735849055, "pct_2026_on_2019": -0.028555403740415652, "pct_2026_on_2025": 1.8975733082167157}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q609.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
