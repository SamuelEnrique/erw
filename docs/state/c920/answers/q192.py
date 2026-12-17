"""Reprint the figures of question q192 of chain 920 from q192.csv alone.

How much of the country's solar power comes from rooftops, and has that share grown or shrunk?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q192.py [q192.csv]
"""
import csv, os, sys

SPEC = [["sum", "DPV_2014", "DPV_2014"], ["sum", "SUN_2014", "SUN_2014"], ["sum", "ALL_2014", "ALL_2014"], ["share", "roof_2014", "DPV_2014", "ALL_2014"], ["sum", "DPV_2015", "DPV_2015"], ["sum", "SUN_2015", "SUN_2015"], ["sum", "ALL_2015", "ALL_2015"], ["share", "roof_2015", "DPV_2015", "ALL_2015"], ["sum", "DPV_2016", "DPV_2016"], ["sum", "SUN_2016", "SUN_2016"], ["sum", "ALL_2016", "ALL_2016"], ["share", "roof_2016", "DPV_2016", "ALL_2016"], ["sum", "DPV_2017", "DPV_2017"], ["sum", "SUN_2017", "SUN_2017"], ["sum", "ALL_2017", "ALL_2017"], ["share", "roof_2017", "DPV_2017", "ALL_2017"], ["sum", "DPV_2018", "DPV_2018"], ["sum", "SUN_2018", "SUN_2018"], ["sum", "ALL_2018", "ALL_2018"], ["share", "roof_2018", "DPV_2018", "ALL_2018"], ["sum", "DPV_2019", "DPV_2019"], ["sum", "SUN_2019", "SUN_2019"], ["sum", "ALL_2019", "ALL_2019"], ["share", "roof_2019", "DPV_2019", "ALL_2019"], ["sum", "DPV_2020", "DPV_2020"], ["sum", "SUN_2020", "SUN_2020"], ["sum", "ALL_2020", "ALL_2020"], ["share", "roof_2020", "DPV_2020", "ALL_2020"], ["sum", "DPV_2021", "DPV_2021"], ["sum", "SUN_2021", "SUN_2021"], ["sum", "ALL_2021", "ALL_2021"], ["share", "roof_2021", "DPV_2021", "ALL_2021"], ["sum", "DPV_2022", "DPV_2022"], ["sum", "SUN_2022", "SUN_2022"], ["sum", "ALL_2022", "ALL_2022"], ["share", "roof_2022", "DPV_2022", "ALL_2022"], ["sum", "DPV_2023", "DPV_2023"], ["sum", "SUN_2023", "SUN_2023"], ["sum", "ALL_2023", "ALL_2023"], ["share", "roof_2023", "DPV_2023", "ALL_2023"], ["sum", "DPV_2024", "DPV_2024"], ["sum", "SUN_2024", "SUN_2024"], ["sum", "ALL_2024", "ALL_2024"], ["share", "roof_2024", "DPV_2024", "ALL_2024"], ["sum", "DPV_2025", "DPV_2025"], ["sum", "SUN_2025", "SUN_2025"], ["sum", "ALL_2025", "ALL_2025"], ["share", "roof_2025", "DPV_2025", "ALL_2025"], ["sum", "DPV_2026", "DPV_2026"], ["sum", "SUN_2026", "SUN_2026"], ["sum", "ALL_2026", "ALL_2026"], ["share", "roof_2026", "DPV_2026", "ALL_2026"]]
EXPECTED = {"DPV_2014": 8709911.04, "SUN_2014": 13562723.83, "ALL_2014": 22272634.87, "roof_2014": 39.105885275081505, "DPV_2015": 11045547.52, "SUN_2015": 19683767.53, "ALL_2015": 30729315.05, "roof_2015": 35.944659039837596, "DPV_2016": 14836317.73, "SUN_2016": 27672229.05, "ALL_2016": 42508546.78, "roof_2016": 34.901964084503575, "DPV_2017": 18967388.32, "SUN_2017": 42393438.5, "ALL_2017": 61360826.82, "roof_2017": 30.911233278587037, "DPV_2018": 23467343.92, "SUN_2018": 52003218.88, "ALL_2018": 75470562.8, "roof_2018": 31.094698448439296, "DPV_2019": 27850608.15, "SUN_2019": 58026287.6, "ALL_2019": 85876895.75, "roof_2019": 32.43085105343948, "DPV_2020": 33036501.49, "SUN_2020": 71255588.31, "ALL_2020": 104292089.8, "roof_2020": 31.676900475725244, "DPV_2021": 39113984.08, "SUN_2021": 92104243.54, "ALL_2021": 131218227.62, "roof_2021": 29.80834659135293, "DPV_2022": 48526483.38, "SUN_2022": 116670737.87, "ALL_2022": 165197221.25, "roof_2022": 29.374878713342767, "DPV_2023": 57898564.44, "SUN_2023": 131851018.89999999, "ALL_2023": 189749583.34, "roof_2023": 30.51314444061535, "DPV_2024": 66804753.17, "SUN_2024": 173563914.78, "ALL_2024": 240368667.95, "roof_2024": 27.79262111811358, "DPV_2025": 74002943.62, "SUN_2025": 241315773.67, "ALL_2025": 315318717.29, "roof_2025": 23.469251764061685, "DPV_2026": 83051073.52, "SUN_2026": 288377155.65999997, "ALL_2026": 371428229.18, "roof_2026": 22.35992501252567}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q192.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
