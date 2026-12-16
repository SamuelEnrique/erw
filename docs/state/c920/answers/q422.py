"""Reprint the figures of question q422 of chain 920 from q422.csv alone.

How much more electricity does Norway use in January than in July?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q422.py [q422.csv]
"""
import csv, os, sys

SPEC = [["val", "jan_1993", "jan1993"], ["val", "jul_1993", "jul1993"], ["ratio", "ratio_1993", "jan_1993", "jul_1993"], ["val", "jan_1994", "jan1994"], ["val", "jul_1994", "jul1994"], ["ratio", "ratio_1994", "jan_1994", "jul_1994"], ["val", "jan_1995", "jan1995"], ["val", "jul_1995", "jul1995"], ["ratio", "ratio_1995", "jan_1995", "jul_1995"], ["val", "jan_1996", "jan1996"], ["val", "jul_1996", "jul1996"], ["ratio", "ratio_1996", "jan_1996", "jul_1996"], ["val", "jan_1997", "jan1997"], ["val", "jul_1997", "jul1997"], ["ratio", "ratio_1997", "jan_1997", "jul_1997"], ["val", "jan_1998", "jan1998"], ["val", "jul_1998", "jul1998"], ["ratio", "ratio_1998", "jan_1998", "jul_1998"], ["val", "jan_1999", "jan1999"], ["val", "jul_1999", "jul1999"], ["ratio", "ratio_1999", "jan_1999", "jul_1999"], ["val", "jan_2000", "jan2000"], ["val", "jul_2000", "jul2000"], ["ratio", "ratio_2000", "jan_2000", "jul_2000"], ["val", "jan_2001", "jan2001"], ["val", "jul_2001", "jul2001"], ["ratio", "ratio_2001", "jan_2001", "jul_2001"], ["val", "jan_2002", "jan2002"], ["val", "jul_2002", "jul2002"], ["ratio", "ratio_2002", "jan_2002", "jul_2002"], ["val", "jan_2003", "jan2003"], ["val", "jul_2003", "jul2003"], ["ratio", "ratio_2003", "jan_2003", "jul_2003"], ["val", "jan_2004", "jan2004"], ["val", "jul_2004", "jul2004"], ["ratio", "ratio_2004", "jan_2004", "jul_2004"], ["val", "jan_2005", "jan2005"], ["val", "jul_2005", "jul2005"], ["ratio", "ratio_2005", "jan_2005", "jul_2005"], ["val", "jan_2006", "jan2006"], ["val", "jul_2006", "jul2006"], ["ratio", "ratio_2006", "jan_2006", "jul_2006"], ["val", "jan_2007", "jan2007"], ["val", "jul_2007", "jul2007"], ["ratio", "ratio_2007", "jan_2007", "jul_2007"], ["val", "jan_2008", "jan2008"], ["val", "jul_2008", "jul2008"], ["ratio", "ratio_2008", "jan_2008", "jul_2008"], ["val", "jan_2009", "jan2009"], ["val", "jul_2009", "jul2009"], ["ratio", "ratio_2009", "jan_2009", "jul_2009"], ["val", "jan_2010", "jan2010"], ["val", "jul_2010", "jul2010"], ["ratio", "ratio_2010", "jan_2010", "jul_2010"], ["val", "jan_2011", "jan2011"], ["val", "jul_2011", "jul2011"], ["ratio", "ratio_2011", "jan_2011", "jul_2011"], ["val", "jan_2012", "jan2012"], ["val", "jul_2012", "jul2012"], ["ratio", "ratio_2012", "jan_2012", "jul_2012"], ["val", "jan_2013", "jan2013"], ["val", "jul_2013", "jul2013"], ["ratio", "ratio_2013", "jan_2013", "jul_2013"], ["val", "jan_2014", "jan2014"], ["val", "jul_2014", "jul2014"], ["ratio", "ratio_2014", "jan_2014", "jul_2014"], ["val", "jan_2015", "jan2015"], ["val", "jul_2015", "jul2015"], ["ratio", "ratio_2015", "jan_2015", "jul_2015"], ["val", "jan_2016", "jan2016"], ["val", "jul_2016", "jul2016"], ["ratio", "ratio_2016", "jan_2016", "jul_2016"], ["val", "jan_2017", "jan2017"], ["val", "jul_2017", "jul2017"], ["ratio", "ratio_2017", "jan_2017", "jul_2017"], ["val", "jan_2018", "jan2018"], ["val", "jul_2018", "jul2018"], ["ratio", "ratio_2018", "jan_2018", "jul_2018"], ["val", "jan_2019", "jan2019"], ["val", "jul_2019", "jul2019"], ["ratio", "ratio_2019", "jan_2019", "jul_2019"], ["val", "jan_2020", "jan2020"], ["val", "jul_2020", "jul2020"], ["ratio", "ratio_2020", "jan_2020", "jul_2020"], ["val", "jan_2021", "jan2021"], ["val", "jul_2021", "jul2021"], ["ratio", "ratio_2021", "jan_2021", "jul_2021"], ["val", "jan_2022", "jan2022"], ["val", "jul_2022", "jul2022"], ["ratio", "ratio_2022", "jan_2022", "jul_2022"], ["val", "jan_2023", "jan2023"], ["val", "jul_2023", "jul2023"], ["ratio", "ratio_2023", "jan_2023", "jul_2023"], ["val", "jan_2024", "jan2024"], ["val", "jul_2024", "jul2024"], ["ratio", "ratio_2024", "jan_2024", "jul_2024"], ["val", "jan_2025", "jan2025"], ["val", "jul_2025", "jul2025"], ["ratio", "ratio_2025", "jan_2025", "jul_2025"], ["val", "jan_2026", "jan2026"], ["val", "jul_2026", "jul2026"], ["ratio", "ratio_2026", "jan_2026", "jul_2026"], ["max", "max_month_mwh", "all"], ["argmax", "max_month", "all"]]
EXPECTED = {"jan_1993": 11300491.0, "jul_1993": 6761597.0, "ratio_1993": 1.6712754398110388, "jan_1994": 12302806.0, "jul_1994": 7006348.0, "ratio_1994": 1.7559513172911194, "jan_1995": 11803037.0, "jul_1995": 7326794.0, "ratio_1995": 1.6109415659837032, "jan_1996": 12755692.0, "jul_1996": 6999842.0, "ratio_1996": 1.8222828458128055, "jan_1997": 11580641.0, "jul_1997": 7195964.0, "ratio_1997": 1.6093244768873218, "jan_1998": 12243071.0, "jul_1998": 7761046.0, "ratio_1998": 1.5775026974456794, "jan_1999": 12551308.0, "jul_1999": 7593514.0, "ratio_1999": 1.6528985131258072, "jan_2000": 12757489.0, "jul_2000": 8038785.0, "ratio_2000": 1.586992188496147, "jan_2001": 13610585.0, "jul_2001": 7606265.0, "ratio_2001": 1.789391376713801, "jan_2002": 12967012.0, "jul_2002": 7330356.0, "ratio_2002": 1.7689471016141645, "jan_2003": 11917925.0, "jul_2003": 7335634.0, "ratio_2003": 1.6246618901651855, "jan_2004": 12871299.0, "jul_2004": 7713196.0, "ratio_2004": 1.6687374468378606, "jan_2005": 12736733.0, "jul_2005": 8119513.0, "ratio_2005": 1.5686572581385114, "jan_2006": 13524386.0, "jul_2006": 7554671.0, "ratio_2006": 1.790201849954816, "jan_2007": 12913598.0, "jul_2007": 8419069.0, "ratio_2007": 1.533851070706274, "jan_2008": 13165556.0, "jul_2008": 8459037.0, "ratio_2008": 1.556389456624909, "jan_2009": 13518477.0, "jul_2009": 7521234.0, "ratio_2009": 1.7973748722616527, "jan_2010": 14978434.0, "jul_2010": 7939945.0, "ratio_2010": 1.8864657122939767, "jan_2011": 13600688.0, "jul_2011": 8179645.0, "ratio_2011": 1.662747955443054, "jan_2012": 13544198.0, "jul_2012": 8493461.0, "ratio_2012": 1.594661822783433, "jan_2013": 14366100.0, "jul_2013": 8145165.0, "ratio_2013": 1.7637580085854614, "jan_2014": 13953743.0, "jul_2014": 7848456.0, "ratio_2014": 1.77789656972021, "jan_2015": 13590860.0, "jul_2015": 9051738.0, "ratio_2015": 1.501464138710157, "jan_2016": 15079852.0, "jul_2016": 8512738.0, "ratio_2016": 1.7714455678067385, "jan_2017": 13902816.0, "jul_2017": 8619825.0, "ratio_2017": 1.6128884287093996, "jan_2018": 14523948.0, "jul_2018": 8389253.0, "ratio_2018": 1.731256406261678, "jan_2019": 14564611.0, "jul_2019": 8634674.0, "ratio_2019": 1.6867586431172734, "jan_2020": 13457277.0, "jul_2020": 9000051.0, "ratio_2020": 1.4952445269476806, "jan_2021": 15587894.0, "jul_2021": 8815496.0, "ratio_2021": 1.7682378847429572, "jan_2022": 13864041.0, "jul_2022": 9226118.0, "ratio_2022": 1.5026949579443922, "jan_2023": 13674918.0, "jul_2023": 8997694.0, "ratio_2023": 1.5198247462071948, "jan_2024": 15381917.0, "jul_2024": 9226514.0, "ratio_2024": 1.6671428667425205, "jan_2025": 14752994.0, "jul_2025": 9221771.0, "ratio_2025": 1.599800515540887, "jan_2026": 16182984.0, "jul_2026": 9469289.0, "ratio_2026": 1.7089967367138124, "max_month_mwh": 16182984.0, "max_month": "2026-01"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q422.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
