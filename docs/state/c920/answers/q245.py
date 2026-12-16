"""Reprint the figures of question q245 of chain 920 from q245.csv alone.

Has the household price of electricity ever fallen from one year to the next, and when last?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q245.py [q245.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_2001", "mwh2001"], ["sum", "mwh_2002", "mwh2002"], ["sum", "mwh_2003", "mwh2003"], ["sum", "mwh_2004", "mwh2004"], ["sum", "mwh_2005", "mwh2005"], ["sum", "mwh_2006", "mwh2006"], ["sum", "mwh_2007", "mwh2007"], ["sum", "mwh_2008", "mwh2008"], ["sum", "mwh_2009", "mwh2009"], ["sum", "mwh_2010", "mwh2010"], ["sum", "mwh_2011", "mwh2011"], ["sum", "mwh_2012", "mwh2012"], ["sum", "mwh_2013", "mwh2013"], ["sum", "mwh_2014", "mwh2014"], ["sum", "mwh_2015", "mwh2015"], ["sum", "mwh_2016", "mwh2016"], ["sum", "mwh_2017", "mwh2017"], ["sum", "mwh_2018", "mwh2018"], ["sum", "mwh_2019", "mwh2019"], ["sum", "mwh_2020", "mwh2020"], ["sum", "mwh_2021", "mwh2021"], ["sum", "mwh_2022", "mwh2022"], ["sum", "mwh_2023", "mwh2023"], ["sum", "mwh_2024", "mwh2024"], ["sum", "mwh_2025", "mwh2025"], ["val", "seds_1990", "seds1990"], ["val", "seds_1991", "seds1991"], ["val", "seds_1992", "seds1992"], ["val", "seds_1993", "seds1993"], ["val", "seds_1994", "seds1994"], ["val", "seds_1995", "seds1995"], ["val", "seds_1996", "seds1996"], ["val", "seds_1997", "seds1997"], ["val", "seds_1998", "seds1998"], ["val", "seds_1999", "seds1999"], ["val", "seds_2000", "seds2000"], ["val", "seds_2001", "seds2001"], ["val", "seds_2002", "seds2002"], ["val", "seds_2003", "seds2003"], ["val", "seds_2004", "seds2004"], ["val", "seds_2005", "seds2005"], ["val", "seds_2006", "seds2006"], ["val", "seds_2007", "seds2007"], ["val", "seds_2008", "seds2008"], ["val", "seds_2009", "seds2009"], ["val", "seds_2010", "seds2010"], ["val", "seds_2011", "seds2011"], ["val", "seds_2012", "seds2012"], ["val", "seds_2013", "seds2013"], ["val", "seds_2014", "seds2014"], ["val", "seds_2015", "seds2015"], ["val", "seds_2016", "seds2016"], ["val", "seds_2017", "seds2017"], ["val", "seds_2018", "seds2018"], ["val", "seds_2019", "seds2019"], ["val", "seds_2020", "seds2020"], ["val", "seds_2021", "seds2021"], ["val", "seds_2022", "seds2022"], ["val", "seds_2023", "seds2023"], ["val", "seds_2024", "seds2024"]]
EXPECTED = {"mwh_2001": 1201606592.99, "mwh_2002": 1265179869.0, "mwh_2003": 1275823910.0, "mwh_2004": 1291981578.0, "mwh_2005": 1359227107.01, "mwh_2006": 1351520036.0, "mwh_2007": 1392240996.01, "mwh_2008": 1380661744.95, "mwh_2009": 1364758152.98, "mwh_2010": 1445708402.93, "mwh_2011": 1422801093.0, "mwh_2012": 1374514707.97, "mwh_2013": 1394812128.93, "mwh_2014": 1407208311.0, "mwh_2015": 1404096498.74, "mwh_2016": 1411058153.0, "mwh_2017": 1378647742.1, "mwh_2018": 1469093058.95, "mwh_2019": 1440288909.0, "mwh_2020": 1464605045.79, "mwh_2021": 1470486882.06, "mwh_2022": 1509233162.35, "mwh_2023": 1450025183.91, "mwh_2024": 1482873585.88, "mwh_2025": 1519150969.1, "seds_1990": 22.96, "seds_1991": 23.57, "seds_1992": 24.06, "seds_1993": 24.4, "seds_1994": 24.57, "seds_1995": 24.63, "seds_1996": 24.5, "seds_1997": 24.71, "seds_1998": 24.21, "seds_1999": 23.93, "seds_2000": 24.14, "seds_2001": 25.16, "seds_2002": 24.75, "seds_2003": 25.56, "seds_2004": 26.22, "seds_2005": 27.68, "seds_2006": 30.49, "seds_2007": 31.22, "seds_2008": 33.01, "seds_2009": 33.73, "seds_2010": 33.81, "seds_2011": 34.34, "seds_2012": 34.82, "seds_2013": 35.54, "seds_2014": 36.69, "seds_2015": 37.08, "seds_2016": 36.78, "seds_2017": 37.77, "seds_2018": 37.71, "seds_2019": 38.14, "seds_2020": 38.55, "seds_2021": 40.03, "seds_2022": 44.08, "seds_2023": 46.89, "seds_2024": 48.3}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q245.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
