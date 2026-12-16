"""Reprint the figures of question q381 of chain 920 from q381.csv alone.

Were there more strong storms on the sun hitting the Earth this year than in the years before, the kind that bring the northern lights far south?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q381.py [q381.csv]
"""
import csv, os, sys

SPEC = [["count", "days_kp7_1932", "d1932"], ["count", "days_kp7_1933", "d1933"], ["count", "days_kp7_1936", "d1936"], ["count", "days_kp7_1937", "d1937"], ["count", "days_kp7_1938", "d1938"], ["count", "days_kp7_1939", "d1939"], ["count", "days_kp7_1940", "d1940"], ["count", "days_kp7_1941", "d1941"], ["count", "days_kp7_1942", "d1942"], ["count", "days_kp7_1943", "d1943"], ["count", "days_kp7_1944", "d1944"], ["count", "days_kp7_1945", "d1945"], ["count", "days_kp7_1946", "d1946"], ["count", "days_kp7_1947", "d1947"], ["count", "days_kp7_1948", "d1948"], ["count", "days_kp7_1949", "d1949"], ["count", "days_kp7_1950", "d1950"], ["count", "days_kp7_1951", "d1951"], ["count", "days_kp7_1952", "d1952"], ["count", "days_kp7_1953", "d1953"], ["count", "days_kp7_1954", "d1954"], ["count", "days_kp7_1955", "d1955"], ["count", "days_kp7_1956", "d1956"], ["count", "days_kp7_1957", "d1957"], ["count", "days_kp7_1958", "d1958"], ["count", "days_kp7_1959", "d1959"], ["count", "days_kp7_1960", "d1960"], ["count", "days_kp7_1961", "d1961"], ["count", "days_kp7_1962", "d1962"], ["count", "days_kp7_1963", "d1963"], ["count", "days_kp7_1964", "d1964"], ["count", "days_kp7_1965", "d1965"], ["count", "days_kp7_1966", "d1966"], ["count", "days_kp7_1967", "d1967"], ["count", "days_kp7_1968", "d1968"], ["count", "days_kp7_1969", "d1969"], ["count", "days_kp7_1970", "d1970"], ["count", "days_kp7_1971", "d1971"], ["count", "days_kp7_1972", "d1972"], ["count", "days_kp7_1973", "d1973"], ["count", "days_kp7_1974", "d1974"], ["count", "days_kp7_1975", "d1975"], ["count", "days_kp7_1976", "d1976"], ["count", "days_kp7_1977", "d1977"], ["count", "days_kp7_1978", "d1978"], ["count", "days_kp7_1979", "d1979"], ["count", "days_kp7_1980", "d1980"], ["count", "days_kp7_1981", "d1981"], ["count", "days_kp7_1982", "d1982"], ["count", "days_kp7_1983", "d1983"], ["count", "days_kp7_1984", "d1984"], ["count", "days_kp7_1985", "d1985"], ["count", "days_kp7_1986", "d1986"], ["count", "days_kp7_1987", "d1987"], ["count", "days_kp7_1988", "d1988"], ["count", "days_kp7_1989", "d1989"], ["count", "days_kp7_1990", "d1990"], ["count", "days_kp7_1991", "d1991"], ["count", "days_kp7_1992", "d1992"], ["count", "days_kp7_1993", "d1993"], ["count", "days_kp7_1994", "d1994"], ["count", "days_kp7_1995", "d1995"], ["count", "days_kp7_1996", "d1996"], ["count", "days_kp7_1997", "d1997"], ["count", "days_kp7_1998", "d1998"], ["count", "days_kp7_1999", "d1999"], ["count", "days_kp7_2000", "d2000"], ["count", "days_kp7_2001", "d2001"], ["count", "days_kp7_2002", "d2002"], ["count", "days_kp7_2003", "d2003"], ["count", "days_kp7_2004", "d2004"], ["count", "days_kp7_2005", "d2005"], ["count", "days_kp7_2006", "d2006"], ["count", "days_kp7_2010", "d2010"], ["count", "days_kp7_2011", "d2011"], ["count", "days_kp7_2012", "d2012"], ["count", "days_kp7_2013", "d2013"], ["count", "days_kp7_2015", "d2015"], ["count", "days_kp7_2017", "d2017"], ["count", "days_kp7_2018", "d2018"], ["count", "days_kp7_2021", "d2021"], ["count", "days_kp7_2023", "d2023"], ["count", "days_kp7_2024", "d2024"], ["count", "days_kp7_2025", "d2025"], ["count", "days_kp7_2026", "d2026"]]
EXPECTED = {"days_kp7_1932": 3.0, "days_kp7_1933": 1.0, "days_kp7_1936": 3.0, "days_kp7_1937": 10.0, "days_kp7_1938": 18.0, "days_kp7_1939": 17.0, "days_kp7_1940": 18.0, "days_kp7_1941": 11.0, "days_kp7_1942": 6.0, "days_kp7_1943": 7.0, "days_kp7_1944": 3.0, "days_kp7_1945": 3.0, "days_kp7_1946": 18.0, "days_kp7_1947": 17.0, "days_kp7_1948": 9.0, "days_kp7_1949": 16.0, "days_kp7_1950": 13.0, "days_kp7_1951": 21.0, "days_kp7_1952": 15.0, "days_kp7_1953": 5.0, "days_kp7_1954": 2.0, "days_kp7_1955": 4.0, "days_kp7_1956": 19.0, "days_kp7_1957": 25.0, "days_kp7_1958": 18.0, "days_kp7_1959": 20.0, "days_kp7_1960": 27.0, "days_kp7_1961": 14.0, "days_kp7_1962": 1.0, "days_kp7_1963": 10.0, "days_kp7_1964": 2.0, "days_kp7_1965": 2.0, "days_kp7_1966": 8.0, "days_kp7_1967": 9.0, "days_kp7_1968": 5.0, "days_kp7_1969": 9.0, "days_kp7_1970": 9.0, "days_kp7_1971": 2.0, "days_kp7_1972": 11.0, "days_kp7_1973": 12.0, "days_kp7_1974": 8.0, "days_kp7_1975": 2.0, "days_kp7_1976": 6.0, "days_kp7_1977": 4.0, "days_kp7_1978": 18.0, "days_kp7_1979": 9.0, "days_kp7_1980": 3.0, "days_kp7_1981": 12.0, "days_kp7_1982": 15.0, "days_kp7_1983": 10.0, "days_kp7_1984": 11.0, "days_kp7_1985": 6.0, "days_kp7_1986": 5.0, "days_kp7_1987": 1.0, "days_kp7_1988": 8.0, "days_kp7_1989": 13.0, "days_kp7_1990": 12.0, "days_kp7_1991": 27.0, "days_kp7_1992": 12.0, "days_kp7_1993": 6.0, "days_kp7_1994": 11.0, "days_kp7_1995": 2.0, "days_kp7_1996": 2.0, "days_kp7_1997": 4.0, "days_kp7_1998": 6.0, "days_kp7_1999": 5.0, "days_kp7_2000": 14.0, "days_kp7_2001": 14.0, "days_kp7_2002": 9.0, "days_kp7_2003": 10.0, "days_kp7_2004": 10.0, "days_kp7_2005": 15.0, "days_kp7_2006": 3.0, "days_kp7_2010": 1.0, "days_kp7_2011": 3.0, "days_kp7_2012": 2.0, "days_kp7_2013": 2.0, "days_kp7_2015": 6.0, "days_kp7_2017": 3.0, "days_kp7_2018": 1.0, "days_kp7_2021": 2.0, "days_kp7_2023": 5.0, "days_kp7_2024": 13.0, "days_kp7_2025": 8.0, "days_kp7_2026": 7.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q381.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
