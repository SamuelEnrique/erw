"""Reprint the figures of question q684 of chain 920 from q684.csv alone.

Does Canada sell the US more electricity in winter or in summer, and by how much?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q684.py [q684.csv]
"""
import csv, os, sys

SPEC = [["count", "exp_winter_months", "exp_w"], ["count", "exp_summer_months", "exp_s"], ["mean", "exp_winter_mean", "exp_w"], ["mean", "exp_summer_mean", "exp_s"], ["ratio", "exp_winter_over_summer", "exp_winter_mean", "exp_summer_mean"], ["sum", "exp_winter2526", "exp_w26"], ["sum", "exp_summer2025", "exp_s25"], ["count", "imp_winter_months", "imp_w"], ["count", "imp_summer_months", "imp_s"], ["mean", "imp_winter_mean", "imp_w"], ["mean", "imp_summer_mean", "imp_s"], ["ratio", "imp_winter_over_summer", "imp_winter_mean", "imp_summer_mean"], ["sum", "imp_winter2526", "imp_w26"], ["sum", "imp_summer2025", "imp_s25"], ["sum", "exp_w2009", "exp_w2009"], ["sum", "imp_w2009", "imp_w2009"], ["diff", "net_w2009", "exp_w2009", "imp_w2009"], ["sum", "exp_w2010", "exp_w2010"], ["sum", "imp_w2010", "imp_w2010"], ["diff", "net_w2010", "exp_w2010", "imp_w2010"], ["sum", "exp_w2011", "exp_w2011"], ["sum", "imp_w2011", "imp_w2011"], ["diff", "net_w2011", "exp_w2011", "imp_w2011"], ["sum", "exp_w2012", "exp_w2012"], ["sum", "imp_w2012", "imp_w2012"], ["diff", "net_w2012", "exp_w2012", "imp_w2012"], ["sum", "exp_w2013", "exp_w2013"], ["sum", "imp_w2013", "imp_w2013"], ["diff", "net_w2013", "exp_w2013", "imp_w2013"], ["sum", "exp_w2014", "exp_w2014"], ["sum", "imp_w2014", "imp_w2014"], ["diff", "net_w2014", "exp_w2014", "imp_w2014"], ["sum", "exp_w2015", "exp_w2015"], ["sum", "imp_w2015", "imp_w2015"], ["diff", "net_w2015", "exp_w2015", "imp_w2015"], ["sum", "exp_w2016", "exp_w2016"], ["sum", "imp_w2016", "imp_w2016"], ["diff", "net_w2016", "exp_w2016", "imp_w2016"], ["sum", "exp_w2017", "exp_w2017"], ["sum", "imp_w2017", "imp_w2017"], ["diff", "net_w2017", "exp_w2017", "imp_w2017"], ["sum", "exp_w2018", "exp_w2018"], ["sum", "imp_w2018", "imp_w2018"], ["diff", "net_w2018", "exp_w2018", "imp_w2018"], ["sum", "exp_w2019", "exp_w2019"], ["sum", "imp_w2019", "imp_w2019"], ["diff", "net_w2019", "exp_w2019", "imp_w2019"], ["sum", "exp_w2020", "exp_w2020"], ["sum", "imp_w2020", "imp_w2020"], ["diff", "net_w2020", "exp_w2020", "imp_w2020"], ["sum", "exp_w2021", "exp_w2021"], ["sum", "imp_w2021", "imp_w2021"], ["diff", "net_w2021", "exp_w2021", "imp_w2021"], ["sum", "exp_w2022", "exp_w2022"], ["sum", "imp_w2022", "imp_w2022"], ["diff", "net_w2022", "exp_w2022", "imp_w2022"], ["sum", "exp_w2023", "exp_w2023"], ["sum", "imp_w2023", "imp_w2023"], ["diff", "net_w2023", "exp_w2023", "imp_w2023"], ["sum", "exp_w2024", "exp_w2024"], ["sum", "imp_w2024", "imp_w2024"], ["diff", "net_w2024", "exp_w2024", "imp_w2024"], ["sum", "exp_w2025", "exp_w2025"], ["sum", "imp_w2025", "imp_w2025"], ["diff", "net_w2025", "exp_w2025", "imp_w2025"], ["sum", "exp_w2026", "exp_w2026"], ["sum", "imp_w2026", "imp_w2026"], ["diff", "net_w2026", "exp_w2026", "imp_w2026"]]
EXPECTED = {"exp_winter_months": 30.0, "exp_summer_months": 30.0, "exp_winter_mean": 4837012.333333333, "exp_summer_mean": 5676543.8, "exp_winter_over_summer": 0.8521051723996798, "exp_winter2526": 9066882.0, "exp_summer2025": 8631030.0, "imp_winter_months": 30.0, "imp_summer_months": 30.0, "imp_winter_mean": 1341752.8666666667, "imp_summer_mean": 1150260.9333333333, "imp_winter_over_summer": 1.1664769512587114, "imp_winter2526": 7655058.0, "imp_summer2025": 6113531.0, "exp_w2009": 10817152.0, "imp_w2009": 5109611.0, "net_w2009": 5707541.0, "exp_w2010": 14183856.0, "imp_w2010": 3440828.0, "net_w2010": 10743028.0, "exp_w2011": 11786833.0, "imp_w2011": 4222918.0, "net_w2011": 7563915.0, "exp_w2012": 11672246.0, "imp_w2012": 2580482.0, "net_w2012": 9091764.0, "exp_w2013": 13572790.0, "imp_w2013": 2808649.0, "net_w2013": 10764141.0, "exp_w2014": 13446817.0, "imp_w2014": 3558595.0, "net_w2014": 9888222.0, "exp_w2015": 15733289.0, "imp_w2015": 2888536.0, "net_w2015": 12844753.0, "exp_w2016": 16889703.0, "imp_w2016": 2317675.0, "net_w2016": 14572028.0, "exp_w2017": 18537865.0, "imp_w2017": 2065916.0, "net_w2017": 16471949.0, "exp_w2018": 15439111.0, "imp_w2018": 3562053.0, "net_w2018": 11877058.0, "exp_w2019": 14579032.0, "imp_w2019": 3123580.0, "net_w2019": 11455452.0, "exp_w2020": 15414217.0, "imp_w2020": 2855317.0, "net_w2020": 12558900.0, "exp_w2021": 15882388.0, "imp_w2021": 2752984.0, "net_w2021": 13129404.0, "exp_w2022": 14598879.0, "imp_w2022": 4849897.0, "net_w2022": 9748982.0, "exp_w2023": 15170482.0, "imp_w2023": 3579063.0, "net_w2023": 11591419.0, "exp_w2024": 9827853.0, "imp_w2024": 7554310.0, "net_w2024": 2273543.0, "exp_w2025": 11701311.0, "imp_w2025": 5238634.0, "net_w2025": 6462677.0, "exp_w2026": 9066882.0, "imp_w2026": 7655058.0, "net_w2026": 1411824.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q684.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
