"""Reprint the figures of question q319 of chain 920 from q319.csv alone.

Do American planes burn more jet fuel in December, the month of holiday flights, than in an ordinary month?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q319.py [q319.csv]
"""
import csv, os, sys

SPEC = [["mean", "avg_2017", "y2017"], ["max", "max_2017", "y2017"], ["argmax", "max_m_2017", "y2017"], ["val", "dec_2017", "m2017_12"], ["val", "jul_2017", "m2017_07"], ["pct", "dec_vs_avg_2017", "dec_2017", "avg_2017"], ["pct", "dec_vs_jul_2017", "dec_2017", "jul_2017"], ["mean", "avg_2018", "y2018"], ["max", "max_2018", "y2018"], ["argmax", "max_m_2018", "y2018"], ["val", "dec_2018", "m2018_12"], ["val", "jul_2018", "m2018_07"], ["pct", "dec_vs_avg_2018", "dec_2018", "avg_2018"], ["pct", "dec_vs_jul_2018", "dec_2018", "jul_2018"], ["mean", "avg_2019", "y2019"], ["max", "max_2019", "y2019"], ["argmax", "max_m_2019", "y2019"], ["val", "dec_2019", "m2019_12"], ["val", "jul_2019", "m2019_07"], ["pct", "dec_vs_avg_2019", "dec_2019", "avg_2019"], ["pct", "dec_vs_jul_2019", "dec_2019", "jul_2019"], ["mean", "avg_2020", "y2020"], ["max", "max_2020", "y2020"], ["argmax", "max_m_2020", "y2020"], ["val", "dec_2020", "m2020_12"], ["val", "jul_2020", "m2020_07"], ["pct", "dec_vs_avg_2020", "dec_2020", "avg_2020"], ["pct", "dec_vs_jul_2020", "dec_2020", "jul_2020"], ["mean", "avg_2021", "y2021"], ["max", "max_2021", "y2021"], ["argmax", "max_m_2021", "y2021"], ["val", "dec_2021", "m2021_12"], ["val", "jul_2021", "m2021_07"], ["pct", "dec_vs_avg_2021", "dec_2021", "avg_2021"], ["pct", "dec_vs_jul_2021", "dec_2021", "jul_2021"], ["mean", "avg_2022", "y2022"], ["max", "max_2022", "y2022"], ["argmax", "max_m_2022", "y2022"], ["val", "dec_2022", "m2022_12"], ["val", "jul_2022", "m2022_07"], ["pct", "dec_vs_avg_2022", "dec_2022", "avg_2022"], ["pct", "dec_vs_jul_2022", "dec_2022", "jul_2022"], ["mean", "avg_2023", "y2023"], ["max", "max_2023", "y2023"], ["argmax", "max_m_2023", "y2023"], ["val", "dec_2023", "m2023_12"], ["val", "jul_2023", "m2023_07"], ["pct", "dec_vs_avg_2023", "dec_2023", "avg_2023"], ["pct", "dec_vs_jul_2023", "dec_2023", "jul_2023"], ["mean", "avg_2024", "y2024"], ["max", "max_2024", "y2024"], ["argmax", "max_m_2024", "y2024"], ["val", "dec_2024", "m2024_12"], ["val", "jul_2024", "m2024_07"], ["pct", "dec_vs_avg_2024", "dec_2024", "avg_2024"], ["pct", "dec_vs_jul_2024", "dec_2024", "jul_2024"], ["mean", "avg_2025", "y2025"], ["max", "max_2025", "y2025"], ["argmax", "max_m_2025", "y2025"], ["val", "dec_2025", "m2025_12"], ["val", "jul_2025", "m2025_07"], ["pct", "dec_vs_avg_2025", "dec_2025", "avg_2025"], ["pct", "dec_vs_jul_2025", "dec_2025", "jul_2025"]]
EXPECTED = {"avg_2017": 1680.9166666666667, "max_2017": 1762.0, "max_m_2017": "2017-06", "dec_2017": 1756.0, "jul_2017": 1734.0, "dec_vs_avg_2017": 4.466808784889187, "dec_vs_jul_2017": 1.2687427912341454, "avg_2018": 1706.5, "max_2018": 1858.0, "max_m_2018": "2018-08", "dec_2018": 1676.0, "jul_2018": 1773.0, "dec_vs_avg_2018": -1.7872839144447705, "dec_vs_jul_2018": -5.470953186689231, "avg_2019": 1742.25, "max_2019": 1847.0, "max_m_2019": "2019-07", "dec_2019": 1809.0, "jul_2019": 1847.0, "dec_vs_avg_2019": 3.831252690486431, "dec_vs_jul_2019": -2.057390362750411, "avg_2020": 1077.3333333333333, "max_2020": 1673.0, "max_m_2020": "2020-01", "dec_2020": 1148.0, "jul_2020": 968.0, "dec_vs_avg_2020": 6.559405940594076, "dec_vs_jul_2020": 18.595041322314042, "avg_2021": 1368.1666666666667, "max_2021": 1563.0, "max_m_2021": "2021-08", "dec_2021": 1517.0, "jul_2021": 1501.0, "dec_vs_avg_2021": 10.878304300158348, "dec_vs_jul_2021": 1.065956029313786, "avg_2022": 1558.8333333333333, "max_2022": 1686.0, "max_m_2022": "2022-06", "dec_2022": 1593.0, "jul_2022": 1603.0, "dec_vs_avg_2022": 2.191810114401793, "dec_vs_jul_2022": -0.6238303181534621, "avg_2023": 1652.3333333333333, "max_2023": 1755.0, "max_m_2023": "2023-06", "dec_2023": 1668.0, "jul_2023": 1753.0, "dec_vs_avg_2023": 0.9481541254791281, "dec_vs_jul_2023": -4.84883057615516, "avg_2024": 1689.5, "max_2024": 1802.0, "max_m_2024": "2024-07", "dec_2024": 1704.0, "jul_2024": 1802.0, "dec_vs_avg_2024": 0.8582420834566395, "dec_vs_jul_2024": -5.438401775804658, "avg_2025": 1736.1666666666667, "max_2025": 1867.0, "max_m_2025": "2025-07", "dec_2025": 1729.0, "jul_2025": 1867.0, "dec_vs_avg_2025": -0.41278679082269454, "dec_vs_jul_2025": -7.391537225495448}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q319.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
