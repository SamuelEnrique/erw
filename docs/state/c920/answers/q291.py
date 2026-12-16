"""Reprint the figures of question q291 of chain 920 from q291.csv alone.

In how many years since 2001 did American homes buy less electricity than the year before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q291.py [q291.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_2001", "s2001"], ["sum", "mwh_2002", "s2002"], ["sum", "mwh_2003", "s2003"], ["sum", "mwh_2004", "s2004"], ["sum", "mwh_2005", "s2005"], ["sum", "mwh_2006", "s2006"], ["sum", "mwh_2007", "s2007"], ["sum", "mwh_2008", "s2008"], ["sum", "mwh_2009", "s2009"], ["sum", "mwh_2010", "s2010"], ["sum", "mwh_2011", "s2011"], ["sum", "mwh_2012", "s2012"], ["sum", "mwh_2013", "s2013"], ["sum", "mwh_2014", "s2014"], ["sum", "mwh_2015", "s2015"], ["sum", "mwh_2016", "s2016"], ["sum", "mwh_2017", "s2017"], ["sum", "mwh_2018", "s2018"], ["sum", "mwh_2019", "s2019"], ["sum", "mwh_2020", "s2020"], ["sum", "mwh_2021", "s2021"], ["sum", "mwh_2022", "s2022"], ["sum", "mwh_2023", "s2023"], ["sum", "mwh_2024", "s2024"], ["sum", "mwh_2025", "s2025"], ["pct", "chg_2002", "mwh_2002", "mwh_2001"], ["pct", "chg_2003", "mwh_2003", "mwh_2002"], ["pct", "chg_2004", "mwh_2004", "mwh_2003"], ["pct", "chg_2005", "mwh_2005", "mwh_2004"], ["pct", "chg_2006", "mwh_2006", "mwh_2005"], ["pct", "chg_2007", "mwh_2007", "mwh_2006"], ["pct", "chg_2008", "mwh_2008", "mwh_2007"], ["pct", "chg_2009", "mwh_2009", "mwh_2008"], ["pct", "chg_2010", "mwh_2010", "mwh_2009"], ["pct", "chg_2011", "mwh_2011", "mwh_2010"], ["pct", "chg_2012", "mwh_2012", "mwh_2011"], ["pct", "chg_2013", "mwh_2013", "mwh_2012"], ["pct", "chg_2014", "mwh_2014", "mwh_2013"], ["pct", "chg_2015", "mwh_2015", "mwh_2014"], ["pct", "chg_2016", "mwh_2016", "mwh_2015"], ["pct", "chg_2017", "mwh_2017", "mwh_2016"], ["pct", "chg_2018", "mwh_2018", "mwh_2017"], ["pct", "chg_2019", "mwh_2019", "mwh_2018"], ["pct", "chg_2020", "mwh_2020", "mwh_2019"], ["pct", "chg_2021", "mwh_2021", "mwh_2020"], ["pct", "chg_2022", "mwh_2022", "mwh_2021"], ["pct", "chg_2023", "mwh_2023", "mwh_2022"], ["pct", "chg_2024", "mwh_2024", "mwh_2023"], ["pct", "chg_2025", "mwh_2025", "mwh_2024"], ["sum", "mwh_2026p", "s26p"], ["sum", "mwh_2025p", "s25p"], ["pct", "chg_2026p", "mwh_2026p", "mwh_2025p"], ["pct", "chg_all", "mwh_2025", "mwh_2001"]]
EXPECTED = {"mwh_2001": 1201606592.99, "mwh_2002": 1265179869.0, "mwh_2003": 1275823910.0, "mwh_2004": 1291981578.0, "mwh_2005": 1359227107.01, "mwh_2006": 1351520036.0, "mwh_2007": 1392240996.01, "mwh_2008": 1380661744.95, "mwh_2009": 1364758152.98, "mwh_2010": 1445708402.93, "mwh_2011": 1422801093.0, "mwh_2012": 1374514707.97, "mwh_2013": 1394812128.93, "mwh_2014": 1407208311.0, "mwh_2015": 1404096498.74, "mwh_2016": 1411058153.0, "mwh_2017": 1378647742.1, "mwh_2018": 1469093058.95, "mwh_2019": 1440288909.0, "mwh_2020": 1464605045.79, "mwh_2021": 1470486882.06, "mwh_2022": 1509233162.35, "mwh_2023": 1450025183.91, "mwh_2024": 1482873585.88, "mwh_2025": 1519150969.1, "chg_2002": 5.290689680039828, "chg_2003": 0.8413065415286081, "chg_2004": 1.2664496936728442, "chg_2005": 5.2048365205095815, "chg_2006": -0.5670186365657304, "chg_2007": 3.012974941201696, "chg_2008": -0.831698757124999, "chg_2009": -1.1518818442076806, "chg_2010": 5.93147216400518, "chg_2011": -1.5845041699677487, "chg_2012": -3.393755126247988, "chg_2013": 1.4766972548425406, "chg_2014": 0.8887348921685634, "chg_2015": -0.22113373234617928, "chg_2016": 0.4958102428321176, "chg_2017": -2.2968869731621933, "chg_2018": 6.560437020136201, "chg_2019": -1.9606756545829107, "chg_2020": 1.6882818883110495, "chg_2021": 0.40159879872783133, "chg_2022": 2.6349286595280796, "chg_2023": -3.923050454828869, "chg_2024": 2.2653676870234785, "chg_2025": 2.446424534460312, "mwh_2026p": 1204880777.0, "mwh_2025p": 1179674807.15, "chg_2026p": 2.1366879836058894, "chg_all": 26.42665061614242}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q291.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
