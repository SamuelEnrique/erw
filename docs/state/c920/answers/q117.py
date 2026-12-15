"""Reprint the figures of question q117 of chain 920 from q117.csv alone.

What share of the world's oil does the United States produce?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q117.py [q117.csv]
"""
import csv, os, sys

SPEC = [["mean", "us", "us"], ["mean", "sa", "sa"], ["mean", "ru", "ru"], ["mean", "world", "world"], ["mean", "us_crude", "us_crude"], ["mean", "sa_crude", "sa_crude"], ["mean", "ru_crude", "ru_crude"], ["mean", "world_crude", "world_crude"], ["share", "us_share", "us", "world"], ["share", "sa_share", "sa", "world"], ["share", "ru_share", "ru", "world"], ["ratio", "us_over_sa", "us", "sa"], ["count", "months", "us"], ["mean", "us2005", "us2005"], ["mean", "us2006", "us2006"], ["mean", "us2007", "us2007"], ["mean", "us2008", "us2008"], ["mean", "us2009", "us2009"], ["mean", "us2010", "us2010"], ["mean", "us2011", "us2011"], ["mean", "us2012", "us2012"], ["mean", "us2013", "us2013"], ["mean", "us2014", "us2014"], ["mean", "us2015", "us2015"], ["mean", "us2016", "us2016"], ["mean", "us2017", "us2017"], ["mean", "us2018", "us2018"], ["mean", "us2019", "us2019"], ["mean", "us2020", "us2020"], ["mean", "us2021", "us2021"], ["mean", "us2022", "us2022"], ["mean", "us2023", "us2023"], ["mean", "us2024", "us2024"], ["mean", "us2025", "us2025"], ["mean", "sa2005", "sa2005"], ["mean", "sa2006", "sa2006"], ["mean", "sa2007", "sa2007"], ["mean", "sa2008", "sa2008"], ["mean", "sa2009", "sa2009"], ["mean", "sa2010", "sa2010"], ["mean", "sa2011", "sa2011"], ["mean", "sa2012", "sa2012"], ["mean", "sa2013", "sa2013"], ["mean", "sa2014", "sa2014"], ["mean", "sa2015", "sa2015"], ["mean", "sa2016", "sa2016"], ["mean", "sa2017", "sa2017"], ["mean", "sa2018", "sa2018"], ["mean", "sa2019", "sa2019"], ["mean", "sa2020", "sa2020"], ["mean", "sa2021", "sa2021"], ["mean", "sa2022", "sa2022"], ["mean", "sa2023", "sa2023"], ["mean", "sa2024", "sa2024"], ["mean", "sa2025", "sa2025"], ["mean", "ru2005", "ru2005"], ["mean", "ru2006", "ru2006"], ["mean", "ru2007", "ru2007"], ["mean", "ru2008", "ru2008"], ["mean", "ru2009", "ru2009"], ["mean", "ru2010", "ru2010"], ["mean", "ru2011", "ru2011"], ["mean", "ru2012", "ru2012"], ["mean", "ru2013", "ru2013"], ["mean", "ru2014", "ru2014"], ["mean", "ru2015", "ru2015"], ["mean", "ru2016", "ru2016"], ["mean", "ru2017", "ru2017"], ["mean", "ru2018", "ru2018"], ["mean", "ru2019", "ru2019"], ["mean", "ru2020", "ru2020"], ["mean", "ru2021", "ru2021"], ["mean", "ru2022", "ru2022"], ["mean", "ru2023", "ru2023"], ["mean", "ru2024", "ru2024"], ["mean", "ru2025", "ru2025"], ["share", "us_crude_share", "us_crude", "world_crude"], ["share", "sa_crude_share", "sa_crude", "world_crude"], ["share", "ru_crude_share", "ru_crude", "world_crude"], ["ratio", "us_over_sa_crude", "us_crude", "sa_crude"]]
EXPECTED = {"us": 24050.4715, "sa": 9429.544639656668, "ru": 10502.665882358619, "world": 100159.09591241721, "us_crude": 13711.606166666666, "sa_crude": 8148.333333333333, "ru_crude": 9850.837492908524, "world_crude": 79261.80776827068, "us_share": 24.012268961603464, "sa_share": 9.414566449264086, "ru_share": 10.485983111850905, "us_over_sa": 2.5505443177875113, "months": 6.0, "us2005": 8329.053416666668, "us2006": 8313.49575, "us2007": 8465.2955, "us2008": 8561.615416666667, "us2009": 9135.07875, "us2010": 9698.19875, "us2011": 10146.32775, "us2012": 11141.908916666667, "us2013": 12391.863916666667, "us2014": 14151.891000000001, "us2015": 15154.035166666667, "us2016": 14849.176416666667, "us2017": 15670.968083333333, "us2018": 17903.4105, "us2019": 19467.50575, "us2020": 18614.207666666665, "us2021": 19030.244166666667, "us2022": 20411.705916666666, "us2023": 22005.3435, "us2024": 22876.06983333333, "us2025": 23725.332666666665, "sa2005": 10933.226, "sa2006": 10775.569333333335, "sa2007": 10303.246666666666, "sa2008": 11427.640399999998, "sa2009": 10312.868033333334, "sa2010": 9748.184682166668, "sa2011": 11016.667307366666, "sa2012": 11491.282291033334, "sa2013": 11269.0261694, "sa2014": 11334.604687233334, "sa2015": 11760.683820433333, "sa2016": 12169.315500000002, "sa2017": 12108.596366666665, "sa2018": 12415.691966666665, "sa2019": 11759.933466666667, "sa2020": 11117.416866666666, "sa2021": 10956.091504962293, "sa2022": 12346.746142222924, "sa2023": 11418.572773054335, "sa2024": 10871.540200872083, "sa2025": 11211.995985192834, "ru2005": 9646.390666666666, "ru2006": 9733.10125, "ru2007": 10037.687083333332, "ru2008": 9874.219333333333, "ru2009": 10046.600166666665, "ru2010": 10288.008433333333, "ru2011": 10407.8822, "ru2012": 10596.086466666666, "ru2013": 10765.117, "ru2014": 10853.319366666668, "ru2015": 11033.9029, "ru2016": 11245.220433333334, "ru2017": 11230.126537411808, "ru2018": 11383.192740377, "ru2019": 11474.150192918167, "ru2020": 10500.406890223649, "ru2021": 10774.575388185012, "ru2022": 10979.745858457476, "ru2023": 10909.490369550129, "ru2024": 10533.967754090148, "ru2025": 10534.20098540947, "us_crude_share": 17.299133785534934, "sa_crude_share": 10.28027692373072, "ru_crude_share": 12.4282271251097, "us_over_sa_crude": 1.6827497852321538}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q117.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
