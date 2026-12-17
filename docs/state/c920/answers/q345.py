"""Reprint the figures of question q345 of chain 920 from q345.csv alone.

How much more CO2 is in the air this December than in the year I was born, 1990?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q345.py [q345.csv]
"""
import csv, os, sys

SPEC = [["mean", "yr_1959", "y1959"], ["mean", "yr_1960", "y1960"], ["mean", "yr_1961", "y1961"], ["mean", "yr_1962", "y1962"], ["mean", "yr_1963", "y1963"], ["mean", "yr_1965", "y1965"], ["mean", "yr_1966", "y1966"], ["mean", "yr_1967", "y1967"], ["mean", "yr_1968", "y1968"], ["mean", "yr_1969", "y1969"], ["mean", "yr_1970", "y1970"], ["mean", "yr_1971", "y1971"], ["mean", "yr_1972", "y1972"], ["mean", "yr_1973", "y1973"], ["mean", "yr_1974", "y1974"], ["mean", "yr_1975", "y1975"], ["mean", "yr_1976", "y1976"], ["mean", "yr_1977", "y1977"], ["mean", "yr_1978", "y1978"], ["mean", "yr_1979", "y1979"], ["mean", "yr_1980", "y1980"], ["mean", "yr_1981", "y1981"], ["mean", "yr_1982", "y1982"], ["mean", "yr_1983", "y1983"], ["mean", "yr_1984", "y1984"], ["mean", "yr_1985", "y1985"], ["mean", "yr_1986", "y1986"], ["mean", "yr_1987", "y1987"], ["mean", "yr_1988", "y1988"], ["mean", "yr_1989", "y1989"], ["mean", "yr_1990", "y1990"], ["mean", "yr_1991", "y1991"], ["mean", "yr_1992", "y1992"], ["mean", "yr_1993", "y1993"], ["mean", "yr_1994", "y1994"], ["mean", "yr_1995", "y1995"], ["mean", "yr_1996", "y1996"], ["mean", "yr_1997", "y1997"], ["mean", "yr_1998", "y1998"], ["mean", "yr_1999", "y1999"], ["mean", "yr_2000", "y2000"], ["mean", "yr_2001", "y2001"], ["mean", "yr_2002", "y2002"], ["mean", "yr_2003", "y2003"], ["mean", "yr_2004", "y2004"], ["mean", "yr_2005", "y2005"], ["mean", "yr_2006", "y2006"], ["mean", "yr_2007", "y2007"], ["mean", "yr_2008", "y2008"], ["mean", "yr_2009", "y2009"], ["mean", "yr_2010", "y2010"], ["mean", "yr_2011", "y2011"], ["mean", "yr_2012", "y2012"], ["mean", "yr_2013", "y2013"], ["mean", "yr_2014", "y2014"], ["mean", "yr_2015", "y2015"], ["mean", "yr_2016", "y2016"], ["mean", "yr_2017", "y2017"], ["mean", "yr_2018", "y2018"], ["mean", "yr_2019", "y2019"], ["mean", "yr_2020", "y2020"], ["mean", "yr_2021", "y2021"], ["mean", "yr_2022", "y2022"], ["mean", "yr_2023", "y2023"], ["mean", "yr_2024", "y2024"], ["mean", "yr_2025", "y2025"], ["val", "m_1959", "m1959"], ["val", "m_1990", "m1990"], ["val", "m_2026", "m2026"], ["diff", "now_vs_1990", "m_2026", "m_1990"], ["pct", "now_vs_1990_pct", "m_2026", "m_1990"]]
EXPECTED = {"yr_1959": 315.97999999999996, "yr_1960": 316.90833333333336, "yr_1961": 317.6433333333334, "yr_1962": 318.45416666666665, "yr_1963": 318.99083333333334, "yr_1965": 320.0366666666667, "yr_1966": 321.3675, "yr_1967": 322.18, "yr_1968": 323.05, "yr_1969": 324.62166666666667, "yr_1970": 325.6816666666667, "yr_1971": 326.31916666666666, "yr_1972": 327.45666666666665, "yr_1973": 329.68333333333334, "yr_1974": 330.25, "yr_1975": 331.16083333333336, "yr_1976": 332.1616666666667, "yr_1977": 333.9108333333333, "yr_1978": 335.515, "yr_1979": 336.86083333333335, "yr_1980": 338.7, "yr_1981": 339.95166666666665, "yr_1982": 341.1508333333333, "yr_1983": 342.79833333333335, "yr_1984": 344.4975, "yr_1985": 345.89000000000004, "yr_1986": 347.13416666666666, "yr_1987": 348.8566666666666, "yr_1988": 351.2416666666666, "yr_1989": 352.7066666666667, "yr_1990": 353.9916666666666, "yr_1991": 355.3933333333334, "yr_1992": 356.175, "yr_1993": 356.8475, "yr_1994": 358.71333333333337, "yr_1995": 360.7275, "yr_1996": 362.5108333333333, "yr_1997": 363.6483333333333, "yr_1998": 366.52500000000003, "yr_1999": 368.21416666666664, "yr_2000": 369.38416666666666, "yr_2001": 370.9391666666667, "yr_2002": 373.0233333333333, "yr_2003": 375.5725, "yr_2004": 377.30833333333334, "yr_2005": 379.56749999999994, "yr_2006": 381.77416666666664, "yr_2007": 383.5625, "yr_2008": 385.41833333333335, "yr_2009": 387.3441666666667, "yr_2010": 389.91333333333336, "yr_2011": 391.69416666666666, "yr_2012": 393.9483333333333, "yr_2013": 396.64916666666664, "yr_2014": 398.705, "yr_2015": 400.8666666666666, "yr_2016": 404.2091666666667, "yr_2017": 406.5158333333333, "yr_2018": 408.5275, "yr_2019": 411.4241666666667, "yr_2020": 413.9475, "yr_2021": 416.1133333333333, "yr_2022": 418.2175, "yr_2023": 420.7733333333333, "yr_2024": 424.3475, "yr_2025": 427.0291666666667, "m_1959": 313.84, "m_1990": 350.77, "m_2026": 425.61, "now_vs_1990": 74.84000000000003, "now_vs_1990_pct": 21.335918122986584}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q345.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
