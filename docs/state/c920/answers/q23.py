"""Reprint the figures of question q23 of chain 920 from q23.csv alone.

Did US electricity get cleaner this year: less CO2 for each unit of power?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q23.py [q23.csv]
"""
import csv, os, sys

SPEC = [["mean", "mean_2019", "y2019"], ["count", "n_2019", "y2019"], ["mean", "mean_2020", "y2020"], ["count", "n_2020", "y2020"], ["mean", "mean_2021", "y2021"], ["count", "n_2021", "y2021"], ["mean", "mean_2022", "y2022"], ["count", "n_2022", "y2022"], ["mean", "mean_2023", "y2023"], ["count", "n_2023", "y2023"], ["mean", "mean_2024", "y2024"], ["count", "n_2024", "y2024"], ["mean", "mean_2025", "y2025"], ["count", "n_2025", "y2025"], ["mean", "mean_2026", "y2026"], ["count", "n_2026", "y2026"], ["pct", "2026_vs_2025_pct", "mean_2026", "mean_2025"]]
EXPECTED = {"mean_2019": 392.68944, "n_2019": 10.0, "mean_2020": 363.15435, "n_2020": 10.0, "mean_2021": 388.18341, "n_2021": 10.0, "mean_2022": 371.9404, "n_2022": 10.0, "mean_2023": 346.64153999999996, "n_2023": 10.0, "mean_2024": 337.40360999999996, "n_2024": 10.0, "mean_2025": 345.15981999999997, "n_2025": 10.0, "mean_2026": 330.64267, "n_2026": 10.0, "2026_vs_2025_pct": -4.205921187466133}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q23.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
