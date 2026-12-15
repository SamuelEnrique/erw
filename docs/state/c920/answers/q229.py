"""Reprint the figures of question q229 of chain 920 from q229.csv alone.

Is a unit of the country's electricity dirtier in winter than in summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q229.py [q229.csv]
"""
import csv, os, sys

SPEC = [["mean", "winter_2019", "w2019"], ["mean", "summer_2019", "s2019"], ["pct", "w_vs_s_2019", "winter_2019", "summer_2019"], ["argmax", "dirtiest_2019", "all2019"], ["argmin", "cleanest_2019", "all2019"], ["max", "max_2019", "all2019"], ["min", "min_2019", "all2019"], ["mean", "winter_2020", "w2020"], ["mean", "summer_2020", "s2020"], ["pct", "w_vs_s_2020", "winter_2020", "summer_2020"], ["argmax", "dirtiest_2020", "all2020"], ["argmin", "cleanest_2020", "all2020"], ["max", "max_2020", "all2020"], ["min", "min_2020", "all2020"], ["mean", "winter_2021", "w2021"], ["mean", "summer_2021", "s2021"], ["pct", "w_vs_s_2021", "winter_2021", "summer_2021"], ["argmax", "dirtiest_2021", "all2021"], ["argmin", "cleanest_2021", "all2021"], ["max", "max_2021", "all2021"], ["min", "min_2021", "all2021"], ["mean", "winter_2022", "w2022"], ["mean", "summer_2022", "s2022"], ["pct", "w_vs_s_2022", "winter_2022", "summer_2022"], ["argmax", "dirtiest_2022", "all2022"], ["argmin", "cleanest_2022", "all2022"], ["max", "max_2022", "all2022"], ["min", "min_2022", "all2022"], ["mean", "winter_2023", "w2023"], ["mean", "summer_2023", "s2023"], ["pct", "w_vs_s_2023", "winter_2023", "summer_2023"], ["argmax", "dirtiest_2023", "all2023"], ["argmin", "cleanest_2023", "all2023"], ["max", "max_2023", "all2023"], ["min", "min_2023", "all2023"], ["mean", "winter_2024", "w2024"], ["mean", "summer_2024", "s2024"], ["pct", "w_vs_s_2024", "winter_2024", "summer_2024"], ["argmax", "dirtiest_2024", "all2024"], ["argmin", "cleanest_2024", "all2024"], ["max", "max_2024", "all2024"], ["min", "min_2024", "all2024"], ["mean", "winter_2025", "w2025"], ["mean", "summer_2025", "s2025"], ["pct", "w_vs_s_2025", "winter_2025", "summer_2025"], ["argmax", "dirtiest_2025", "all2025"], ["argmin", "cleanest_2025", "all2025"], ["max", "max_2025", "all2025"], ["min", "min_2025", "all2025"]]
EXPECTED = {"winter_2019": 396.55310000000003, "summer_2019": 406.6268333333333, "w_vs_s_2019": -2.477390203384666, "dirtiest_2019": "2019-07", "cleanest_2019": "2019-04", "max_2019": 419.9886, "min_2019": 348.4116, "winter_2020": 360.85429999999997, "summer_2020": 399.6424333333334, "w_vs_s_2020": -9.70570942875354, "dirtiest_2020": "2020-08", "cleanest_2020": "2020-04", "max_2020": 420.3811, "min_2020": 315.7076, "winter_2021": 382.9953333333333, "summer_2021": 421.382, "w_vs_s_2021": -9.10970726482544, "dirtiest_2021": "2021-07", "cleanest_2021": "2021-12", "max_2021": 431.5591, "min_2021": 340.2178, "winter_2022": 385.606, "summer_2022": 394.8392666666667, "w_vs_s_2022": -2.338487441894077, "dirtiest_2022": "2022-08", "cleanest_2022": "2022-04", "max_2022": 406.9545, "min_2022": 334.735, "winter_2023": 339.8327, "summer_2023": 377.1638, "w_vs_s_2023": -9.89784809676857, "dirtiest_2023": "2023-08", "cleanest_2023": "2023-04", "max_2023": 388.4901, "min_2023": 309.0189, "winter_2024": 350.8421333333333, "summer_2024": 364.7343, "w_vs_s_2024": -3.808845690319418, "dirtiest_2024": "2024-01", "cleanest_2024": "2024-04", "max_2024": 383.2449, "min_2024": 289.9259, "winter_2025": 362.6845, "summer_2025": 365.17533333333336, "w_vs_s_2025": -0.6820924377878734, "dirtiest_2025": "2025-01", "cleanest_2025": "2025-04", "max_2025": 382.8671, "min_2025": 299.8092}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q229.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
