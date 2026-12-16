"""Reprint the figures of question q650 of chain 920 from q650.csv alone.

How much more did power cost in Texas's busiest hours than in all hours this year, against earlier years?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q650.py [q650.csv]
"""
import csv, os, sys

SPEC = [["val", "p2015", "p2015"], ["val", "a2015", "a2015"], ["ratio", "ratio_2015", "p2015", "a2015"], ["val", "p2020", "p2020"], ["val", "a2020", "a2020"], ["ratio", "ratio_2020", "p2020", "a2020"], ["val", "p2021", "p2021"], ["val", "a2021", "a2021"], ["ratio", "ratio_2021", "p2021", "a2021"], ["val", "p2023", "p2023"], ["val", "a2023", "a2023"], ["ratio", "ratio_2023", "p2023", "a2023"], ["val", "p2024", "p2024"], ["val", "a2024", "a2024"], ["ratio", "ratio_2024", "p2024", "a2024"], ["val", "p2025", "p2025"], ["val", "a2025", "a2025"], ["ratio", "ratio_2025", "p2025", "a2025"], ["val", "p2026", "p2026"], ["val", "a2026", "a2026"], ["ratio", "ratio_2026", "p2026", "a2026"], ["val", "gap_2015", "g2015"], ["val", "gap_2020", "g2020"], ["val", "gap_2024", "g2024"], ["val", "gap_2025", "g2025"], ["val", "gap_2026", "g2026"], ["argmax", "gap_max_year", "gap"], ["scale", "peak_mean_2026", "p2026", 1], ["scale", "all_mean_2026", "a2026", 1], ["val", "n_intervals_2026", "n2026"]]
EXPECTED = {"p2015": 29.280504, "a2015": 24.048118, "ratio_2015": 1.2175798538580027, "p2020": 30.912052, "a2020": 21.351975, "ratio_2020": 1.4477373638738338, "p2021": 163.240818, "a2021": 148.656804, "ratio_2021": 1.0981052572608785, "p2023": 128.032374, "a2023": 48.138328, "ratio_2023": 2.6596763809495005, "p2024": 50.54624, "a2024": 26.471538, "ratio_2024": 1.9094561109369619, "p2025": 47.870501, "a2025": 32.269619, "ratio_2025": 1.4834541740328573, "p2026": 46.069, "a2026": 31.845222, "ratio_2026": 1.4466534414487675, "gap_2015": -0.14, "gap_2020": 0.625, "gap_2024": 8.285, "gap_2025": 13.65, "gap_2026": 13.8, "gap_max_year": "2026", "peak_mean_2026": 46.069, "all_mean_2026": 31.845222, "n_intervals_2026": 33408.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q650.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
