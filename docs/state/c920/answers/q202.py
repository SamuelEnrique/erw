"""Reprint the figures of question q202 of chain 920 from q202.csv alone.

In Texas, was wholesale power on Thanksgiving Day 2026 cheaper than on the Thursdays around it?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q202.py [q202.csv]
"""
import csv, os, sys

SPEC = [["val", "t_2015", "t2015"], ["mean", "a_2015", "a2015"], ["pct", "pct_2015", "t_2015", "a_2015"], ["val", "t_2016", "t2016"], ["mean", "a_2016", "a2016"], ["pct", "pct_2016", "t_2016", "a_2016"], ["val", "t_2017", "t2017"], ["mean", "a_2017", "a2017"], ["pct", "pct_2017", "t_2017", "a_2017"], ["val", "t_2018", "t2018"], ["mean", "a_2018", "a2018"], ["pct", "pct_2018", "t_2018", "a_2018"], ["val", "t_2019", "t2019"], ["mean", "a_2019", "a2019"], ["pct", "pct_2019", "t_2019", "a_2019"], ["val", "t_2020", "t2020"], ["mean", "a_2020", "a2020"], ["pct", "pct_2020", "t_2020", "a_2020"], ["val", "t_2021", "t2021"], ["mean", "a_2021", "a2021"], ["pct", "pct_2021", "t_2021", "a_2021"], ["val", "t_2022", "t2022"], ["mean", "a_2022", "a2022"], ["pct", "pct_2022", "t_2022", "a_2022"], ["val", "t_2023", "t2023"], ["mean", "a_2023", "a2023"], ["pct", "pct_2023", "t_2023", "a_2023"], ["val", "t_2024", "t2024"], ["mean", "a_2024", "a2024"], ["pct", "pct_2024", "t_2024", "a_2024"], ["val", "t_2025", "t2025"], ["mean", "a_2025", "a2025"], ["pct", "pct_2025", "t_2025", "a_2025"], ["val", "t_2026", "t2026"], ["mean", "a_2026", "a2026"], ["pct", "pct_2026", "t_2026", "a_2026"], ["argmin", "cheapest_thursday_2026", "th26"], ["argmax", "dearest_thursday_2026", "th26"], ["val", "da_t_2026", "tda"], ["mean", "da_a_2026", "ada"], ["pct", "da_pct_2026", "da_t_2026", "da_a_2026"]]
EXPECTED = {"t_2015": 15.9724, "a_2015": 19.24295, "pct_2015": -16.99609467363372, "t_2016": 18.1522, "a_2016": 18.288875, "pct_2016": -0.7473122321629999, "t_2017": 19.0719, "a_2017": 32.460325, "pct_2017": -41.24550508967485, "t_2018": 24.7427, "a_2018": 35.838575, "pct_2018": -30.96070365520951, "t_2019": 38.737, "a_2019": 21.252425, "pct_2019": 82.27096437230105, "t_2020": 46.7682, "a_2020": 17.802275, "pct_2020": 162.70912004224178, "t_2021": 24.4792, "a_2021": 35.9928, "pct_2021": -31.98861994621147, "t_2022": 53.0922, "a_2022": 44.236175, "pct_2022": 20.019870614943525, "t_2023": 18.9888, "a_2023": 22.12095, "pct_2023": -14.159202023421235, "t_2024": 28.8936, "a_2024": 24.158175, "pct_2024": 19.601749718263072, "t_2025": 30.2031, "a_2025": 36.75925, "pct_2025": -17.835374769615818, "t_2026": 26.4154, "a_2026": 27.813499999999998, "pct_2026": -5.0266956693691744, "cheapest_thursday_2026": "2026-12-10", "dearest_thursday_2026": "2026-11-12", "da_t_2026": 33.3513, "da_a_2026": 28.87585, "da_pct_2026": 15.498937693609015}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q202.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
