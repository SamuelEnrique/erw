"""Reprint the figures of question q262 of chain 920 from q262.csv alone.

Does the country use more electricity on New Year's Eve than on Christmas Eve?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q262.py [q262.csv]
"""
import csv, os, sys

SPEC = [["val", "eve_2019", "eve2019"], ["val", "nye_2019", "nye2019"], ["pct", "nye_vs_eve_2019", "nye_2019", "eve_2019"], ["val", "eve_2020", "eve2020"], ["val", "nye_2020", "nye2020"], ["pct", "nye_vs_eve_2020", "nye_2020", "eve_2020"], ["val", "eve_2021", "eve2021"], ["val", "nye_2021", "nye2021"], ["pct", "nye_vs_eve_2021", "nye_2021", "eve_2021"], ["val", "eve_2022", "eve2022"], ["val", "nye_2022", "nye2022"], ["pct", "nye_vs_eve_2022", "nye_2022", "eve_2022"], ["val", "eve_2023", "eve2023"], ["val", "nye_2023", "nye2023"], ["pct", "nye_vs_eve_2023", "nye_2023", "eve_2023"], ["val", "eve_2024", "eve2024"], ["val", "nye_2024", "nye2024"], ["pct", "nye_vs_eve_2024", "nye_2024", "eve_2024"], ["val", "eve_2025", "eve2025"], ["val", "nye_2025", "nye2025"], ["pct", "nye_vs_eve_2025", "nye_2025", "eve_2025"]]
EXPECTED = {"eve_2019": 9838813.0, "nye_2019": 10446935.0, "nye_vs_eve_2019": 6.180847222119179, "eve_2020": 10553480.0, "nye_2020": 10521657.0, "nye_vs_eve_2020": -0.301540344985729, "eve_2021": 10033380.0, "nye_2021": 10022750.0, "nye_vs_eve_2021": -0.10594635108009953, "eve_2022": 14024834.0, "nye_2022": 9785659.0, "nye_vs_eve_2022": -30.226204459888795, "eve_2023": 9811231.0, "nye_2023": 10709970.0, "nye_vs_eve_2023": 9.160308222281177, "eve_2024": 11048979.0, "nye_2024": 10631834.0, "nye_vs_eve_2024": -3.7754167149743, "eve_2025": 10531704.0, "nye_2025": 12293764.0, "nye_vs_eve_2025": 16.731005732785498}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q262.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
