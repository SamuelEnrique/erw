"""Reprint the figures of question q242 of chain 920 from q242.csv alone.

How much more natural gas does a home burn in January than in July?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q242.py [q242.csv]
"""
import csv, os, sys

SPEC = [["val", "jan_2001", "jan2001"], ["val", "jul_2001", "jul2001"], ["ratio", "jan_over_jul_2001", "jan_2001", "jul_2001"], ["val", "jan_2002", "jan2002"], ["val", "jul_2002", "jul2002"], ["ratio", "jan_over_jul_2002", "jan_2002", "jul_2002"], ["val", "jan_2003", "jan2003"], ["val", "jul_2003", "jul2003"], ["ratio", "jan_over_jul_2003", "jan_2003", "jul_2003"], ["val", "jan_2004", "jan2004"], ["val", "jul_2004", "jul2004"], ["ratio", "jan_over_jul_2004", "jan_2004", "jul_2004"], ["val", "jan_2005", "jan2005"], ["val", "jul_2005", "jul2005"], ["ratio", "jan_over_jul_2005", "jan_2005", "jul_2005"], ["val", "jan_2006", "jan2006"], ["val", "jul_2006", "jul2006"], ["ratio", "jan_over_jul_2006", "jan_2006", "jul_2006"], ["val", "jan_2007", "jan2007"], ["val", "jul_2007", "jul2007"], ["ratio", "jan_over_jul_2007", "jan_2007", "jul_2007"], ["val", "jan_2008", "jan2008"], ["val", "jul_2008", "jul2008"], ["ratio", "jan_over_jul_2008", "jan_2008", "jul_2008"], ["val", "jan_2009", "jan2009"], ["val", "jul_2009", "jul2009"], ["ratio", "jan_over_jul_2009", "jan_2009", "jul_2009"], ["val", "jan_2010", "jan2010"], ["val", "jul_2010", "jul2010"], ["ratio", "jan_over_jul_2010", "jan_2010", "jul_2010"], ["val", "jan_2011", "jan2011"], ["val", "jul_2011", "jul2011"], ["ratio", "jan_over_jul_2011", "jan_2011", "jul_2011"], ["val", "jan_2012", "jan2012"], ["val", "jul_2012", "jul2012"], ["ratio", "jan_over_jul_2012", "jan_2012", "jul_2012"], ["val", "jan_2013", "jan2013"], ["val", "jul_2013", "jul2013"], ["ratio", "jan_over_jul_2013", "jan_2013", "jul_2013"], ["val", "jan_2014", "jan2014"], ["val", "jul_2014", "jul2014"], ["ratio", "jan_over_jul_2014", "jan_2014", "jul_2014"], ["val", "jan_2015", "jan2015"], ["val", "jul_2015", "jul2015"], ["ratio", "jan_over_jul_2015", "jan_2015", "jul_2015"], ["val", "jan_2016", "jan2016"], ["val", "jul_2016", "jul2016"], ["ratio", "jan_over_jul_2016", "jan_2016", "jul_2016"], ["val", "jan_2017", "jan2017"], ["val", "jul_2017", "jul2017"], ["ratio", "jan_over_jul_2017", "jan_2017", "jul_2017"], ["val", "jan_2018", "jan2018"], ["val", "jul_2018", "jul2018"], ["ratio", "jan_over_jul_2018", "jan_2018", "jul_2018"], ["val", "jan_2019", "jan2019"], ["val", "jul_2019", "jul2019"], ["ratio", "jan_over_jul_2019", "jan_2019", "jul_2019"], ["val", "jan_2020", "jan2020"], ["val", "jul_2020", "jul2020"], ["ratio", "jan_over_jul_2020", "jan_2020", "jul_2020"], ["val", "jan_2021", "jan2021"], ["val", "jul_2021", "jul2021"], ["ratio", "jan_over_jul_2021", "jan_2021", "jul_2021"], ["val", "jan_2022", "jan2022"], ["val", "jul_2022", "jul2022"], ["ratio", "jan_over_jul_2022", "jan_2022", "jul_2022"], ["val", "jan_2023", "jan2023"], ["val", "jul_2023", "jul2023"], ["ratio", "jan_over_jul_2023", "jan_2023", "jul_2023"], ["val", "jan_2024", "jan2024"], ["val", "jul_2024", "jul2024"], ["ratio", "jan_over_jul_2024", "jan_2024", "jul_2024"], ["val", "jan_2025", "jan2025"], ["val", "jul_2025", "jul2025"], ["ratio", "jan_over_jul_2025", "jan_2025", "jul_2025"], ["val", "jan_2026", "jan2026"], ["val", "jul_2026", "jul2026"], ["ratio", "jan_over_jul_2026", "jan_2026", "jul_2026"], ["sum", "year_2025", "y2025"], ["share", "jan25_share_of_year", "jan_2025", "year_2025"], ["share", "jul25_share_of_year", "jul_2025", "year_2025"], ["val", "consumers", "cons"], ["scale", "jan26_mcf", "jan_2026", 1000], ["ratio", "jan26_mcf_home", "jan26_mcf", "consumers"], ["scale", "jul26_mcf", "jul_2026", 1000], ["ratio", "jul26_mcf_home", "jul26_mcf", "consumers"]]
EXPECTED = {"jan_2001": 976677.0, "jul_2001": 123777.0, "jan_over_jul_2001": 7.8906178046002085, "jan_2002": 815227.0, "jul_2002": 125065.0, "jan_over_jul_2002": 6.518426418262504, "jan_2003": 945975.0, "jul_2003": 126624.0, "jan_over_jul_2003": 7.470740144048522, "jan_2004": 962910.0, "jul_2004": 124882.0, "jan_over_jul_2004": 7.710558767476498, "jan_2005": 892345.0, "jul_2005": 122282.0, "jan_over_jul_2005": 7.29743543612306, "jan_2006": 713698.0, "jul_2006": 115586.0, "jan_over_jul_2006": 6.174605921132317, "jan_2007": 803075.0, "jul_2007": 117616.0, "jan_over_jul_2007": 6.827940076180112, "jan_2008": 883643.0, "jul_2008": 118416.0, "jan_over_jul_2008": 7.462192609106878, "jan_2009": 947740.0, "jul_2009": 118624.0, "jan_over_jul_2009": 7.989445643377394, "jan_2010": 932605.0, "jul_2010": 111307.0, "jan_over_jul_2010": 8.37867339879792, "jan_2011": 969775.0, "jul_2011": 114187.0, "jan_over_jul_2011": 8.492866963840017, "jan_2012": 794368.0, "jul_2012": 107517.0, "jan_over_jul_2012": 7.388301384897272, "jan_2013": 872291.0, "jul_2013": 111509.0, "jan_over_jul_2013": 7.822606247029388, "jan_2014": 1037197.0, "jul_2014": 112785.0, "jan_over_jul_2014": 9.19623176840892, "jan_2015": 937954.0, "jul_2015": 108160.0, "jan_over_jul_2015": 8.67191198224852, "jan_2016": 878936.0, "jul_2016": 106420.0, "jan_over_jul_2016": 8.25912422476978, "jan_2017": 830917.0, "jul_2017": 107443.0, "jan_over_jul_2017": 7.733561050975866, "jan_2018": 981276.0, "jul_2018": 105918.0, "jan_over_jul_2018": 9.264487622500425, "jan_2019": 953787.0, "jul_2019": 111761.0, "jan_over_jul_2019": 8.534166659210278, "jan_2020": 824885.0, "jul_2020": 118141.0, "jan_over_jul_2020": 6.982207700967488, "jan_2021": 895265.0, "jul_2021": 112879.0, "jan_over_jul_2021": 7.931191807156336, "jan_2022": 957545.0, "jul_2022": 110237.0, "jan_over_jul_2022": 8.686239647305351, "jan_2023": 807778.0, "jul_2023": 112572.0, "jan_over_jul_2023": 7.1756564687488895, "jan_2024": 933667.0, "jul_2024": 107427.0, "jan_over_jul_2024": 8.69117633369637, "jan_2025": 1036216.0, "jul_2025": 110844.0, "jan_over_jul_2025": 9.348417595900544, "jan_2026": 974032.0, "jul_2026": 110798.0, "jan_over_jul_2026": 8.791061210491165, "year_2025": 4842571.0, "jan25_share_of_year": 21.398054876221742, "jul25_share_of_year": 2.2889494031166504, "consumers": 73719064.0, "jan26_mcf": 974032000.0, "jan26_mcf_home": 13.212755929728027, "jul26_mcf": 110798000.0, "jul26_mcf_home": 1.5029762179291912}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q242.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
