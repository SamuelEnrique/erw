"""Reprint the figures of question q431 of chain 920 from q431.csv alone.

How long does a new power plant wait from asking to connect to the grid to switching on, and is the wait getting longer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q431.py [q431.csv]
"""
import csv, os, sys

SPEC = [["val", "median_months_2000", "median_months2000"], ["val", "projects_2000", "projects2000"], ["val", "median_months_2001", "median_months2001"], ["val", "projects_2001", "projects2001"], ["val", "median_months_2002", "median_months2002"], ["val", "projects_2002", "projects2002"], ["val", "median_months_2003", "median_months2003"], ["val", "projects_2003", "projects2003"], ["val", "median_months_2004", "median_months2004"], ["val", "projects_2004", "projects2004"], ["val", "median_months_2005", "median_months2005"], ["val", "projects_2005", "projects2005"], ["val", "median_months_2006", "median_months2006"], ["val", "projects_2006", "projects2006"], ["val", "median_months_2007", "median_months2007"], ["val", "projects_2007", "projects2007"], ["val", "median_months_2008", "median_months2008"], ["val", "projects_2008", "projects2008"], ["val", "median_months_2009", "median_months2009"], ["val", "projects_2009", "projects2009"], ["val", "median_months_2010", "median_months2010"], ["val", "projects_2010", "projects2010"], ["val", "median_months_2011", "median_months2011"], ["val", "projects_2011", "projects2011"], ["val", "median_months_2012", "median_months2012"], ["val", "projects_2012", "projects2012"], ["val", "median_months_2013", "median_months2013"], ["val", "projects_2013", "projects2013"], ["val", "median_months_2014", "median_months2014"], ["val", "projects_2014", "projects2014"], ["val", "median_months_2015", "median_months2015"], ["val", "projects_2015", "projects2015"], ["val", "median_months_2016", "median_months2016"], ["val", "projects_2016", "projects2016"], ["val", "median_months_2017", "median_months2017"], ["val", "projects_2017", "projects2017"], ["val", "median_months_2018", "median_months2018"], ["val", "projects_2018", "projects2018"], ["val", "median_months_2019", "median_months2019"], ["val", "projects_2019", "projects2019"], ["val", "median_months_2020", "median_months2020"], ["val", "projects_2020", "projects2020"], ["val", "median_months_2021", "median_months2021"], ["val", "projects_2021", "projects2021"], ["val", "median_months_2022", "median_months2022"], ["val", "projects_2022", "projects2022"], ["val", "median_months_2023", "median_months2023"], ["val", "projects_2023", "projects2023"], ["val", "median_months_2024", "median_months2024"], ["val", "projects_2024", "projects2024"], ["val", "median_months_2025", "median_months2025"], ["val", "projects_2025", "projects2025"], ["val", "median_5y_2025", "median_months_5y2025"], ["val", "median_5y_2015", "median_months_5y2015"], ["max", "median_max", "medall"], ["argmax", "median_max_year", "medall"], ["scale", "years_2025", "median_months_2025", 0.08333333333333333], ["scale", "years_2008", "median_months_2008", 0.08333333333333333], ["scale", "years_2015", "median_months_2015", 0.08333333333333333]]
EXPECTED = {"median_months_2000": 8.25, "projects_2000": 12.0, "median_months_2001": 15.0, "projects_2001": 25.0, "median_months_2002": 27.1, "projects_2002": 38.0, "median_months_2003": 24.0, "projects_2003": 51.0, "median_months_2004": 28.3, "projects_2004": 49.0, "median_months_2005": 17.65, "projects_2005": 64.0, "median_months_2006": 22.5, "projects_2006": 77.0, "median_months_2007": 24.85, "projects_2007": 98.0, "median_months_2008": 21.5, "projects_2008": 117.0, "median_months_2009": 30.75, "projects_2009": 96.0, "median_months_2010": 33.4, "projects_2010": 107.0, "median_months_2011": 34.5, "projects_2011": 121.0, "median_months_2012": 31.25, "projects_2012": 138.0, "median_months_2013": 32.8, "projects_2013": 99.0, "median_months_2014": 47.1, "projects_2014": 105.0, "median_months_2015": 37.85, "projects_2015": 158.0, "median_months_2016": 42.0, "projects_2016": 171.0, "median_months_2017": 39.45, "projects_2017": 132.0, "median_months_2018": 42.95, "projects_2018": 142.0, "median_months_2019": 46.3, "projects_2019": 145.0, "median_months_2020": 44.85, "projects_2020": 188.0, "median_months_2021": 50.0, "projects_2021": 183.0, "median_months_2022": 57.95, "projects_2022": 156.0, "median_months_2023": 56.2, "projects_2023": 205.0, "median_months_2024": 61.4, "projects_2024": 257.0, "median_months_2025": 65.3, "projects_2025": 163.0, "median_5y_2025": 56.8, "median_5y_2015": 36.3, "median_max": 65.3, "median_max_year": "2025", "years_2025": 5.441666666666666, "years_2008": 1.7916666666666665, "years_2015": 3.154166666666667}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q431.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
