"""Reprint the figures of question q152 of chain 920 from q152.csv alone.

Did the country mine more coal this year than last, and against its peak?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q152.py [q152.csv]
"""
import csv, os, sys

SPEC = [["sum", "c1973", "c1973"], ["sum", "c1974", "c1974"], ["sum", "c1975", "c1975"], ["sum", "c1976", "c1976"], ["sum", "c1977", "c1977"], ["sum", "c1978", "c1978"], ["sum", "c1979", "c1979"], ["sum", "c1980", "c1980"], ["sum", "c1981", "c1981"], ["sum", "c1982", "c1982"], ["sum", "c1983", "c1983"], ["sum", "c1984", "c1984"], ["sum", "c1985", "c1985"], ["sum", "c1986", "c1986"], ["sum", "c1987", "c1987"], ["sum", "c1988", "c1988"], ["sum", "c1989", "c1989"], ["sum", "c1990", "c1990"], ["sum", "c1991", "c1991"], ["sum", "c1992", "c1992"], ["sum", "c1993", "c1993"], ["sum", "c1994", "c1994"], ["sum", "c1995", "c1995"], ["sum", "c1996", "c1996"], ["sum", "c1997", "c1997"], ["sum", "c1998", "c1998"], ["sum", "c1999", "c1999"], ["sum", "c2000", "c2000"], ["sum", "c2001", "c2001"], ["sum", "c2002", "c2002"], ["sum", "c2003", "c2003"], ["sum", "c2004", "c2004"], ["sum", "c2005", "c2005"], ["sum", "c2006", "c2006"], ["sum", "c2007", "c2007"], ["sum", "c2008", "c2008"], ["sum", "c2009", "c2009"], ["sum", "c2010", "c2010"], ["sum", "c2011", "c2011"], ["sum", "c2012", "c2012"], ["sum", "c2013", "c2013"], ["sum", "c2014", "c2014"], ["sum", "c2015", "c2015"], ["sum", "c2016", "c2016"], ["sum", "c2017", "c2017"], ["sum", "c2018", "c2018"], ["sum", "c2019", "c2019"], ["sum", "c2020", "c2020"], ["sum", "c2021", "c2021"], ["sum", "c2022", "c2022"], ["sum", "c2023", "c2023"], ["sum", "c2024", "c2024"], ["sum", "c2025", "c2025"], ["sum", "c2026", "c2026"], ["pct", "pct25", "c2026", "c2025"], ["pct", "pct08", "c2026", "c2008"]]
EXPECTED = {"c1973": 9236.067000000001, "c1974": 9704.012999999999, "c1975": 9780.202, "c1976": 10198.199, "c1977": 10348.251, "c1978": 9056.516, "c1979": 11422.642, "c1980": 12279.296, "c1981": 11240.489, "c1982": 12723.309000000001, "c1983": 11194.213, "c1984": 13623.064, "c1985": 12908.712, "c1986": 12969.523, "c1987": 12966.921, "c1988": 13564.323, "c1989": 14029.461, "c1990": 15079.986, "c1991": 14364.345, "c1992": 14442.378, "c1993": 13427.99, "c1994": 14700.255000000001, "c1995": 14681.372, "c1996": 15156.101, "c1997": 15465.091, "c1998": 15908.18, "c1999": 15484.894, "c2000": 15182.792, "c2001": 15722.32, "c2002": 15116.416, "c2003": 14653.293, "c2004": 15146.298999999999, "c2005": 15455.743, "c2006": 15901.346, "c2007": 15678.374, "c2008": 15732.601999999999, "c2009": 14620.573, "c2010": 14530.850999999999, "c2011": 14579.463, "c2012": 13934.689, "c2013": 13464.122, "c2014": 13451.351, "c2015": 12245.324, "c2016": 9353.314, "c2017": 10446.994999999999, "c2018": 10177.337, "c2019": 9741.122, "c2020": 7118.339, "c2021": 7657.763, "c2022": 8044.681, "c2023": 7898.812, "c2024": 6998.9310000000005, "c2025": 7260.941, "c2026": 7104.068, "pct25": -2.160505091557685, "pct08": -54.84492647815027}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q152.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
