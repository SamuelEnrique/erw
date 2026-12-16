"""Reprint the figures of question q366 of chain 920 from q366.csv alone.

How many Atlantic hurricanes were there in 2025, and how many reached the US?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q366.py [q366.csv]
"""
import csv, os, sys

SPEC = [["count", "named_2000", "named2000"], ["count", "hu_2000", "hu2000"], ["count", "major_2000", "major2000"], ["count", "lf_2000", "lf2000"], ["count", "named_2001", "named2001"], ["count", "hu_2001", "hu2001"], ["count", "major_2001", "major2001"], ["count", "lf_2001", "lf2001"], ["count", "named_2002", "named2002"], ["count", "hu_2002", "hu2002"], ["count", "major_2002", "major2002"], ["count", "lf_2002", "lf2002"], ["count", "named_2003", "named2003"], ["count", "hu_2003", "hu2003"], ["count", "major_2003", "major2003"], ["count", "lf_2003", "lf2003"], ["count", "named_2004", "named2004"], ["count", "hu_2004", "hu2004"], ["count", "major_2004", "major2004"], ["count", "lf_2004", "lf2004"], ["count", "named_2005", "named2005"], ["count", "hu_2005", "hu2005"], ["count", "major_2005", "major2005"], ["count", "lf_2005", "lf2005"], ["count", "named_2006", "named2006"], ["count", "hu_2006", "hu2006"], ["count", "major_2006", "major2006"], ["count", "named_2007", "named2007"], ["count", "hu_2007", "hu2007"], ["count", "major_2007", "major2007"], ["count", "lf_2007", "lf2007"], ["count", "named_2008", "named2008"], ["count", "hu_2008", "hu2008"], ["count", "major_2008", "major2008"], ["count", "lf_2008", "lf2008"], ["count", "named_2009", "named2009"], ["count", "hu_2009", "hu2009"], ["count", "major_2009", "major2009"], ["count", "lf_2009", "lf2009"], ["count", "named_2010", "named2010"], ["count", "hu_2010", "hu2010"], ["count", "major_2010", "major2010"], ["count", "lf_2010", "lf2010"], ["count", "named_2011", "named2011"], ["count", "hu_2011", "hu2011"], ["count", "major_2011", "major2011"], ["count", "lf_2011", "lf2011"], ["count", "named_2012", "named2012"], ["count", "hu_2012", "hu2012"], ["count", "major_2012", "major2012"], ["count", "lf_2012", "lf2012"], ["count", "named_2013", "named2013"], ["count", "hu_2013", "hu2013"], ["count", "named_2014", "named2014"], ["count", "hu_2014", "hu2014"], ["count", "major_2014", "major2014"], ["count", "lf_2014", "lf2014"], ["count", "named_2015", "named2015"], ["count", "hu_2015", "hu2015"], ["count", "major_2015", "major2015"], ["count", "lf_2015", "lf2015"], ["count", "named_2016", "named2016"], ["count", "hu_2016", "hu2016"], ["count", "major_2016", "major2016"], ["count", "lf_2016", "lf2016"], ["count", "named_2017", "named2017"], ["count", "hu_2017", "hu2017"], ["count", "major_2017", "major2017"], ["count", "lf_2017", "lf2017"], ["count", "named_2018", "named2018"], ["count", "hu_2018", "hu2018"], ["count", "major_2018", "major2018"], ["count", "lf_2018", "lf2018"], ["count", "named_2019", "named2019"], ["count", "hu_2019", "hu2019"], ["count", "major_2019", "major2019"], ["count", "lf_2019", "lf2019"], ["count", "named_2020", "named2020"], ["count", "hu_2020", "hu2020"], ["count", "major_2020", "major2020"], ["count", "lf_2020", "lf2020"], ["count", "named_2021", "named2021"], ["count", "hu_2021", "hu2021"], ["count", "major_2021", "major2021"], ["count", "lf_2021", "lf2021"], ["count", "named_2022", "named2022"], ["count", "hu_2022", "hu2022"], ["count", "major_2022", "major2022"], ["count", "lf_2022", "lf2022"], ["count", "named_2023", "named2023"], ["count", "hu_2023", "hu2023"], ["count", "major_2023", "major2023"], ["count", "lf_2023", "lf2023"], ["count", "named_2024", "named2024"], ["count", "hu_2024", "hu2024"], ["count", "major_2024", "major2024"], ["count", "lf_2024", "lf2024"], ["count", "named_2025", "named2025"], ["count", "hu_2025", "hu2025"], ["count", "major_2025", "major2025"], ["count", "lf_2025", "lf2025"]]
EXPECTED = {"named_2000": 15.0, "hu_2000": 8.0, "major_2000": 3.0, "lf_2000": 2.0, "named_2001": 15.0, "hu_2001": 9.0, "major_2001": 4.0, "lf_2001": 2.0, "named_2002": 12.0, "hu_2002": 4.0, "major_2002": 2.0, "lf_2002": 3.0, "named_2003": 16.0, "hu_2003": 7.0, "major_2003": 3.0, "lf_2003": 4.0, "named_2004": 15.0, "hu_2004": 9.0, "major_2004": 6.0, "lf_2004": 5.0, "named_2005": 28.0, "hu_2005": 15.0, "major_2005": 7.0, "lf_2005": 8.0, "named_2006": 10.0, "hu_2006": 5.0, "major_2006": 2.0, "named_2007": 15.0, "hu_2007": 6.0, "major_2007": 2.0, "lf_2007": 4.0, "named_2008": 16.0, "hu_2008": 8.0, "major_2008": 5.0, "lf_2008": 6.0, "named_2009": 9.0, "hu_2009": 3.0, "major_2009": 2.0, "lf_2009": 1.0, "named_2010": 19.0, "hu_2010": 12.0, "major_2010": 5.0, "lf_2010": 6.0, "named_2011": 19.0, "hu_2011": 7.0, "major_2011": 4.0, "lf_2011": 1.0, "named_2012": 19.0, "hu_2012": 10.0, "major_2012": 2.0, "lf_2012": 4.0, "named_2013": 14.0, "hu_2013": 2.0, "named_2014": 8.0, "hu_2014": 6.0, "major_2014": 2.0, "lf_2014": 3.0, "named_2015": 11.0, "hu_2015": 4.0, "major_2015": 2.0, "lf_2015": 1.0, "named_2016": 15.0, "hu_2016": 7.0, "major_2016": 4.0, "lf_2016": 4.0, "named_2017": 17.0, "hu_2017": 10.0, "major_2017": 6.0, "lf_2017": 6.0, "named_2018": 15.0, "hu_2018": 8.0, "major_2018": 2.0, "lf_2018": 2.0, "named_2019": 18.0, "hu_2019": 6.0, "major_2019": 3.0, "lf_2019": 2.0, "named_2020": 30.0, "hu_2020": 14.0, "major_2020": 7.0, "lf_2020": 11.0, "named_2021": 21.0, "hu_2021": 7.0, "major_2021": 4.0, "lf_2021": 4.0, "named_2022": 14.0, "hu_2022": 9.0, "major_2022": 3.0, "lf_2022": 5.0, "named_2023": 20.0, "hu_2023": 7.0, "major_2023": 3.0, "lf_2023": 2.0, "named_2024": 18.0, "hu_2024": 11.0, "major_2024": 5.0, "lf_2024": 8.0, "named_2025": 13.0, "hu_2025": 5.0, "major_2025": 4.0, "lf_2025": 1.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q366.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
