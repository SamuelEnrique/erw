"""Reprint the figures of question q247 of chain 920 from q247.csv alone.

How much does the country spend on energy for each American, every fuel and every use, and is it more than in 2001?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q247.py [q247.csv]
"""
import csv, os, sys

SPEC = [["val", "usd_1990", "usd1990"], ["val", "pop_1990", "pop1990"], ["ratio", "pp_1990", "usd_1990", "pop_1990"], ["val", "usd_1991", "usd1991"], ["val", "pop_1991", "pop1991"], ["ratio", "pp_1991", "usd_1991", "pop_1991"], ["val", "usd_1992", "usd1992"], ["val", "pop_1992", "pop1992"], ["ratio", "pp_1992", "usd_1992", "pop_1992"], ["val", "usd_1993", "usd1993"], ["val", "pop_1993", "pop1993"], ["ratio", "pp_1993", "usd_1993", "pop_1993"], ["val", "usd_1994", "usd1994"], ["val", "pop_1994", "pop1994"], ["ratio", "pp_1994", "usd_1994", "pop_1994"], ["val", "usd_1995", "usd1995"], ["val", "pop_1995", "pop1995"], ["ratio", "pp_1995", "usd_1995", "pop_1995"], ["val", "usd_1996", "usd1996"], ["val", "pop_1996", "pop1996"], ["ratio", "pp_1996", "usd_1996", "pop_1996"], ["val", "usd_1997", "usd1997"], ["val", "pop_1997", "pop1997"], ["ratio", "pp_1997", "usd_1997", "pop_1997"], ["val", "usd_1998", "usd1998"], ["val", "pop_1998", "pop1998"], ["ratio", "pp_1998", "usd_1998", "pop_1998"], ["val", "usd_1999", "usd1999"], ["val", "pop_1999", "pop1999"], ["ratio", "pp_1999", "usd_1999", "pop_1999"], ["val", "usd_2000", "usd2000"], ["val", "pop_2000", "pop2000"], ["ratio", "pp_2000", "usd_2000", "pop_2000"], ["val", "usd_2001", "usd2001"], ["val", "pop_2001", "pop2001"], ["ratio", "pp_2001", "usd_2001", "pop_2001"], ["val", "usd_2002", "usd2002"], ["val", "pop_2002", "pop2002"], ["ratio", "pp_2002", "usd_2002", "pop_2002"], ["val", "usd_2003", "usd2003"], ["val", "pop_2003", "pop2003"], ["ratio", "pp_2003", "usd_2003", "pop_2003"], ["val", "usd_2004", "usd2004"], ["val", "pop_2004", "pop2004"], ["ratio", "pp_2004", "usd_2004", "pop_2004"], ["val", "usd_2005", "usd2005"], ["val", "pop_2005", "pop2005"], ["ratio", "pp_2005", "usd_2005", "pop_2005"], ["val", "usd_2006", "usd2006"], ["val", "pop_2006", "pop2006"], ["ratio", "pp_2006", "usd_2006", "pop_2006"], ["val", "usd_2007", "usd2007"], ["val", "pop_2007", "pop2007"], ["ratio", "pp_2007", "usd_2007", "pop_2007"], ["val", "usd_2008", "usd2008"], ["val", "pop_2008", "pop2008"], ["ratio", "pp_2008", "usd_2008", "pop_2008"], ["val", "usd_2009", "usd2009"], ["val", "pop_2009", "pop2009"], ["ratio", "pp_2009", "usd_2009", "pop_2009"], ["val", "usd_2010", "usd2010"], ["val", "pop_2010", "pop2010"], ["ratio", "pp_2010", "usd_2010", "pop_2010"], ["val", "usd_2011", "usd2011"], ["val", "pop_2011", "pop2011"], ["ratio", "pp_2011", "usd_2011", "pop_2011"], ["val", "usd_2012", "usd2012"], ["val", "pop_2012", "pop2012"], ["ratio", "pp_2012", "usd_2012", "pop_2012"], ["val", "usd_2013", "usd2013"], ["val", "pop_2013", "pop2013"], ["ratio", "pp_2013", "usd_2013", "pop_2013"], ["val", "usd_2014", "usd2014"], ["val", "pop_2014", "pop2014"], ["ratio", "pp_2014", "usd_2014", "pop_2014"], ["val", "usd_2015", "usd2015"], ["val", "pop_2015", "pop2015"], ["ratio", "pp_2015", "usd_2015", "pop_2015"], ["val", "usd_2016", "usd2016"], ["val", "pop_2016", "pop2016"], ["ratio", "pp_2016", "usd_2016", "pop_2016"], ["val", "usd_2017", "usd2017"], ["val", "pop_2017", "pop2017"], ["ratio", "pp_2017", "usd_2017", "pop_2017"], ["val", "usd_2018", "usd2018"], ["val", "pop_2018", "pop2018"], ["ratio", "pp_2018", "usd_2018", "pop_2018"], ["val", "usd_2019", "usd2019"], ["val", "pop_2019", "pop2019"], ["ratio", "pp_2019", "usd_2019", "pop_2019"], ["val", "usd_2020", "usd2020"], ["val", "pop_2020", "pop2020"], ["ratio", "pp_2020", "usd_2020", "pop_2020"], ["val", "usd_2021", "usd2021"], ["val", "pop_2021", "pop2021"], ["ratio", "pp_2021", "usd_2021", "pop_2021"], ["val", "usd_2022", "usd2022"], ["val", "pop_2022", "pop2022"], ["ratio", "pp_2022", "usd_2022", "pop_2022"], ["val", "usd_2023", "usd2023"], ["val", "pop_2023", "pop2023"], ["ratio", "pp_2023", "usd_2023", "pop_2023"], ["val", "usd_2024", "usd2024"], ["val", "pop_2024", "pop2024"], ["ratio", "pp_2024", "usd_2024", "pop_2024"], ["pct", "pp_pct_2001", "pp_2024", "pp_2001"]]
EXPECTED = {"usd_1990": 474652200000.0, "pop_1990": 249623000.0, "pp_1990": 1901.4762261490328, "usd_1991": 472439600000.0, "pop_1991": 252981000.0, "pp_1991": 1867.4904439463833, "usd_1992": 476845000000.0, "pop_1992": 256514000.0, "pp_1992": 1858.9433715118862, "usd_1993": 492274600000.0, "pop_1993": 259919000.0, "pp_1993": 1893.9538856336012, "usd_1994": 504856400000.0, "pop_1994": 263126000.0, "pp_1994": 1918.6868648480195, "usd_1995": 514623500000.0, "pop_1995": 266278000.0, "pp_1995": 1932.6549696182185, "usd_1996": 560292900000.0, "pop_1996": 269394000.0, "pp_1996": 2079.8269449208224, "usd_1997": 567961800000.0, "pop_1997": 272647000.0, "pp_1997": 2083.1397374627263, "usd_1998": 526282600000.0, "pop_1998": 275854000.0, "pp_1998": 1907.8302290341992, "usd_1999": 558626700000.0, "pop_1999": 279040000.0, "pp_1999": 2001.9592173165138, "usd_2000": 687710900000.0, "pop_2000": 282162000.0, "pp_2000": 2437.290988864553, "usd_2001": 696242100000.0, "pop_2001": 284969000.0, "pp_2001": 2443.22049064986, "usd_2002": 663964400000.0, "pop_2002": 287625000.0, "pp_2002": 2308.437722729248, "usd_2003": 755070300000.0, "pop_2003": 290108000.0, "pp_2003": 2602.721400306093, "usd_2004": 871210200000.0, "pop_2004": 292805000.0, "pp_2004": 2975.39386280972, "usd_2005": 1045730400000.0, "pop_2005": 295517000.0, "pp_2005": 3538.647184425938, "usd_2006": 1158820600000.0, "pop_2006": 298380000.0, "pp_2006": 3883.707353039748, "usd_2007": 1233868700000.0, "pop_2007": 301231000.0, "pp_2007": 4096.088052026518, "usd_2008": 1408759300000.0, "pop_2008": 304094000.0, "pp_2008": 4632.644182390971, "usd_2009": 1066508700000.0, "pop_2009": 306772000.0, "pp_2009": 3476.5516409581055, "usd_2010": 1214267200000.0, "pop_2010": 309327000.0, "pp_2010": 3925.513130117966, "usd_2011": 1392401000000.0, "pop_2011": 311583000.0, "pp_2011": 4468.796436262569, "usd_2012": 1355104400000.0, "pop_2012": 313878000.0, "pp_2012": 4317.296529224731, "usd_2013": 1376256000000.0, "pop_2013": 316060000.0, "pp_2013": 4354.41371891413, "usd_2014": 1395259800000.0, "pop_2014": 318386000.0, "pp_2014": 4382.290050441917, "usd_2015": 1128336900000.0, "pop_2015": 320739000.0, "pp_2015": 3517.92859614827, "usd_2016": 1038804800000.0, "pop_2016": 323072000.0, "pp_2016": 3215.3971870047544, "usd_2017": 1136199300000.0, "pop_2017": 325122000.0, "pp_2017": 3494.6859947957996, "usd_2018": 1271888800000.0, "pop_2018": 326838000.0, "pp_2018": 3891.4960928655787, "usd_2019": 1223754500000.0, "pop_2019": 328330000.0, "pp_2019": 3727.2089056741693, "usd_2020": 1007573500000.0, "pop_2020": 331578000.0, "pp_2020": 3038.722412222765, "usd_2021": 1316788400000.0, "pop_2021": 332100000.0, "pp_2021": 3965.0358325805482, "usd_2022": 1719511200000.0, "pop_2022": 333996000.0, "pp_2022": 5148.298782021341, "usd_2023": 1568118500000.0, "pop_2023": 336755000.0, "pp_2023": 4656.555953141007, "usd_2024": 1509651500000.0, "pop_2024": 340004000.0, "pp_2024": 4440.099234126657, "pp_pct_2001": 81.73141765627783}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q247.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
