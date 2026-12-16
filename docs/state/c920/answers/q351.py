"""Reprint the figures of question q351 of chain 920 from q351.csv alone.

How much of the uranium America's reactors burn comes from American mines?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q351.py [q351.csv]
"""
import csv, os, sys

SPEC = [["val", "us_2003", "us_origin_2003"], ["val", "total_2003", "total_2003"], ["share", "us_share_2003", "us_2003", "total_2003"], ["val", "us_2004", "us_origin_2004"], ["val", "total_2004", "total_2004"], ["share", "us_share_2004", "us_2004", "total_2004"], ["val", "us_2005", "us_origin_2005"], ["val", "total_2005", "total_2005"], ["share", "us_share_2005", "us_2005", "total_2005"], ["val", "us_2006", "us_origin_2006"], ["val", "total_2006", "total_2006"], ["share", "us_share_2006", "us_2006", "total_2006"], ["val", "us_2007", "us_origin_2007"], ["val", "total_2007", "total_2007"], ["share", "us_share_2007", "us_2007", "total_2007"], ["val", "us_2008", "us_origin_2008"], ["val", "total_2008", "total_2008"], ["share", "us_share_2008", "us_2008", "total_2008"], ["val", "us_2009", "us_origin_2009"], ["val", "total_2009", "total_2009"], ["share", "us_share_2009", "us_2009", "total_2009"], ["val", "us_2010", "us_origin_2010"], ["val", "total_2010", "total_2010"], ["share", "us_share_2010", "us_2010", "total_2010"], ["val", "us_2011", "us_origin_2011"], ["val", "total_2011", "total_2011"], ["share", "us_share_2011", "us_2011", "total_2011"], ["val", "us_2012", "us_origin_2012"], ["val", "total_2012", "total_2012"], ["share", "us_share_2012", "us_2012", "total_2012"], ["val", "us_2013", "us_origin_2013"], ["val", "total_2013", "total_2013"], ["share", "us_share_2013", "us_2013", "total_2013"], ["val", "us_2014", "us_origin_2014"], ["val", "total_2014", "total_2014"], ["share", "us_share_2014", "us_2014", "total_2014"], ["val", "us_2015", "us_origin_2015"], ["val", "total_2015", "total_2015"], ["share", "us_share_2015", "us_2015", "total_2015"], ["val", "us_2016", "us_origin_2016"], ["val", "total_2016", "total_2016"], ["share", "us_share_2016", "us_2016", "total_2016"], ["val", "us_2017", "us_origin_2017"], ["val", "total_2017", "total_2017"], ["share", "us_share_2017", "us_2017", "total_2017"], ["val", "us_2018", "us_origin_2018"], ["val", "total_2018", "total_2018"], ["share", "us_share_2018", "us_2018", "total_2018"], ["val", "us_2021", "us_origin_2021"], ["val", "total_2021", "total_2021"], ["share", "us_share_2021", "us_2021", "total_2021"], ["val", "us_2023", "us_origin_2023"], ["val", "total_2023", "total_2023"], ["share", "us_share_2023", "us_2023", "total_2023"], ["val", "us_2024", "us_origin_2024"], ["val", "total_2024", "total_2024"], ["share", "us_share_2024", "us_2024", "total_2024"], ["val", "us_2025", "us_origin_2025"], ["val", "total_2025", "total_2025"], ["share", "us_share_2025", "us_2025", "total_2025"]]
EXPECTED = {"us_2003": 10200000.0, "total_2003": 56552000.0, "us_share_2003": 18.036497382939594, "us_2004": 12342000.0, "total_2004": 64102000.00000001, "us_share_2004": 19.253689432467002, "us_2005": 11007000.0, "total_2005": 65748999.99999999, "us_share_2005": 16.740939025688604, "us_2006": 10807000.0, "total_2006": 66539000.0, "us_share_2006": 16.241602669111348, "us_2007": 3973000.0, "total_2007": 50983000.0, "us_share_2007": 7.7927936763234795, "us_2008": 7720000.0, "total_2008": 53353000.0, "us_share_2008": 14.469664311285213, "us_2009": 7053000.0, "total_2009": 49830000.0, "us_share_2009": 14.154124021673692, "us_2010": 3687000.0, "total_2010": 46582000.0, "us_share_2010": 7.91507449229316, "us_2011": 5205000.0, "total_2011": 54831000.0, "us_share_2011": 9.492805164961426, "us_2012": 9807000.0, "total_2012": 57520000.0, "us_share_2012": 17.049721835883172, "us_2013": 9484000.0, "total_2013": 57403000.0, "us_share_2013": 16.52178457571904, "us_2014": 3316000.0, "total_2014": 53349000.0, "us_share_2014": 6.215674145719695, "us_2015": 3400000.0, "total_2015": 56500000.0, "us_share_2015": 6.017699115044247, "us_2016": 5400000.0, "total_2016": 50600000.0, "us_share_2016": 10.67193675889328, "us_2017": 2900000.0, "total_2017": 43000000.0, "us_share_2017": 6.744186046511628, "us_2018": 3900000.0, "total_2018": 40300000.0, "us_share_2018": 9.67741935483871, "us_2021": 2500000.0, "total_2021": 46700000.0, "us_share_2021": 5.353319057815846, "us_2023": 2400000.0, "total_2023": 51600000.0, "us_share_2023": 4.651162790697675, "us_2024": 4300000.0, "total_2024": 55900000.0, "us_share_2024": 7.6923076923076925, "us_2025": 3400000.0, "total_2025": 46900000.0, "us_share_2025": 7.249466950959488}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q351.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
