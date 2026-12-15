"""Reprint the figures of question q174 of chain 920 from q174.csv alone.

Did the US produce more natural gas in 2026 than in any year before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q174.py [q174.csv]
"""
import csv, os, sys

SPEC = [["sum", "y1973", "y1973"], ["sum", "y1974", "y1974"], ["sum", "y1975", "y1975"], ["sum", "y1976", "y1976"], ["sum", "y1977", "y1977"], ["sum", "y1978", "y1978"], ["sum", "y1979", "y1979"], ["sum", "y1980", "y1980"], ["sum", "y1981", "y1981"], ["sum", "y1982", "y1982"], ["sum", "y1983", "y1983"], ["sum", "y1984", "y1984"], ["sum", "y1985", "y1985"], ["sum", "y1986", "y1986"], ["sum", "y1987", "y1987"], ["sum", "y1988", "y1988"], ["sum", "y1989", "y1989"], ["sum", "y1990", "y1990"], ["sum", "y1991", "y1991"], ["sum", "y1992", "y1992"], ["sum", "y1993", "y1993"], ["sum", "y1994", "y1994"], ["sum", "y1995", "y1995"], ["sum", "y1996", "y1996"], ["sum", "y1997", "y1997"], ["sum", "y1998", "y1998"], ["sum", "y1999", "y1999"], ["sum", "y2000", "y2000"], ["sum", "y2001", "y2001"], ["sum", "y2002", "y2002"], ["sum", "y2003", "y2003"], ["sum", "y2004", "y2004"], ["sum", "y2005", "y2005"], ["sum", "y2006", "y2006"], ["sum", "y2007", "y2007"], ["sum", "y2008", "y2008"], ["sum", "y2009", "y2009"], ["sum", "y2010", "y2010"], ["sum", "y2011", "y2011"], ["sum", "y2012", "y2012"], ["sum", "y2013", "y2013"], ["sum", "y2014", "y2014"], ["sum", "y2015", "y2015"], ["sum", "y2016", "y2016"], ["sum", "y2017", "y2017"], ["sum", "y2018", "y2018"], ["sum", "y2019", "y2019"], ["sum", "y2020", "y2020"], ["sum", "y2021", "y2021"], ["sum", "y2022", "y2022"], ["sum", "y2023", "y2023"], ["sum", "y2024", "y2024"], ["sum", "y2025", "y2025"], ["sum", "y2026", "y2026"], ["pct", "pct25", "y2026", "y2025"], ["pct", "pct16", "y2026", "y2016"]]
EXPECTED = {"y1973": 14837.172, "y1974": 14297.088, "y1975": 13196.425, "y1976": 13043.76, "y1977": 13159.669, "y1978": 13117.587, "y1979": 13323.029, "y1980": 13321.584, "y1981": 13261.651, "y1982": 12505.62, "y1983": 11140.365, "y1984": 12073.835, "y1985": 11308.57, "y1986": 11018.631, "y1987": 11354.499, "y1988": 11753.153, "y1989": 11932.333, "y1990": 12170.402, "y1991": 12015.427, "y1992": 12131.066, "y1993": 12232.182, "y1994": 12841.005000000001, "y1995": 12657.849, "y1996": 12907.235, "y1997": 12941.256, "y1998": 13240.275, "y1999": 12888.397, "y2000": 13045.373, "y2001": 13458.913, "y2002": 12995.572, "y2003": 13119.837, "y2004": 12837.822, "y2005": 12689.822, "y2006": 12560.279, "y2007": 13030.608, "y2008": 13938.389, "y2009": 14197.568, "y2010": 14309.823, "y2011": 15307.002, "y2012": 16319.324999999999, "y2013": 16466.897, "y2014": 17547.358, "y2015": 18682.919, "y2016": 18519.518, "y2017": 18418.687, "y2018": 20660.639, "y2019": 23011.72, "y2020": 23467.432, "y2021": 23460.224, "y2022": 24724.964, "y2023": 25809.585, "y2024": 25974.895, "y2025": 26877.68, "y2026": 28147.417999999998, "pct25": 4.724135416449626, "pct16": 51.98785411153788}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q174.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
