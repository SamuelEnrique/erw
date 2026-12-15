"""Reprint the figures of question q50 of chain 920 from q50.csv alone.

Did diesel get dearer or cheaper this year, and did it move as gasoline did?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q50.py [q50.csv]
"""
import csv, os, sys

SPEC = [["mean", "dsl_1995", "dsl_1995"], ["mean", "dsl_1996", "dsl_1996"], ["mean", "dsl_1997", "dsl_1997"], ["mean", "dsl_1998", "dsl_1998"], ["mean", "dsl_1999", "dsl_1999"], ["mean", "dsl_2000", "dsl_2000"], ["mean", "dsl_2001", "dsl_2001"], ["mean", "dsl_2002", "dsl_2002"], ["mean", "dsl_2003", "dsl_2003"], ["mean", "dsl_2004", "dsl_2004"], ["mean", "dsl_2005", "dsl_2005"], ["mean", "dsl_2006", "dsl_2006"], ["mean", "dsl_2007", "dsl_2007"], ["mean", "dsl_2008", "dsl_2008"], ["mean", "dsl_2009", "dsl_2009"], ["mean", "dsl_2010", "dsl_2010"], ["mean", "dsl_2011", "dsl_2011"], ["mean", "dsl_2012", "dsl_2012"], ["mean", "dsl_2013", "dsl_2013"], ["mean", "dsl_2014", "dsl_2014"], ["mean", "dsl_2015", "dsl_2015"], ["mean", "dsl_2016", "dsl_2016"], ["mean", "dsl_2017", "dsl_2017"], ["mean", "dsl_2018", "dsl_2018"], ["mean", "dsl_2019", "dsl_2019"], ["mean", "dsl_2020", "dsl_2020"], ["mean", "dsl_2021", "dsl_2021"], ["mean", "dsl_2022", "dsl_2022"], ["mean", "dsl_2023", "dsl_2023"], ["mean", "dsl_2024", "dsl_2024"], ["mean", "dsl_2025", "dsl_2025"], ["mean", "dsl_2026", "dsl_2026"], ["mean", "gas_2026", "gas_2026"], ["mean", "gas_2025", "gas_2025"], ["pct", "dsl_pct", "dsl_2026", "dsl_2025"], ["pct", "gas_pct", "gas_2026", "gas_2025"]]
EXPECTED = {"dsl_1995": 1.1077755102040816, "dsl_1996": 1.2295510204081632, "dsl_1997": 1.2009183673469388, "dsl_1998": 1.0484897959183672, "dsl_1999": 1.1100816326530611, "dsl_2000": 1.487408163265306, "dsl_2001": 1.4201632653061222, "dsl_2002": 1.3110816326530612, "dsl_2003": 1.5100612244897957, "dsl_2004": 1.7989591836734693, "dsl_2005": 2.3986326530612243, "dsl_2006": 2.710795918367347, "dsl_2007": 2.8496122448979593, "dsl_2008": 3.890591836734694, "dsl_2009": 2.450918367346939, "dsl_2010": 2.975265306122449, "dsl_2011": 3.8398367346938773, "dsl_2012": 3.96965306122449, "dsl_2013": 3.924142857142857, "dsl_2014": 3.856489795918367, "dsl_2015": 2.7323673469387755, "dsl_2016": 2.290714285714286, "dsl_2017": 2.6344489795918364, "dsl_2018": 3.1838367346938776, "dsl_2019": 3.056061224489796, "dsl_2020": 2.547530612244898, "dsl_2021": 3.2657346938775507, "dsl_2022": 5.010979591836735, "dsl_2023": 4.231408163265306, "dsl_2024": 3.7822244897959187, "dsl_2025": 3.6668367346938777, "dsl_2026": 5.208469387755102, "gas_2026": 3.854428571428571, "gas_2025": 3.1126938775510204, "dsl_pct": 42.04257687491302, "gas_pct": 23.82934920863875}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q50.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
