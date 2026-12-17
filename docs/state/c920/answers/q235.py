"""Reprint the figures of question q235 of chain 920 from q235.csv alone.

Does each American use more electricity than in 2001?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q235.py [q235.csv]
"""
import csv, os, sys

SPEC = [["val", "pop_2001", "pop2001"], ["sum", "all_2001", "all2001"], ["sum", "res_2001", "res2001"], ["ratio", "all_pp_2001", "all_2001", "pop_2001"], ["ratio", "res_pp_2001", "res_2001", "pop_2001"], ["val", "pop_2002", "pop2002"], ["sum", "all_2002", "all2002"], ["sum", "res_2002", "res2002"], ["ratio", "all_pp_2002", "all_2002", "pop_2002"], ["ratio", "res_pp_2002", "res_2002", "pop_2002"], ["val", "pop_2003", "pop2003"], ["sum", "all_2003", "all2003"], ["sum", "res_2003", "res2003"], ["ratio", "all_pp_2003", "all_2003", "pop_2003"], ["ratio", "res_pp_2003", "res_2003", "pop_2003"], ["val", "pop_2004", "pop2004"], ["sum", "all_2004", "all2004"], ["sum", "res_2004", "res2004"], ["ratio", "all_pp_2004", "all_2004", "pop_2004"], ["ratio", "res_pp_2004", "res_2004", "pop_2004"], ["val", "pop_2005", "pop2005"], ["sum", "all_2005", "all2005"], ["sum", "res_2005", "res2005"], ["ratio", "all_pp_2005", "all_2005", "pop_2005"], ["ratio", "res_pp_2005", "res_2005", "pop_2005"], ["val", "pop_2006", "pop2006"], ["sum", "all_2006", "all2006"], ["sum", "res_2006", "res2006"], ["ratio", "all_pp_2006", "all_2006", "pop_2006"], ["ratio", "res_pp_2006", "res_2006", "pop_2006"], ["val", "pop_2007", "pop2007"], ["sum", "all_2007", "all2007"], ["sum", "res_2007", "res2007"], ["ratio", "all_pp_2007", "all_2007", "pop_2007"], ["ratio", "res_pp_2007", "res_2007", "pop_2007"], ["val", "pop_2008", "pop2008"], ["sum", "all_2008", "all2008"], ["sum", "res_2008", "res2008"], ["ratio", "all_pp_2008", "all_2008", "pop_2008"], ["ratio", "res_pp_2008", "res_2008", "pop_2008"], ["val", "pop_2009", "pop2009"], ["sum", "all_2009", "all2009"], ["sum", "res_2009", "res2009"], ["ratio", "all_pp_2009", "all_2009", "pop_2009"], ["ratio", "res_pp_2009", "res_2009", "pop_2009"], ["val", "pop_2010", "pop2010"], ["sum", "all_2010", "all2010"], ["sum", "res_2010", "res2010"], ["ratio", "all_pp_2010", "all_2010", "pop_2010"], ["ratio", "res_pp_2010", "res_2010", "pop_2010"], ["val", "pop_2011", "pop2011"], ["sum", "all_2011", "all2011"], ["sum", "res_2011", "res2011"], ["ratio", "all_pp_2011", "all_2011", "pop_2011"], ["ratio", "res_pp_2011", "res_2011", "pop_2011"], ["val", "pop_2012", "pop2012"], ["sum", "all_2012", "all2012"], ["sum", "res_2012", "res2012"], ["ratio", "all_pp_2012", "all_2012", "pop_2012"], ["ratio", "res_pp_2012", "res_2012", "pop_2012"], ["val", "pop_2013", "pop2013"], ["sum", "all_2013", "all2013"], ["sum", "res_2013", "res2013"], ["ratio", "all_pp_2013", "all_2013", "pop_2013"], ["ratio", "res_pp_2013", "res_2013", "pop_2013"], ["val", "pop_2014", "pop2014"], ["sum", "all_2014", "all2014"], ["sum", "res_2014", "res2014"], ["ratio", "all_pp_2014", "all_2014", "pop_2014"], ["ratio", "res_pp_2014", "res_2014", "pop_2014"], ["val", "pop_2015", "pop2015"], ["sum", "all_2015", "all2015"], ["sum", "res_2015", "res2015"], ["ratio", "all_pp_2015", "all_2015", "pop_2015"], ["ratio", "res_pp_2015", "res_2015", "pop_2015"], ["val", "pop_2016", "pop2016"], ["sum", "all_2016", "all2016"], ["sum", "res_2016", "res2016"], ["ratio", "all_pp_2016", "all_2016", "pop_2016"], ["ratio", "res_pp_2016", "res_2016", "pop_2016"], ["val", "pop_2017", "pop2017"], ["sum", "all_2017", "all2017"], ["sum", "res_2017", "res2017"], ["ratio", "all_pp_2017", "all_2017", "pop_2017"], ["ratio", "res_pp_2017", "res_2017", "pop_2017"], ["val", "pop_2018", "pop2018"], ["sum", "all_2018", "all2018"], ["sum", "res_2018", "res2018"], ["ratio", "all_pp_2018", "all_2018", "pop_2018"], ["ratio", "res_pp_2018", "res_2018", "pop_2018"], ["val", "pop_2019", "pop2019"], ["sum", "all_2019", "all2019"], ["sum", "res_2019", "res2019"], ["ratio", "all_pp_2019", "all_2019", "pop_2019"], ["ratio", "res_pp_2019", "res_2019", "pop_2019"], ["val", "pop_2020", "pop2020"], ["sum", "all_2020", "all2020"], ["sum", "res_2020", "res2020"], ["ratio", "all_pp_2020", "all_2020", "pop_2020"], ["ratio", "res_pp_2020", "res_2020", "pop_2020"], ["val", "pop_2021", "pop2021"], ["sum", "all_2021", "all2021"], ["sum", "res_2021", "res2021"], ["ratio", "all_pp_2021", "all_2021", "pop_2021"], ["ratio", "res_pp_2021", "res_2021", "pop_2021"], ["val", "pop_2022", "pop2022"], ["sum", "all_2022", "all2022"], ["sum", "res_2022", "res2022"], ["ratio", "all_pp_2022", "all_2022", "pop_2022"], ["ratio", "res_pp_2022", "res_2022", "pop_2022"], ["val", "pop_2023", "pop2023"], ["sum", "all_2023", "all2023"], ["sum", "res_2023", "res2023"], ["ratio", "all_pp_2023", "all_2023", "pop_2023"], ["ratio", "res_pp_2023", "res_2023", "pop_2023"], ["val", "pop_2024", "pop2024"], ["sum", "all_2024", "all2024"], ["sum", "res_2024", "res2024"], ["ratio", "all_pp_2024", "all_2024", "pop_2024"], ["ratio", "res_pp_2024", "res_2024", "pop_2024"], ["pct", "all_pp_pct", "all_pp_2024", "all_pp_2001"], ["pct", "res_pp_pct", "res_pp_2024", "res_pp_2001"], ["pct", "all_pct", "all_2024", "all_2001"], ["pct", "pop_pct", "pop_2024", "pop_2001"]]
EXPECTED = {"pop_2001": 284969000.0, "all_2001": 3394458104.0, "res_2001": 1201606592.99, "all_pp_2001": 11.911674968154431, "res_pp_2001": 4.216622134302328, "pop_2002": 287625000.0, "all_2002": 3465466011.03, "res_2002": 1265179869.0, "all_pp_2002": 12.048556318226858, "res_pp_2002": 4.398713147327249, "pop_2003": 290108000.0, "all_2003": 3493734485.98, "res_2003": 1275823910.0, "all_pp_2003": 12.042875363588733, "res_pp_2003": 4.397755008479601, "pop_2004": 292805000.0, "all_2004": 3547479483.0, "res_2004": 1291981578.0, "all_pp_2004": 12.115501726404945, "res_pp_2004": 4.41243004047062, "pop_2005": 295517000.0, "all_2005": 3660968513.01, "res_2005": 1359227107.01, "all_pp_2005": 12.388351644778474, "res_pp_2005": 4.599488716419022, "pop_2006": 298380000.0, "all_2006": 3669918840.01, "res_2006": 1351520036.0, "all_pp_2006": 12.299479991990081, "res_pp_2006": 4.529526228299484, "pop_2007": 301231000.0, "all_2007": 3764560711.98, "res_2007": 1392240996.01, "all_pp_2007": 12.49725530234272, "res_pp_2007": 4.621838376561509, "pop_2008": 304094000.0, "all_2008": 3733964619.11, "res_2008": 1380661744.95, "all_pp_2008": 12.278981561984123, "res_pp_2008": 4.540246584773129, "pop_2009": 306772000.0, "all_2009": 3596795133.9, "res_2009": 1364758152.98, "all_pp_2009": 11.724652621164905, "res_pp_2009": 4.448770269059758, "pop_2010": 309327000.0, "all_2010": 3754841368.23, "res_2010": 1445708402.93, "all_pp_2010": 12.138744332793452, "res_pp_2010": 4.673721993004167, "pop_2011": 311583000.0, "all_2011": 3749846180.03, "res_2011": 1422801093.0, "all_pp_2011": 12.034822760002953, "res_pp_2011": 4.566363033284871, "pop_2012": 313878000.0, "all_2012": 3694649785.62, "res_2012": 1374514707.97, "all_pp_2012": 11.770974026914915, "res_pp_2012": 4.379136823765922, "pop_2013": 316060000.0, "all_2013": 3724867821.03, "res_2013": 1394812128.93, "all_pp_2013": 11.785318676928432, "res_pp_2013": 4.413124498291464, "pop_2014": 318386000.0, "all_2014": 3764700267.01, "res_2014": 1407208311.0, "all_pp_2014": 11.82432728515073, "res_pp_2014": 4.419818431086794, "pop_2015": 320739000.0, "all_2015": 3758992389.37, "res_2015": 1404096498.74, "all_pp_2015": 11.719785836365393, "res_pp_2015": 4.3776918265006755, "pop_2016": 323072000.0, "all_2016": 3762461629.8, "res_2016": 1411058153.0, "all_pp_2016": 11.645892029640452, "res_pp_2016": 4.367627504085776, "pop_2017": 325122000.0, "all_2017": 3723355973.9900002, "res_2017": 1378647742.1, "all_pp_2017": 11.452180947428966, "res_pp_2017": 4.240401271215113, "pop_2018": 326838000.0, "all_2018": 3859185260.84, "res_2018": 1469093058.95, "all_pp_2018": 11.807639444740207, "res_pp_2018": 4.494866138423317, "pop_2019": 328330000.0, "all_2019": 3811150463.04, "res_2019": 1440288909.0, "all_pp_2019": 11.607682706545244, "res_pp_2019": 4.386711263058508, "pop_2020": 331578000.0, "all_2020": 3717674480.87, "res_2020": 1464605045.79, "all_pp_2020": 11.212066183130364, "res_pp_2020": 4.417075456725114, "pop_2021": 332100000.0, "all_2021": 3805874253.17, "res_2021": 1470486882.06, "all_pp_2021": 11.460024851460403, "res_pp_2021": 4.427843667750677, "pop_2022": 333996000.0, "all_2022": 3927169069.34, "res_2022": 1509233162.35, "all_pp_2022": 11.758132041521456, "res_pp_2022": 4.518716279087174, "pop_2023": 336755000.0, "all_2023": 3874253362.2, "res_2023": 1450025183.91, "all_pp_2023": 11.5046647034194, "res_pp_2023": 4.305875737286752, "pop_2024": 340004000.0, "all_2024": 3975381831.63, "res_2024": 1482873585.88, "all_pp_2024": 11.692161949947648, "res_pp_2024": 4.3613415897460035, "all_pp_pct": -1.8428392211309097, "res_pp_pct": 3.432118194001288, "all_pct": 17.11388710160966, "pop_pct": 19.312626987496895}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q235.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
