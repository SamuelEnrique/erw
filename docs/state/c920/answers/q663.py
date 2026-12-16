"""Reprint the figures of question q663 of chain 920 from q663.csv alone.

How tight was California's grid on its tightest day of 2026, against 2022?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q663.py [q663.csv]
"""
import csv, os, sys

SPEC = [["max", "peak_mw_2022", "p2022"], ["argmax", "peak_day_2022", "p2022"], ["max", "peak_mw_2023", "p2023"], ["argmax", "peak_day_2023", "p2023"], ["max", "peak_mw_2024", "p2024"], ["argmax", "peak_day_2024", "p2024"], ["max", "peak_mw_2025", "p2025"], ["argmax", "peak_day_2025", "p2025"], ["max", "peak_mw_2026", "p2026"], ["argmax", "peak_day_2026", "p2026"], ["sum", "eea_alerts_2022", "eea2022"], ["sum", "eea3_2022", "eeathree2022"], ["sum", "eea_alerts_2023", "eea2023"]]
EXPECTED = {"peak_mw_2022": 51104.0, "peak_day_2022": "2022-09-06", "peak_mw_2023": 44007.0, "peak_day_2023": "2023-08-16", "peak_mw_2024": 47571.0, "peak_day_2024": "2024-09-05", "peak_mw_2025": 43860.0, "peak_day_2025": "2025-08-21", "peak_mw_2026": 49959.0, "peak_day_2026": "2026-09-09", "eea_alerts_2022": 11.0, "eea3_2022": 1.0, "eea_alerts_2023": 1.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q663.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
