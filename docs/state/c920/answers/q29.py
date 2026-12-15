"""Reprint the figures of question q29 of chain 920 from q29.csv alone.

Is gasoline cheaper over the whole year than last year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q29.py [q29.csv]
"""
import csv, os, sys

SPEC = [["mean", "mean_1991", "y1991"], ["mean", "mean_1992", "y1992"], ["mean", "mean_1993", "y1993"], ["mean", "mean_1994", "y1994"], ["mean", "mean_1995", "y1995"], ["mean", "mean_1996", "y1996"], ["mean", "mean_1997", "y1997"], ["mean", "mean_1998", "y1998"], ["mean", "mean_1999", "y1999"], ["mean", "mean_2000", "y2000"], ["mean", "mean_2001", "y2001"], ["mean", "mean_2002", "y2002"], ["mean", "mean_2003", "y2003"], ["mean", "mean_2004", "y2004"], ["mean", "mean_2005", "y2005"], ["mean", "mean_2006", "y2006"], ["mean", "mean_2007", "y2007"], ["mean", "mean_2008", "y2008"], ["mean", "mean_2009", "y2009"], ["mean", "mean_2010", "y2010"], ["mean", "mean_2011", "y2011"], ["mean", "mean_2012", "y2012"], ["mean", "mean_2013", "y2013"], ["mean", "mean_2014", "y2014"], ["mean", "mean_2015", "y2015"], ["mean", "mean_2016", "y2016"], ["mean", "mean_2017", "y2017"], ["mean", "mean_2018", "y2018"], ["mean", "mean_2019", "y2019"], ["mean", "mean_2020", "y2020"], ["mean", "mean_2021", "y2021"], ["mean", "mean_2022", "y2022"], ["mean", "mean_2023", "y2023"], ["mean", "mean_2024", "y2024"], ["mean", "mean_2025", "y2025"], ["mean", "mean_2026", "y2026"], ["diff", "2026_minus_2025", "mean_2026", "mean_2025"], ["pct", "2026_vs_2025_pct", "mean_2026", "mean_2025"]]
EXPECTED = {"mean_1991": 1.100521739130435, "mean_1992": 1.0872857142857144, "mean_1993": 1.0710204081632653, "mean_1994": 1.0739387755102041, "mean_1995": 1.1131020408163266, "mean_1996": 1.1962448979591838, "mean_1997": 1.203795918367347, "mean_1998": 1.0350204081632652, "mean_1999": 1.1274489795918368, "mean_2000": 1.487204081632653, "mean_2001": 1.4477755102040817, "mean_2002": 1.3406041666666668, "mean_2003": 1.5663061224489796, "mean_2004": 1.8543265306122447, "mean_2005": 2.2749183673469386, "mean_2006": 2.5878367346938775, "mean_2007": 2.7789591836734697, "mean_2008": 3.343734693877551, "mean_2009": 2.3377142857142856, "mean_2010": 2.7680204081632653, "mean_2011": 3.537142857142857, "mean_2012": 3.645204081632653, "mean_2013": 3.5238125, "mean_2014": 3.415163265306122, "mean_2015": 2.4535102040816326, "mean_2016": 2.1355102040816325, "mean_2017": 2.4112857142857145, "mean_2018": 2.7491020408163265, "mean_2019": 2.6083958333333332, "mean_2020": 2.165020408163265, "mean_2021": 2.990142857142857, "mean_2022": 4.000326530612245, "mean_2023": 3.544163265306122, "mean_2024": 3.3275510204081633, "mean_2025": 3.1126938775510204, "mean_2026": 3.854428571428571, "2026_minus_2025": 0.7417346938775506, "2026_vs_2025_pct": 23.82934920863875}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q29.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
