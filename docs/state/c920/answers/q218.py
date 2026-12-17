"""Reprint the figures of question q218 of chain 920 from q218.csv alone.

Does the US buy electricity from Mexico, or sell it, and how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q218.py [q218.csv]
"""
import csv, os, sys

SPEC = [["sum", "mex_2019", "mx2019"], ["count", "days_2019", "mx2019"], ["count", "days_out_2019", "mxo2019"], ["sum", "mex_2020", "mx2020"], ["count", "days_2020", "mx2020"], ["count", "days_out_2020", "mxo2020"], ["sum", "mex_2021", "mx2021"], ["count", "days_2021", "mx2021"], ["count", "days_out_2021", "mxo2021"], ["sum", "mex_2022", "mx2022"], ["count", "days_2022", "mx2022"], ["count", "days_out_2022", "mxo2022"], ["sum", "mex_2023", "mx2023"], ["count", "days_2023", "mx2023"], ["count", "days_out_2023", "mxo2023"], ["sum", "mex_2024", "mx2024"], ["count", "days_2024", "mx2024"], ["count", "days_out_2024", "mxo2024"], ["sum", "mex_2025", "mx2025"], ["count", "days_2025", "mx2025"], ["count", "days_out_2025", "mxo2025"], ["sum", "mex_2026", "mx2026"], ["count", "days_2026", "mx2026"], ["count", "days_out_2026", "mxo2026"], ["sum", "can_2026", "can26"], ["count", "can_days_2026", "can26"]]
EXPECTED = {"mex_2019": 1752631.0, "days_2019": 365.0, "days_out_2019": 327.0, "mex_2020": 499698.0, "days_2020": 366.0, "days_out_2020": 300.0, "mex_2021": 499655.0, "days_2021": 365.0, "days_out_2021": 305.0, "mex_2022": 1149824.0, "days_2022": 365.0, "days_out_2022": 309.0, "mex_2023": 1028398.0, "days_2023": 365.0, "days_out_2023": 318.0, "mex_2024": 1616574.0, "days_2024": 366.0, "days_out_2024": 358.0, "mex_2025": 1292043.0, "days_2025": 318.0, "days_out_2025": 317.0, "mex_2026": 907707.0, "days_2026": 341.0, "days_out_2026": 298.0, "can_2026": -20106514.0, "can_days_2026": 341.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q218.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
