"""Reprint the figures of question q561 of chain 920 from q561.csv alone.

How much solar and wind power did California's grid turn away in 2026, against five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q561.py [q561.csv]
"""
import csv, os, sys

SPEC = [["sum", "solar_mwh_span_2026", "solar_2026"], ["sum", "wind_mwh_span_2026", "wind_2026"], ["count", "days_span_2026", "solar_2026"], ["sum", "solar_mwh_span_2021", "solar_2021"], ["sum", "wind_mwh_span_2021", "wind_2021"], ["count", "days_span_2021", "solar_2021"], ["sum", "total_mwh_year_2019", "y2019"], ["sum", "total_mwh_year_2020", "y2020"], ["sum", "total_mwh_year_2021", "y2021"], ["sum", "total_mwh_year_2022", "y2022"], ["sum", "total_mwh_year_2023", "y2023"], ["sum", "total_mwh_year_2024", "y2024"], ["sum", "total_mwh_year_2025", "y2025"], ["sum", "total_mwh_span_2019", "span2019"], ["sum", "total_mwh_span_2020", "span2020"], ["sum", "total_mwh_span_2022", "span2022"], ["sum", "total_mwh_span_2023", "span2023"], ["sum", "total_mwh_span_2024", "span2024"], ["sum", "total_mwh_span_2025", "span2025"]]
EXPECTED = {"solar_mwh_span_2026": 5141821.44, "wind_mwh_span_2026": 470170.463, "days_span_2026": 337.0, "solar_mwh_span_2021": 1374204.338, "wind_mwh_span_2021": 74199.349, "days_span_2021": 337.0, "total_mwh_year_2019": 965241.412, "total_mwh_year_2020": 1587495.954, "total_mwh_year_2021": 1504802.592, "total_mwh_year_2022": 2449248.155, "total_mwh_year_2023": 2659525.801, "total_mwh_year_2024": 3423376.593, "total_mwh_year_2025": 3765627.878, "total_mwh_span_2019": 899401.051, "total_mwh_span_2020": 1542421.782, "total_mwh_span_2022": 2432765.691, "total_mwh_span_2023": 2633337.205, "total_mwh_span_2024": 3401299.065, "total_mwh_span_2025": 3737420.608}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q561.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
