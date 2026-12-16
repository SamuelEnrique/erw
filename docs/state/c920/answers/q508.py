"""Reprint the figures of question q508 of chain 920 from q508.csv alone.

Does Britain now buy more electricity from its neighbours than it sells them?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q508.py [q508.csv]
"""
import csv, os, sys

SPEC = [["val", "imports_mwh_2025", "imports_2025"], ["val", "exports_mwh_2025", "exports_2025"], ["val", "net_imports_mwh_2025", "net_imports_2025"], ["val", "imports_mwh_2015", "imports_2015"], ["val", "exports_mwh_2015", "exports_2015"], ["val", "net_imports_mwh_2015", "net_imports_2015"], ["val", "net_imports_mwh_2025_belgium", "link_belgium"], ["val", "net_imports_mwh_2025_denmark", "link_denmark"], ["val", "net_imports_mwh_2025_france", "link_france"], ["val", "net_imports_mwh_2025_ireland_northern_ireland", "link_ireland_northern_ireland"], ["val", "net_imports_mwh_2025_ireland_wales", "link_ireland_wales"], ["val", "net_imports_mwh_2025_netherlands", "link_netherlands"], ["val", "net_imports_mwh_2025_norway", "link_norway"], ["ratio", "imports_over_exports_2025", "imports_mwh_2025", "exports_mwh_2025"], ["val", "fr_net_1998", "fr_net_1998"], ["val", "fr_net_1999", "fr_net_1999"], ["val", "fr_net_2000", "fr_net_2000"], ["val", "fr_net_2001", "fr_net_2001"], ["val", "fr_net_2002", "fr_net_2002"], ["val", "fr_net_2003", "fr_net_2003"], ["val", "fr_net_2004", "fr_net_2004"], ["val", "fr_net_2005", "fr_net_2005"], ["val", "fr_net_2006", "fr_net_2006"], ["val", "fr_net_2007", "fr_net_2007"], ["val", "fr_net_2008", "fr_net_2008"], ["val", "fr_net_2009", "fr_net_2009"], ["val", "fr_net_2010", "fr_net_2010"], ["val", "fr_net_2011", "fr_net_2011"], ["val", "fr_net_2012", "fr_net_2012"], ["val", "fr_net_2013", "fr_net_2013"], ["val", "fr_net_2014", "fr_net_2014"], ["val", "fr_net_2015", "fr_net_2015"], ["val", "fr_net_2016", "fr_net_2016"], ["val", "fr_net_2017", "fr_net_2017"], ["val", "fr_net_2018", "fr_net_2018"], ["val", "fr_net_2019", "fr_net_2019"], ["val", "fr_net_2020", "fr_net_2020"], ["val", "fr_net_2021", "fr_net_2021"], ["val", "fr_net_2022", "fr_net_2022"], ["val", "fr_net_2023", "fr_net_2023"], ["val", "fr_net_2024", "fr_net_2024"], ["val", "fr_net_2025", "fr_net_2025"], ["val", "uk_exports_1998", "uk_exports_1998"], ["val", "uk_exports_1999", "uk_exports_1999"], ["val", "uk_exports_2000", "uk_exports_2000"], ["val", "uk_exports_2001", "uk_exports_2001"], ["val", "uk_exports_2002", "uk_exports_2002"], ["val", "uk_exports_2003", "uk_exports_2003"], ["val", "uk_exports_2004", "uk_exports_2004"], ["val", "uk_exports_2005", "uk_exports_2005"], ["val", "uk_exports_2006", "uk_exports_2006"], ["val", "uk_exports_2007", "uk_exports_2007"], ["val", "uk_exports_2008", "uk_exports_2008"], ["val", "uk_exports_2009", "uk_exports_2009"], ["val", "uk_exports_2010", "uk_exports_2010"], ["val", "uk_exports_2011", "uk_exports_2011"], ["val", "uk_exports_2012", "uk_exports_2012"], ["val", "uk_exports_2013", "uk_exports_2013"], ["val", "uk_exports_2014", "uk_exports_2014"], ["val", "uk_exports_2015", "uk_exports_2015"], ["val", "uk_exports_2016", "uk_exports_2016"], ["val", "uk_exports_2017", "uk_exports_2017"], ["val", "uk_exports_2018", "uk_exports_2018"], ["val", "uk_exports_2019", "uk_exports_2019"], ["val", "uk_exports_2020", "uk_exports_2020"], ["val", "uk_exports_2021", "uk_exports_2021"], ["val", "uk_exports_2022", "uk_exports_2022"], ["val", "uk_exports_2023", "uk_exports_2023"], ["val", "uk_exports_2024", "uk_exports_2024"], ["val", "uk_exports_2025", "uk_exports_2025"], ["val", "uk_imports_1998", "uk_imports_1998"], ["val", "uk_imports_1999", "uk_imports_1999"], ["val", "uk_imports_2000", "uk_imports_2000"], ["val", "uk_imports_2001", "uk_imports_2001"], ["val", "uk_imports_2002", "uk_imports_2002"], ["val", "uk_imports_2003", "uk_imports_2003"], ["val", "uk_imports_2004", "uk_imports_2004"], ["val", "uk_imports_2005", "uk_imports_2005"], ["val", "uk_imports_2006", "uk_imports_2006"], ["val", "uk_imports_2007", "uk_imports_2007"], ["val", "uk_imports_2008", "uk_imports_2008"], ["val", "uk_imports_2009", "uk_imports_2009"], ["val", "uk_imports_2010", "uk_imports_2010"], ["val", "uk_imports_2011", "uk_imports_2011"], ["val", "uk_imports_2012", "uk_imports_2012"], ["val", "uk_imports_2013", "uk_imports_2013"], ["val", "uk_imports_2014", "uk_imports_2014"], ["val", "uk_imports_2015", "uk_imports_2015"], ["val", "uk_imports_2016", "uk_imports_2016"], ["val", "uk_imports_2017", "uk_imports_2017"], ["val", "uk_imports_2018", "uk_imports_2018"], ["val", "uk_imports_2019", "uk_imports_2019"], ["val", "uk_imports_2020", "uk_imports_2020"], ["val", "uk_imports_2021", "uk_imports_2021"], ["val", "uk_imports_2022", "uk_imports_2022"], ["val", "uk_imports_2023", "uk_imports_2023"], ["val", "uk_imports_2024", "uk_imports_2024"], ["val", "uk_imports_2025", "uk_imports_2025"], ["val", "imports_2025_belgium", "imp25_belgium"], ["val", "imports_2025_denmark", "imp25_denmark"], ["val", "imports_2025_france", "imp25_france"], ["val", "imports_2025_ireland_northern_ireland", "imp25_ireland_northern_ireland"], ["val", "imports_2025_ireland_wales", "imp25_ireland_wales"], ["val", "imports_2025_netherlands", "imp25_netherlands"], ["val", "imports_2025_norway", "imp25_norway"]]
EXPECTED = {"imports_mwh_2025": 43929487.9, "exports_mwh_2025": 14199730.8, "net_imports_mwh_2025": 29729757.1, "imports_mwh_2015": 22960871.44, "exports_mwh_2015": 1855312.622, "net_imports_mwh_2015": 21105558.818, "net_imports_mwh_2025_belgium": 1990198.5, "net_imports_mwh_2025_denmark": 2542211.5, "net_imports_mwh_2025_france": 21936444.5, "net_imports_mwh_2025_ireland_northern_ireland": -1640883.4, "net_imports_mwh_2025_ireland_wales": -4499424.0, "net_imports_mwh_2025_netherlands": 440946.5, "net_imports_mwh_2025_norway": 8960263.5, "imports_over_exports_2025": 3.0936845577382353, "fr_net_1998": 12787372.0, "fr_net_1999": 14484490.0, "fr_net_2000": 14266310.0, "fr_net_2001": 10369451.0, "fr_net_2002": 8421433.0, "fr_net_2003": 2127240.0, "fr_net_2004": 9298723.0, "fr_net_2005": 10393909.0, "fr_net_2006": 9730862.311, "fr_net_2007": 6545714.0, "fr_net_2008": 11243877.375, "fr_net_2009": 3227703.565, "fr_net_2010": 2895216.345, "fr_net_2011": 4677678.216, "fr_net_2012": 6364712.08, "fr_net_2013": 10302382.927, "fr_net_2014": 14951363.404, "fr_net_2015": 13837958.7, "fr_net_2016": 9727660.565, "fr_net_2017": 7181352.0, "fr_net_2018": 12890296.0, "fr_net_2019": 11146752.0, "fr_net_2020": 8732259.0, "fr_net_2021": 13681348.0, "fr_net_2022": -9983570.5, "fr_net_2023": 12868015.5, "fr_net_2024": 19450174.0, "fr_net_2025": 21936444.5, "uk_exports_1998": 130580.0, "uk_exports_1999": 262854.0, "uk_exports_2000": 134045.0, "uk_exports_2001": 263645.0, "uk_exports_2002": 768574.0, "uk_exports_2003": 2958988.0, "uk_exports_2004": 2302485.0, "uk_exports_2005": 2839179.0, "uk_exports_2006": 2649279.971, "uk_exports_2007": 3398405.0, "uk_exports_2008": 1271576.226, "uk_exports_2009": 3748253.752, "uk_exports_2010": 4482003.416, "uk_exports_2011": 2466979.489, "uk_exports_2012": 1910394.508, "uk_exports_2013": 3101920.818, "uk_exports_2014": 2723347.075, "uk_exports_2015": 1855312.622, "uk_exports_2016": 2272866.072, "uk_exports_2017": 3407049.2, "uk_exports_2018": 2224763.9, "uk_exports_2019": 3385116.5, "uk_exports_2020": 4480842.55, "uk_exports_2021": 4194316.0, "uk_exports_2022": 20815955.3, "uk_exports_2023": 9485550.6, "uk_exports_2024": 10325126.1, "uk_exports_2025": 14199730.8, "uk_imports_1998": 12839329.0, "uk_imports_1999": 14507217.0, "uk_imports_2000": 14308243.0, "uk_imports_2001": 10663484.0, "uk_imports_2002": 9182459.0, "uk_imports_2003": 5119300.0, "uk_imports_2004": 10027322.0, "uk_imports_2005": 11160065.0, "uk_imports_2006": 10602133.282, "uk_imports_2007": 8615405.0, "uk_imports_2008": 12293684.784, "uk_imports_2009": 6609063.022, "uk_imports_2010": 7143507.035, "uk_imports_2011": 8690080.419, "uk_imports_2012": 13774330.428, "uk_imports_2013": 17532810.705, "uk_imports_2014": 23243135.428, "uk_imports_2015": 22960871.44, "uk_imports_2016": 20017923.38, "uk_imports_2017": 18166980.2, "uk_imports_2018": 21332414.9, "uk_imports_2019": 24555586.6, "uk_imports_2020": 22390678.36, "uk_imports_2021": 28818708.6, "uk_imports_2022": 15506397.9, "uk_imports_2023": 33319221.3, "uk_imports_2024": 43732946.3, "uk_imports_2025": 43929487.9, "imports_2025_belgium": 3742477.0, "imports_2025_denmark": 4753759.0, "imports_2025_france": 22620443.0, "imports_2025_ireland_northern_ireland": 128318.4, "imports_2025_ireland_wales": 345358.0, "imports_2025_netherlands": 2909631.0, "imports_2025_norway": 9429501.5}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q508.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
