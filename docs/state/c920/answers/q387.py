"""Reprint the figures of question q387 of chain 920 from q387.csv alone.

And of natural gas: how many years would the proved reserves last at today's rate?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q387.py [q387.csv]
"""
import csv, os, sys

SPEC = [["val", "reserves_1977", "r1977"], ["val", "production_1977", "p1977"], ["ratio", "years_1977", "reserves_1977", "production_1977"], ["val", "reserves_1978", "r1978"], ["val", "production_1978", "p1978"], ["ratio", "years_1978", "reserves_1978", "production_1978"], ["val", "reserves_1979", "r1979"], ["val", "production_1979", "p1979"], ["ratio", "years_1979", "reserves_1979", "production_1979"], ["val", "reserves_1980", "r1980"], ["val", "production_1980", "p1980"], ["ratio", "years_1980", "reserves_1980", "production_1980"], ["val", "reserves_1981", "r1981"], ["val", "production_1981", "p1981"], ["ratio", "years_1981", "reserves_1981", "production_1981"], ["val", "reserves_1982", "r1982"], ["val", "production_1982", "p1982"], ["ratio", "years_1982", "reserves_1982", "production_1982"], ["val", "reserves_1983", "r1983"], ["val", "production_1983", "p1983"], ["ratio", "years_1983", "reserves_1983", "production_1983"], ["val", "reserves_1984", "r1984"], ["val", "production_1984", "p1984"], ["ratio", "years_1984", "reserves_1984", "production_1984"], ["val", "reserves_1985", "r1985"], ["val", "production_1985", "p1985"], ["ratio", "years_1985", "reserves_1985", "production_1985"], ["val", "reserves_1986", "r1986"], ["val", "production_1986", "p1986"], ["ratio", "years_1986", "reserves_1986", "production_1986"], ["val", "reserves_1987", "r1987"], ["val", "production_1987", "p1987"], ["ratio", "years_1987", "reserves_1987", "production_1987"], ["val", "reserves_1988", "r1988"], ["val", "production_1988", "p1988"], ["ratio", "years_1988", "reserves_1988", "production_1988"], ["val", "reserves_1989", "r1989"], ["val", "production_1989", "p1989"], ["ratio", "years_1989", "reserves_1989", "production_1989"], ["val", "reserves_1990", "r1990"], ["val", "production_1990", "p1990"], ["ratio", "years_1990", "reserves_1990", "production_1990"], ["val", "reserves_1991", "r1991"], ["val", "production_1991", "p1991"], ["ratio", "years_1991", "reserves_1991", "production_1991"], ["val", "reserves_1992", "r1992"], ["val", "production_1992", "p1992"], ["ratio", "years_1992", "reserves_1992", "production_1992"], ["val", "reserves_1993", "r1993"], ["val", "production_1993", "p1993"], ["ratio", "years_1993", "reserves_1993", "production_1993"], ["val", "reserves_1994", "r1994"], ["val", "production_1994", "p1994"], ["ratio", "years_1994", "reserves_1994", "production_1994"], ["val", "reserves_1995", "r1995"], ["val", "production_1995", "p1995"], ["ratio", "years_1995", "reserves_1995", "production_1995"], ["val", "reserves_1996", "r1996"], ["val", "production_1996", "p1996"], ["ratio", "years_1996", "reserves_1996", "production_1996"], ["val", "reserves_1997", "r1997"], ["val", "production_1997", "p1997"], ["ratio", "years_1997", "reserves_1997", "production_1997"], ["val", "reserves_1998", "r1998"], ["val", "production_1998", "p1998"], ["ratio", "years_1998", "reserves_1998", "production_1998"], ["val", "reserves_1999", "r1999"], ["val", "production_1999", "p1999"], ["ratio", "years_1999", "reserves_1999", "production_1999"], ["val", "reserves_2000", "r2000"], ["val", "production_2000", "p2000"], ["ratio", "years_2000", "reserves_2000", "production_2000"], ["val", "reserves_2001", "r2001"], ["val", "production_2001", "p2001"], ["ratio", "years_2001", "reserves_2001", "production_2001"], ["val", "reserves_2002", "r2002"], ["val", "production_2002", "p2002"], ["ratio", "years_2002", "reserves_2002", "production_2002"], ["val", "reserves_2003", "r2003"], ["val", "production_2003", "p2003"], ["ratio", "years_2003", "reserves_2003", "production_2003"], ["val", "reserves_2004", "r2004"], ["val", "production_2004", "p2004"], ["ratio", "years_2004", "reserves_2004", "production_2004"], ["val", "reserves_2005", "r2005"], ["val", "production_2005", "p2005"], ["ratio", "years_2005", "reserves_2005", "production_2005"], ["val", "reserves_2006", "r2006"], ["val", "production_2006", "p2006"], ["ratio", "years_2006", "reserves_2006", "production_2006"], ["val", "reserves_2007", "r2007"], ["val", "production_2007", "p2007"], ["ratio", "years_2007", "reserves_2007", "production_2007"], ["val", "reserves_2008", "r2008"], ["val", "production_2008", "p2008"], ["ratio", "years_2008", "reserves_2008", "production_2008"], ["val", "reserves_2009", "r2009"], ["val", "production_2009", "p2009"], ["ratio", "years_2009", "reserves_2009", "production_2009"], ["val", "reserves_2010", "r2010"], ["val", "production_2010", "p2010"], ["ratio", "years_2010", "reserves_2010", "production_2010"], ["val", "reserves_2011", "r2011"], ["val", "production_2011", "p2011"], ["ratio", "years_2011", "reserves_2011", "production_2011"], ["val", "reserves_2012", "r2012"], ["val", "production_2012", "p2012"], ["ratio", "years_2012", "reserves_2012", "production_2012"], ["val", "reserves_2013", "r2013"], ["val", "production_2013", "p2013"], ["ratio", "years_2013", "reserves_2013", "production_2013"], ["val", "reserves_2014", "r2014"], ["val", "production_2014", "p2014"], ["ratio", "years_2014", "reserves_2014", "production_2014"], ["val", "reserves_2015", "r2015"], ["val", "production_2015", "p2015"], ["ratio", "years_2015", "reserves_2015", "production_2015"], ["val", "reserves_2016", "r2016"], ["val", "production_2016", "p2016"], ["ratio", "years_2016", "reserves_2016", "production_2016"], ["val", "reserves_2017", "r2017"], ["val", "production_2017", "p2017"], ["ratio", "years_2017", "reserves_2017", "production_2017"], ["val", "reserves_2018", "r2018"], ["val", "production_2018", "p2018"], ["ratio", "years_2018", "reserves_2018", "production_2018"], ["val", "reserves_2019", "r2019"], ["val", "production_2019", "p2019"], ["ratio", "years_2019", "reserves_2019", "production_2019"], ["val", "reserves_2020", "r2020"], ["val", "production_2020", "p2020"], ["ratio", "years_2020", "reserves_2020", "production_2020"], ["val", "reserves_2021", "r2021"], ["val", "production_2021", "p2021"], ["ratio", "years_2021", "reserves_2021", "production_2021"]]
EXPECTED = {"reserves_1977": 207413.0, "production_1977": 18843.0, "years_1977": 11.007429814785331, "reserves_1978": 208033.0, "production_1978": 18805.0, "years_1978": 11.062642914118586, "reserves_1979": 200997.0, "production_1979": 19257.0, "years_1979": 10.437607103910267, "reserves_1980": 199021.0, "production_1980": 18699.0, "years_1980": 10.643403390555644, "reserves_1981": 201730.0, "production_1981": 18737.0, "years_1981": 10.766398035971607, "reserves_1982": 201512.0, "production_1982": 17506.0, "years_1982": 11.511024791500057, "reserves_1983": 200247.0, "production_1983": 15788.0, "years_1983": 12.68349379275399, "reserves_1984": 197463.0, "production_1984": 17193.0, "years_1984": 11.485081137672308, "reserves_1985": 193369.0, "production_1985": 15985.0, "years_1985": 12.096903346887707, "reserves_1986": 191586.0, "production_1986": 15610.0, "years_1986": 12.273286354900705, "reserves_1987": 187211.0, "production_1987": 16114.0, "years_1987": 11.617909892019362, "reserves_1988": 168024.0, "production_1988": 16670.0, "years_1988": 10.079424115176964, "reserves_1989": 167116.0, "production_1989": 16983.0, "years_1989": 9.840193134310782, "reserves_1990": 169346.0, "production_1990": 17233.0, "years_1990": 9.82684384610921, "reserves_1991": 167062.0, "production_1991": 17202.0, "years_1991": 9.71177770026741, "reserves_1992": 165015.0, "production_1992": 17423.0, "years_1992": 9.471101417666302, "reserves_1993": 162415.0, "production_1993": 17789.0, "years_1993": 9.13008038675586, "reserves_1994": 163837.0, "production_1994": 18322.0, "years_1994": 8.942091474729834, "reserves_1995": 165146.0, "production_1995": 17966.0, "years_1995": 9.192140710230435, "reserves_1996": 166474.0, "production_1996": 18861.0, "years_1996": 8.826361274587773, "reserves_1997": 167223.0, "production_1997": 19211.0, "years_1997": 8.704544271511113, "reserves_1998": 164041.0, "production_1998": 18720.0, "years_1998": 8.76287393162393, "reserves_1999": 167406.0, "production_1999": 18928.0, "years_1999": 8.844357565511412, "reserves_2000": 177427.0, "production_2000": 19219.0, "years_2000": 9.231853894583486, "reserves_2001": 183460.0, "production_2001": 19779.0, "years_2001": 9.275494211031903, "reserves_2002": 186946.0, "production_2002": 19353.0, "years_2002": 9.659794347129644, "reserves_2003": 189044.0, "production_2003": 19425.0, "years_2003": 9.731994851994852, "reserves_2004": 192513.0, "production_2004": 19168.0, "years_2004": 10.043457846410684, "reserves_2005": 204385.0, "production_2005": 18458.0, "years_2005": 11.07297648716004, "reserves_2006": 211085.0, "production_2006": 18545.0, "years_2006": 11.382313291992451, "reserves_2007": 237726.0, "production_2007": 19466.0, "years_2007": 12.212370286653652, "reserves_2008": 244656.0, "production_2008": 20523.0, "years_2008": 11.921064171904693, "reserves_2009": 272509.0, "production_2009": 21594.0, "years_2009": 12.619662869315551, "reserves_2010": 304625.0, "production_2010": 22239.0, "years_2010": 13.697783173703854, "reserves_2011": 334067.0, "production_2011": 23555.0, "years_2011": 14.182424113776268, "reserves_2012": 308036.0, "production_2012": 24912.0, "years_2012": 12.364964675658317, "reserves_2013": 338264.0, "production_2013": 25233.0, "years_2013": 13.405619625094122, "reserves_2014": 368704.0, "production_2014": 26611.0, "years_2014": 13.855322986734809, "reserves_2015": 307730.0, "production_2015": 27818.0, "years_2015": 11.06226184484866, "reserves_2016": 322234.0, "production_2016": 27558.0, "years_2016": 11.692938529646563, "reserves_2017": 438460.0, "production_2017": 28634.0, "years_2017": 15.312565481595307, "reserves_2018": 474821.0, "production_2018": 31988.0, "years_2018": 14.843722645992248, "reserves_2019": 465405.0, "production_2019": 34996.0, "years_2019": 13.298805577780318, "reserves_2020": 445299.0, "production_2020": 34523.0, "years_2020": 12.898618312429395, "reserves_2021": 589236.0, "production_2021": 35478.0, "years_2021": 16.60848976830712}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q387.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
