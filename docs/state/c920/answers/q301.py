"""Reprint the figures of question q301 of chain 920 from q301.csv alone.

How much electricity does the country use on the shortest day of the year, against the longest?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q301.py [q301.csv]
"""
import csv, os, sys

SPEC = [["mean", "wj_2019", "wj2019"], ["mean", "wd_2019", "wd2019"], ["pct", "w_pct_2019", "wd_2019", "wj_2019"], ["val", "j_2019", "j2019"], ["val", "d_2019", "d2019"], ["pct", "d_pct_2019", "d_2019", "j_2019"], ["mean", "wj_2020", "wj2020"], ["mean", "wd_2020", "wd2020"], ["pct", "w_pct_2020", "wd_2020", "wj_2020"], ["val", "j_2020", "j2020"], ["val", "d_2020", "d2020"], ["pct", "d_pct_2020", "d_2020", "j_2020"], ["mean", "wj_2021", "wj2021"], ["mean", "wd_2021", "wd2021"], ["pct", "w_pct_2021", "wd_2021", "wj_2021"], ["val", "j_2021", "j2021"], ["val", "d_2021", "d2021"], ["pct", "d_pct_2021", "d_2021", "j_2021"], ["mean", "wj_2022", "wj2022"], ["mean", "wd_2022", "wd2022"], ["pct", "w_pct_2022", "wd_2022", "wj_2022"], ["val", "j_2022", "j2022"], ["val", "d_2022", "d2022"], ["pct", "d_pct_2022", "d_2022", "j_2022"], ["mean", "wj_2023", "wj2023"], ["mean", "wd_2023", "wd2023"], ["pct", "w_pct_2023", "wd_2023", "wj_2023"], ["val", "j_2023", "j2023"], ["val", "d_2023", "d2023"], ["pct", "d_pct_2023", "d_2023", "j_2023"], ["mean", "wj_2024", "wj2024"], ["mean", "wd_2024", "wd2024"], ["pct", "w_pct_2024", "wd_2024", "wj_2024"], ["val", "j_2024", "j2024"], ["val", "d_2024", "d2024"], ["pct", "d_pct_2024", "d_2024", "j_2024"], ["mean", "wj_2025", "wj2025"], ["mean", "wd_2025", "wd2025"], ["pct", "w_pct_2025", "wd_2025", "wj_2025"], ["val", "j_2025", "j2025"], ["val", "d_2025", "d2025"], ["pct", "d_pct_2025", "d_2025", "j_2025"], ["mean", "yr_2025", "yr2025"], ["max", "yrmax_2025", "yr2025"], ["argmax", "yrmax_day_2025", "yr2025"], ["pct", "wd_vs_yr_2025", "wd_2025", "yr_2025"]]
EXPECTED = {"wj_2019": 11503353.285714285, "wd_2019": 11332722.285714285, "w_pct_2019": -1.4833153060847204, "j_2019": 11959899.0, "d_2019": 10732486.0, "d_pct_2019": -10.262737168599834, "wj_2020": 11192886.42857143, "wd_2020": 11220476.857142856, "w_pct_2020": 0.24649967412335716, "j_2020": 11240930.0, "d_2020": 10685456.0, "d_pct_2020": -4.941530638479197, "wj_2021": 12406774.285714285, "wd_2021": 10859328.714285715, "w_pct_2021": -12.472585829262394, "j_2021": 12712794.0, "d_2021": 11587381.0, "d_pct_2021": -8.852601560286432, "wj_2022": 12763441.0, "wd_2022": 11805472.285714285, "w_pct_2022": -7.5055677719332525, "j_2022": 13167699.0, "d_2022": 12258033.0, "d_pct_2022": -6.908314049402254, "wj_2023": 11716700.42857143, "wd_2023": 11201214.285714285, "w_pct_2023": -4.399584558807357, "j_2023": 12001642.0, "d_2023": 11416423.0, "d_pct_2023": -4.876157779077229, "wj_2024": 13216867.285714285, "wd_2024": 11324997.285714285, "w_pct_2024": -14.314057628806376, "j_2024": 13882916.0, "d_2024": 11712894.0, "d_pct_2024": -15.630880428866678, "wj_2025": 12941058.285714285, "wd_2025": 12166430.857142856, "w_pct_2025": -5.985812067831775, "j_2025": 13259192.0, "d_2025": 11223548.0, "d_pct_2025": -15.35270022487042, "yr_2025": 11776186.320547946, "yrmax_2025": 15349589.0, "yrmax_day_2025": "2025-07-29", "wd_vs_yr_2025": 3.3138447878833466}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q301.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
