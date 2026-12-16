"""Reprint the figures of question q650 of chain 920 from q650.csv alone.

How much more did power cost in Texas's busiest hours than in all hours this year, against earlier years?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q650.py [q650.csv]
"""
import csv, os, sys

SPEC = [["val", "p2015", "p2015"], ["val", "a2015", "a2015"], ["ratio", "ratio_2015", "p2015", "a2015"], ["val", "p2020", "p2020"], ["val", "a2020", "a2020"], ["ratio", "ratio_2020", "p2020", "a2020"], ["val", "p2021", "p2021"], ["val", "a2021", "a2021"], ["ratio", "ratio_2021", "p2021", "a2021"], ["val", "p2023", "p2023"], ["val", "a2023", "a2023"], ["ratio", "ratio_2023", "p2023", "a2023"], ["val", "p2024", "p2024"], ["val", "a2024", "a2024"], ["ratio", "ratio_2024", "p2024", "a2024"], ["val", "p2025", "p2025"], ["val", "a2025", "a2025"], ["ratio", "ratio_2025", "p2025", "a2025"], ["val", "p2026", "p2026"], ["val", "a2026", "a2026"], ["ratio", "ratio_2026", "p2026", "a2026"], ["val", "gap_2015", "g2015"], ["val", "gap_2020", "g2020"], ["val", "gap_2024", "g2024"], ["val", "gap_2025", "g2025"], ["val", "gap_2026", "g2026"], ["val", "pm_2015", "pm2015"], ["val", "md_2015", "md2015"], ["ratio", "medratio_2015", "pm_2015", "md_2015"], ["val", "pm_2016", "pm2016"], ["val", "md_2016", "md2016"], ["ratio", "medratio_2016", "pm_2016", "md_2016"], ["val", "pm_2017", "pm2017"], ["val", "md_2017", "md2017"], ["ratio", "medratio_2017", "pm_2017", "md_2017"], ["val", "pm_2018", "pm2018"], ["val", "md_2018", "md2018"], ["ratio", "medratio_2018", "pm_2018", "md_2018"], ["val", "pm_2019", "pm2019"], ["val", "md_2019", "md2019"], ["ratio", "medratio_2019", "pm_2019", "md_2019"], ["val", "pm_2020", "pm2020"], ["val", "md_2020", "md2020"], ["ratio", "medratio_2020", "pm_2020", "md_2020"], ["val", "pm_2021", "pm2021"], ["val", "md_2021", "md2021"], ["ratio", "medratio_2021", "pm_2021", "md_2021"], ["val", "pm_2022", "pm2022"], ["val", "md_2022", "md2022"], ["ratio", "medratio_2022", "pm_2022", "md_2022"], ["val", "pm_2023", "pm2023"], ["val", "md_2023", "md2023"], ["ratio", "medratio_2023", "pm_2023", "md_2023"], ["val", "pm_2024", "pm2024"], ["val", "md_2024", "md2024"], ["ratio", "medratio_2024", "pm_2024", "md_2024"], ["val", "pm_2025", "pm2025"], ["val", "md_2025", "md2025"], ["ratio", "medratio_2025", "pm_2025", "md_2025"], ["val", "pm_2026", "pm2026"], ["val", "md_2026", "md2026"], ["ratio", "medratio_2026", "pm_2026", "md_2026"], ["val", "peak_median_2026", "pm2026"], ["val", "midday_median_2026", "md2026"], ["argmax", "gap_max_year", "gap"], ["scale", "peak_mean_2026", "p2026", 1], ["scale", "all_mean_2026", "a2026", 1], ["val", "n_intervals_2026", "n2026"]]
EXPECTED = {"p2015": 29.280504, "a2015": 24.048118, "ratio_2015": 1.2175798538580027, "p2020": 30.912052, "a2020": 21.351975, "ratio_2020": 1.4477373638738338, "p2021": 163.240818, "a2021": 148.656804, "ratio_2021": 1.0981052572608785, "p2023": 128.032374, "a2023": 48.138328, "ratio_2023": 2.6596763809495005, "p2024": 50.54624, "a2024": 26.471538, "ratio_2024": 1.9094561109369619, "p2025": 47.870501, "a2025": 32.269619, "ratio_2025": 1.4834541740328573, "p2026": 46.069, "a2026": 31.845222, "ratio_2026": 1.4466534414487675, "gap_2015": -0.14, "gap_2020": 0.625, "gap_2024": 8.285, "gap_2025": 13.65, "gap_2026": 13.8, "pm_2015": 24.07, "md_2015": 24.21, "medratio_2015": 0.9942172655927303, "pm_2016": 21.65, "md_2016": 21.585, "medratio_2016": 1.0030113504748668, "pm_2017": 23.48, "md_2017": 23.06, "medratio_2017": 1.018213356461405, "pm_2018": 27.38, "md_2018": 27.13, "medratio_2018": 1.009214891264283, "pm_2019": 23.05, "md_2019": 22.535, "medratio_2019": 1.0228533392500554, "pm_2020": 19.385, "md_2020": 18.76, "medratio_2020": 1.033315565031983, "pm_2021": 32.175, "md_2021": 29.2, "medratio_2021": 1.1018835616438356, "pm_2022": 59.5, "md_2022": 45.82, "medratio_2022": 1.2985595809690091, "pm_2023": 27.795, "md_2023": 22.11, "medratio_2023": 1.257123473541384, "pm_2024": 26.765, "md_2024": 18.48, "medratio_2024": 1.4483225108225108, "pm_2025": 36.115, "md_2025": 22.465, "medratio_2025": 1.6076118406409972, "pm_2026": 33.97, "md_2026": 20.17, "medratio_2026": 1.6841844323252353, "peak_median_2026": 33.97, "midday_median_2026": 20.17, "gap_max_year": "2026", "peak_mean_2026": 46.069, "all_mean_2026": 31.845222, "n_intervals_2026": 33408.0}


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
