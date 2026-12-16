"""Reprint the figures of question q362 of chain 920 from q362.csv alone.

How many billion-dollar weather disasters hit the US in 2025, against the 1980s?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q362.py [q362.csv]
"""
import csv, os, sys

SPEC = [["count", "n_1980", "y1980"], ["sum", "usd_1980", "y1980"], ["count", "n_1981", "y1981"], ["sum", "usd_1981", "y1981"], ["count", "n_1982", "y1982"], ["sum", "usd_1982", "y1982"], ["count", "n_1983", "y1983"], ["sum", "usd_1983", "y1983"], ["count", "n_1984", "y1984"], ["sum", "usd_1984", "y1984"], ["count", "n_1985", "y1985"], ["sum", "usd_1985", "y1985"], ["count", "n_1986", "y1986"], ["sum", "usd_1986", "y1986"], ["count", "n_1988", "y1988"], ["sum", "usd_1988", "y1988"], ["count", "n_1989", "y1989"], ["sum", "usd_1989", "y1989"], ["count", "n_1990", "y1990"], ["sum", "usd_1990", "y1990"], ["count", "n_1991", "y1991"], ["sum", "usd_1991", "y1991"], ["count", "n_1992", "y1992"], ["sum", "usd_1992", "y1992"], ["count", "n_1993", "y1993"], ["sum", "usd_1993", "y1993"], ["count", "n_1994", "y1994"], ["sum", "usd_1994", "y1994"], ["count", "n_1995", "y1995"], ["sum", "usd_1995", "y1995"], ["count", "n_1996", "y1996"], ["sum", "usd_1996", "y1996"], ["count", "n_1997", "y1997"], ["sum", "usd_1997", "y1997"], ["count", "n_1998", "y1998"], ["sum", "usd_1998", "y1998"], ["count", "n_1999", "y1999"], ["sum", "usd_1999", "y1999"], ["count", "n_2000", "y2000"], ["sum", "usd_2000", "y2000"], ["count", "n_2001", "y2001"], ["sum", "usd_2001", "y2001"], ["count", "n_2002", "y2002"], ["sum", "usd_2002", "y2002"], ["count", "n_2003", "y2003"], ["sum", "usd_2003", "y2003"], ["count", "n_2004", "y2004"], ["sum", "usd_2004", "y2004"], ["count", "n_2005", "y2005"], ["sum", "usd_2005", "y2005"], ["count", "n_2006", "y2006"], ["sum", "usd_2006", "y2006"], ["count", "n_2007", "y2007"], ["sum", "usd_2007", "y2007"], ["count", "n_2008", "y2008"], ["sum", "usd_2008", "y2008"], ["count", "n_2009", "y2009"], ["sum", "usd_2009", "y2009"], ["count", "n_2010", "y2010"], ["sum", "usd_2010", "y2010"], ["count", "n_2011", "y2011"], ["sum", "usd_2011", "y2011"], ["count", "n_2012", "y2012"], ["sum", "usd_2012", "y2012"], ["count", "n_2013", "y2013"], ["sum", "usd_2013", "y2013"], ["count", "n_2014", "y2014"], ["sum", "usd_2014", "y2014"], ["count", "n_2015", "y2015"], ["sum", "usd_2015", "y2015"], ["count", "n_2016", "y2016"], ["sum", "usd_2016", "y2016"], ["count", "n_2017", "y2017"], ["sum", "usd_2017", "y2017"], ["count", "n_2018", "y2018"], ["sum", "usd_2018", "y2018"], ["count", "n_2019", "y2019"], ["sum", "usd_2019", "y2019"], ["count", "n_2020", "y2020"], ["sum", "usd_2020", "y2020"], ["count", "n_2021", "y2021"], ["sum", "usd_2021", "y2021"], ["count", "n_2022", "y2022"], ["sum", "usd_2022", "y2022"], ["count", "n_2023", "y2023"], ["sum", "usd_2023", "y2023"], ["count", "n_2024", "y2024"], ["sum", "usd_2024", "y2024"], ["count", "n_1980s", "d1980s"], ["sum", "usd_1980s", "d1980s"], ["count", "n_2015_24", "d2015_24"], ["sum", "usd_2015_24", "d2015_24"]]
EXPECTED = {"n_1980": 3.0, "usd_1980": 45673800000.0, "n_1981": 2.0, "usd_1981": 3485500000.0, "n_1982": 5.0, "usd_1982": 15180700000.0, "n_1983": 4.0, "usd_1983": 26755500000.0, "n_1984": 2.0, "usd_1984": 3213800000.0, "n_1985": 7.0, "usd_1985": 22528600000.0, "n_1986": 3.0, "usd_1986": 7869600000.0, "n_1988": 1.0, "usd_1988": 54610400000.0, "n_1989": 6.0, "usd_1989": 40330600000.0, "n_1990": 4.0, "usd_1990": 14589400000.0, "n_1991": 4.0, "usd_1991": 19611000000.0, "n_1992": 7.0, "usd_1992": 80029800000.0, "n_1993": 5.0, "usd_1993": 65718900000.0, "n_1994": 6.0, "usd_1994": 16580800000.0, "n_1995": 7.0, "usd_1995": 35519500000.0, "n_1996": 5.0, "usd_1996": 23203600000.0, "n_1997": 4.0, "usd_1997": 17157300000.0, "n_1998": 10.0, "usd_1998": 38196900000.0, "n_1999": 5.0, "usd_1999": 24500000000.0, "n_2000": 5.0, "usd_2000": 15541700000.0, "n_2001": 3.0, "usd_2001": 21787000000.0, "n_2002": 6.0, "usd_2002": 27205100000.0, "n_2003": 7.0, "usd_2003": 38429800000.0, "n_2004": 6.0, "usd_2004": 92309700000.0, "n_2005": 6.0, "usd_2005": 268618200000.0, "n_2006": 8.0, "usd_2006": 25227500000.0, "n_2007": 5.0, "usd_2007": 18868500000.0, "n_2008": 12.0, "usd_2008": 94135200000.0, "n_2009": 9.0, "usd_2009": 19812800000.0, "n_2010": 7.0, "usd_2010": 20182000000.0, "n_2011": 18.0, "usd_2011": 97935900000.0, "n_2012": 11.0, "usd_2012": 158808300000.0, "n_2013": 10.0, "usd_2013": 32317500000.0, "n_2014": 10.0, "usd_2014": 25537600000.0, "n_2015": 11.0, "usd_2015": 30909400000.0, "n_2016": 15.0, "usd_2016": 61209900000.0, "n_2017": 19.0, "usd_2017": 395936200000.0, "n_2018": 16.0, "usd_2018": 116033900000.0, "n_2019": 14.0, "usd_2019": 55515500000.0, "n_2020": 22.0, "usd_2020": 120584700000.0, "n_2021": 20.0, "usd_2021": 164298800000.0, "n_2022": 19.0, "usd_2022": 188463400000.0, "n_2023": 27.0, "usd_2023": 90468600000.0, "n_2024": 27.0, "usd_2024": 182713600000.0, "n_1980s": 33.0, "usd_1980s": 219648500000.0, "n_2015_24": 190.0, "usd_2015_24": 1406134000000.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q362.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
