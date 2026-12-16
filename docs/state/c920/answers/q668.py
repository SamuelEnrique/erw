"""Reprint the figures of question q668 of chain 920 from q668.csv alone.

In which month of 2026 did Texas's evening power cost the most over its midday power?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q668.py [q668.csv]
"""
import csv, os, sys

SPEC = [["val", "pm_2026-01", "pm2026-01"], ["val", "md_2026-01", "md2026-01"], ["ratio", "ratio_2026-01", "pm_2026-01", "md_2026-01"], ["val", "pm_2026-02", "pm2026-02"], ["val", "md_2026-02", "md2026-02"], ["ratio", "ratio_2026-02", "pm_2026-02", "md_2026-02"], ["val", "pm_2026-03", "pm2026-03"], ["val", "md_2026-03", "md2026-03"], ["ratio", "ratio_2026-03", "pm_2026-03", "md_2026-03"], ["val", "pm_2026-04", "pm2026-04"], ["val", "md_2026-04", "md2026-04"], ["ratio", "ratio_2026-04", "pm_2026-04", "md_2026-04"], ["val", "pm_2026-05", "pm2026-05"], ["val", "md_2026-05", "md2026-05"], ["ratio", "ratio_2026-05", "pm_2026-05", "md_2026-05"], ["val", "pm_2026-06", "pm2026-06"], ["val", "md_2026-06", "md2026-06"], ["ratio", "ratio_2026-06", "pm_2026-06", "md_2026-06"], ["val", "pm_2026-07", "pm2026-07"], ["val", "md_2026-07", "md2026-07"], ["ratio", "ratio_2026-07", "pm_2026-07", "md_2026-07"], ["val", "pm_2026-08", "pm2026-08"], ["val", "md_2026-08", "md2026-08"], ["ratio", "ratio_2026-08", "pm_2026-08", "md_2026-08"], ["val", "pm_2026-09", "pm2026-09"], ["val", "md_2026-09", "md2026-09"], ["ratio", "ratio_2026-09", "pm_2026-09", "md_2026-09"], ["val", "pm_2026-10", "pm2026-10"], ["val", "md_2026-10", "md2026-10"], ["ratio", "ratio_2026-10", "pm_2026-10", "md_2026-10"], ["val", "pm_2026-11", "pm2026-11"], ["val", "md_2026-11", "md2026-11"], ["ratio", "ratio_2026-11", "pm_2026-11", "md_2026-11"], ["val", "pm_2026-12", "pm2026-12"], ["val", "md_2026-12", "md2026-12"], ["ratio", "ratio_2026-12", "pm_2026-12", "md_2026-12"], ["argmax", "top_gap_month", "gaps"], ["argmin", "midday_low_month", "mds"], ["val", "midday_median_2026_02", "md2026-02"], ["val", "peak_median_2026_02", "pm2026-02"], ["val", "gap_2026_11", "gap2026-11"], ["val", "n_intervals_2026_12", "n2026-12"], ["val", "feb_md_2015", "febmd2015"], ["val", "feb_pm_2015", "febpm2015"], ["val", "feb_md_2016", "febmd2016"], ["val", "feb_pm_2016", "febpm2016"], ["val", "feb_md_2017", "febmd2017"], ["val", "feb_pm_2017", "febpm2017"], ["val", "feb_md_2018", "febmd2018"], ["val", "feb_pm_2018", "febpm2018"], ["val", "feb_md_2019", "febmd2019"], ["val", "feb_pm_2019", "febpm2019"], ["val", "feb_md_2020", "febmd2020"], ["val", "feb_pm_2020", "febpm2020"], ["val", "feb_md_2021", "febmd2021"], ["val", "feb_pm_2021", "febpm2021"], ["val", "feb_md_2022", "febmd2022"], ["val", "feb_pm_2022", "febpm2022"], ["val", "feb_md_2023", "febmd2023"], ["val", "feb_pm_2023", "febpm2023"], ["val", "feb_md_2024", "febmd2024"], ["val", "feb_pm_2024", "febpm2024"], ["val", "feb_md_2025", "febmd2025"], ["val", "feb_pm_2025", "febpm2025"], ["val", "feb_md_2026", "febmd2026"], ["val", "feb_pm_2026", "febpm2026"], ["count", "months_held_all", "mdall"], ["argmin", "midday_low_month_all", "mdall"], ["val", "midday_q1_2026_02", "q1feb26"]]
EXPECTED = {"pm_2026-01": 31.35, "md_2026-01": 14.165, "ratio_2026-01": 2.213201553123897, "pm_2026-02": 25.89, "md_2026-02": 2.99, "ratio_2026-02": 8.65886287625418, "pm_2026-03": 24.005, "md_2026-03": 14.755, "ratio_2026-03": 1.6269061335140629, "pm_2026-04": 34.895, "md_2026-04": 17.65, "ratio_2026-04": 1.9770538243626066, "pm_2026-05": 29.855, "md_2026-05": 20.18, "ratio_2026-05": 1.4794350842418236, "pm_2026-06": 33.17, "md_2026-06": 22.885, "ratio_2026-06": 1.449421018134149, "pm_2026-07": 33.34, "md_2026-07": 24.7, "ratio_2026-07": 1.3497975708502026, "pm_2026-08": 43.465, "md_2026-08": 25.895, "ratio_2026-08": 1.6785093647422284, "pm_2026-09": 48.94, "md_2026-09": 31.58, "ratio_2026-09": 1.5497150094996834, "pm_2026-10": 41.76, "md_2026-10": 24.35, "ratio_2026-10": 1.714989733059548, "pm_2026-11": 40.125, "md_2026-11": 16.465, "ratio_2026-11": 2.4369875493471, "pm_2026-12": 28.375, "md_2026-12": 13.96, "ratio_2026-12": 2.032593123209169, "top_gap_month": "2026-11", "midday_low_month": "2026-02", "midday_median_2026_02": 2.99, "peak_median_2026_02": 25.89, "gap_2026_11": 23.66, "n_intervals_2026_12": 1344.0, "feb_md_2015": 20.565, "feb_pm_2015": 21.395, "feb_md_2016": 14.875, "feb_pm_2016": 16.295, "feb_md_2017": 20.37, "feb_pm_2017": 20.22, "feb_md_2018": 19.655, "feb_pm_2018": 19.82, "feb_md_2019": 18.67, "feb_pm_2019": 19.86, "feb_md_2020": 15.94, "feb_pm_2020": 17.415, "feb_md_2021": 18.72, "feb_pm_2021": 22.415, "feb_md_2022": 23.12, "feb_pm_2022": 28.385, "feb_md_2023": 10.625, "feb_pm_2023": 16.38, "feb_md_2024": 4.925, "feb_pm_2024": 17.69, "feb_md_2025": 17.48, "feb_pm_2025": 28.995, "feb_md_2026": 2.99, "feb_pm_2026": 25.89, "months_held_all": 144.0, "midday_low_month_all": "2026-02", "midday_q1_2026_02": -1.02}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q668.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
