"""Reprint the figures of question q424 of chain 920 from q424.csv alone.

In New Zealand, where Christmas falls in summer, does December use less power than June?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q424.py [q424.csv]
"""
import csv, os, sys

SPEC = [["val", "dec_2015", "dec2015"], ["val", "jun_2015", "jun2015"], ["scale", "dec_day_2015", "dec_2015", 0.03225806451612903], ["scale", "jun_day_2015", "jun_2015", 0.03333333333333333], ["val", "dec_2016", "dec2016"], ["val", "jun_2016", "jun2016"], ["scale", "dec_day_2016", "dec_2016", 0.03225806451612903], ["scale", "jun_day_2016", "jun_2016", 0.03333333333333333], ["val", "dec_2017", "dec2017"], ["val", "jun_2017", "jun2017"], ["scale", "dec_day_2017", "dec_2017", 0.03225806451612903], ["scale", "jun_day_2017", "jun_2017", 0.03333333333333333], ["val", "dec_2018", "dec2018"], ["val", "jun_2018", "jun2018"], ["scale", "dec_day_2018", "dec_2018", 0.03225806451612903], ["scale", "jun_day_2018", "jun_2018", 0.03333333333333333], ["val", "dec_2019", "dec2019"], ["val", "jun_2019", "jun2019"], ["scale", "dec_day_2019", "dec_2019", 0.03225806451612903], ["scale", "jun_day_2019", "jun_2019", 0.03333333333333333], ["val", "dec_2020", "dec2020"], ["val", "jun_2020", "jun2020"], ["scale", "dec_day_2020", "dec_2020", 0.03225806451612903], ["scale", "jun_day_2020", "jun_2020", 0.03333333333333333], ["val", "dec_2021", "dec2021"], ["val", "jun_2021", "jun2021"], ["scale", "dec_day_2021", "dec_2021", 0.03225806451612903], ["scale", "jun_day_2021", "jun_2021", 0.03333333333333333], ["val", "dec_2022", "dec2022"], ["val", "jun_2022", "jun2022"], ["scale", "dec_day_2022", "dec_2022", 0.03225806451612903], ["scale", "jun_day_2022", "jun_2022", 0.03333333333333333], ["val", "dec_2023", "dec2023"], ["val", "jun_2023", "jun2023"], ["scale", "dec_day_2023", "dec_2023", 0.03225806451612903], ["scale", "jun_day_2023", "jun_2023", 0.03333333333333333], ["val", "dec_2024", "dec2024"], ["val", "jun_2024", "jun2024"], ["scale", "dec_day_2024", "dec_2024", 0.03225806451612903], ["scale", "jun_day_2024", "jun_2024", 0.03333333333333333], ["val", "dec_2025", "dec2025"], ["val", "jun_2025", "jun2025"], ["scale", "dec_day_2025", "dec_2025", 0.03225806451612903], ["scale", "jun_day_2025", "jun_2025", 0.03333333333333333], ["val", "jun_2026", "jun2026"], ["pct", "dec_over_jun_day_2025", "dec_day_2025", "jun_day_2025"], ["max", "max_month_mwh_2025", "m2025"]]
EXPECTED = {"dec_2015": 3349053.0, "jun_2015": 3597753.0, "dec_day_2015": 108033.96774193548, "jun_day_2015": 119925.09999999999, "dec_2016": 3266511.0, "jun_2016": 3519591.0, "dec_day_2016": 105371.32258064515, "jun_day_2016": 117319.7, "dec_2017": 3342395.0, "jun_2017": 3600271.0, "dec_day_2017": 107819.19354838709, "jun_day_2017": 120009.03333333333, "dec_2018": 3190955.0, "jun_2018": 3715167.0, "dec_day_2018": 102934.03225806452, "jun_day_2018": 123838.9, "dec_2019": 3348963.0, "jun_2019": 3644598.0, "dec_day_2019": 108031.06451612903, "jun_day_2019": 121486.59999999999, "dec_2020": 3319776.0, "jun_2020": 3601587.0, "dec_day_2020": 107089.54838709677, "jun_day_2020": 120052.9, "dec_2021": 3250744.0, "jun_2021": 3620248.0, "dec_day_2021": 104862.70967741935, "jun_day_2021": 120674.93333333333, "dec_2022": 3235090.0, "jun_2022": 3626541.0, "dec_day_2022": 104357.74193548386, "jun_day_2022": 120884.7, "dec_2023": 3335208.0, "jun_2023": 3637720.0, "dec_day_2023": 107587.35483870968, "jun_day_2023": 121257.33333333333, "dec_2024": 3288483.0, "jun_2024": 3581222.0, "dec_day_2024": 106080.09677419355, "jun_day_2024": 119374.06666666667, "dec_2025": 3349643.0, "jun_2025": 3620116.0, "dec_day_2025": 108053.0, "jun_day_2025": 120670.53333333333, "jun_2026": 3618824.0, "dec_over_jun_day_2025": -10.456184276967917, "max_month_mwh_2025": 3962031.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q424.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
