"""Reprint the figures of question q238 of chain 920 from q238.csv alone.

How many tons of CO2 did the country's power plants put out for each American in 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q238.py [q238.csv]
"""
import csv, os, sys

SPEC = [["val", "co2_1990", "co21990"], ["val", "pop_1990", "pop1990"], ["ratio", "t_pp_1990", "co2_1990", "pop_1990"], ["val", "co2_1991", "co21991"], ["val", "pop_1991", "pop1991"], ["ratio", "t_pp_1991", "co2_1991", "pop_1991"], ["val", "co2_1992", "co21992"], ["val", "pop_1992", "pop1992"], ["ratio", "t_pp_1992", "co2_1992", "pop_1992"], ["val", "co2_1993", "co21993"], ["val", "pop_1993", "pop1993"], ["ratio", "t_pp_1993", "co2_1993", "pop_1993"], ["val", "co2_1994", "co21994"], ["val", "pop_1994", "pop1994"], ["ratio", "t_pp_1994", "co2_1994", "pop_1994"], ["val", "co2_1995", "co21995"], ["val", "pop_1995", "pop1995"], ["ratio", "t_pp_1995", "co2_1995", "pop_1995"], ["val", "co2_1996", "co21996"], ["val", "pop_1996", "pop1996"], ["ratio", "t_pp_1996", "co2_1996", "pop_1996"], ["val", "co2_1997", "co21997"], ["val", "pop_1997", "pop1997"], ["ratio", "t_pp_1997", "co2_1997", "pop_1997"], ["val", "co2_1998", "co21998"], ["val", "pop_1998", "pop1998"], ["ratio", "t_pp_1998", "co2_1998", "pop_1998"], ["val", "co2_1999", "co21999"], ["val", "pop_1999", "pop1999"], ["ratio", "t_pp_1999", "co2_1999", "pop_1999"], ["val", "co2_2000", "co22000"], ["val", "pop_2000", "pop2000"], ["ratio", "t_pp_2000", "co2_2000", "pop_2000"], ["val", "co2_2001", "co22001"], ["val", "pop_2001", "pop2001"], ["ratio", "t_pp_2001", "co2_2001", "pop_2001"], ["val", "co2_2002", "co22002"], ["val", "pop_2002", "pop2002"], ["ratio", "t_pp_2002", "co2_2002", "pop_2002"], ["val", "co2_2003", "co22003"], ["val", "pop_2003", "pop2003"], ["ratio", "t_pp_2003", "co2_2003", "pop_2003"], ["val", "co2_2004", "co22004"], ["val", "pop_2004", "pop2004"], ["ratio", "t_pp_2004", "co2_2004", "pop_2004"], ["val", "co2_2005", "co22005"], ["val", "pop_2005", "pop2005"], ["ratio", "t_pp_2005", "co2_2005", "pop_2005"], ["val", "co2_2006", "co22006"], ["val", "pop_2006", "pop2006"], ["ratio", "t_pp_2006", "co2_2006", "pop_2006"], ["val", "co2_2007", "co22007"], ["val", "pop_2007", "pop2007"], ["ratio", "t_pp_2007", "co2_2007", "pop_2007"], ["val", "co2_2008", "co22008"], ["val", "pop_2008", "pop2008"], ["ratio", "t_pp_2008", "co2_2008", "pop_2008"], ["val", "co2_2009", "co22009"], ["val", "pop_2009", "pop2009"], ["ratio", "t_pp_2009", "co2_2009", "pop_2009"], ["val", "co2_2010", "co22010"], ["val", "pop_2010", "pop2010"], ["ratio", "t_pp_2010", "co2_2010", "pop_2010"], ["val", "co2_2011", "co22011"], ["val", "pop_2011", "pop2011"], ["ratio", "t_pp_2011", "co2_2011", "pop_2011"], ["val", "co2_2012", "co22012"], ["val", "pop_2012", "pop2012"], ["ratio", "t_pp_2012", "co2_2012", "pop_2012"], ["val", "co2_2013", "co22013"], ["val", "pop_2013", "pop2013"], ["ratio", "t_pp_2013", "co2_2013", "pop_2013"], ["val", "co2_2014", "co22014"], ["val", "pop_2014", "pop2014"], ["ratio", "t_pp_2014", "co2_2014", "pop_2014"], ["val", "co2_2015", "co22015"], ["val", "pop_2015", "pop2015"], ["ratio", "t_pp_2015", "co2_2015", "pop_2015"], ["val", "co2_2016", "co22016"], ["val", "pop_2016", "pop2016"], ["ratio", "t_pp_2016", "co2_2016", "pop_2016"], ["val", "co2_2017", "co22017"], ["val", "pop_2017", "pop2017"], ["ratio", "t_pp_2017", "co2_2017", "pop_2017"], ["val", "co2_2018", "co22018"], ["val", "pop_2018", "pop2018"], ["ratio", "t_pp_2018", "co2_2018", "pop_2018"], ["val", "co2_2019", "co22019"], ["val", "pop_2019", "pop2019"], ["ratio", "t_pp_2019", "co2_2019", "pop_2019"], ["val", "co2_2020", "co22020"], ["val", "pop_2020", "pop2020"], ["ratio", "t_pp_2020", "co2_2020", "pop_2020"], ["val", "co2_2021", "co22021"], ["val", "pop_2021", "pop2021"], ["ratio", "t_pp_2021", "co2_2021", "pop_2021"], ["val", "co2_2022", "co22022"], ["val", "pop_2022", "pop2022"], ["ratio", "t_pp_2022", "co2_2022", "pop_2022"], ["val", "co2_2023", "co22023"], ["val", "pop_2023", "pop2023"], ["ratio", "t_pp_2023", "co2_2023", "pop_2023"], ["val", "co2_2024", "co22024"], ["val", "pop_2024", "pop2024"], ["ratio", "t_pp_2024", "co2_2024", "pop_2024"], ["pct", "t_pp_pct_first", "t_pp_2024", "t_pp_1990"], ["pct", "co2_pct_first", "co2_2024", "co2_1990"]]
EXPECTED = {"co2_1990": 1953699000.0, "pop_1990": 249623000.0, "t_pp_1990": 7.826598510553915, "co2_1991": 1950466000.0, "pop_1991": 252981000.0, "t_pp_1991": 7.709930785315893, "co2_1992": 1972275000.0, "pop_1992": 256514000.0, "t_pp_1992": 7.6887616270456975, "co2_1993": 2057053000.0, "pop_1993": 259919000.0, "t_pp_1993": 7.9142078878419815, "co2_1994": 2088138000.0, "pop_1994": 263126000.0, "t_pp_1994": 7.935886229411005, "co2_1995": 2108006000.0, "pop_1995": 266278000.0, "t_pp_1995": 7.916560887493522, "co2_1996": 2186980000.0, "pop_1996": 269394000.0, "t_pp_1996": 8.118146655085116, "co2_1997": 2259322000.0, "pop_1997": 272647000.0, "t_pp_1997": 8.28661969506358, "co2_1998": 2351600000.0, "pop_1998": 275854000.0, "t_pp_1998": 8.524799350380999, "co2_1999": 2366302000.0, "pop_1999": 279040000.0, "t_pp_1999": 8.480153383027522, "co2_2000": 2470834000.0, "pop_2000": 282162000.0, "t_pp_2000": 8.756792197390151, "co2_2001": 2418607000.0, "pop_2001": 284969000.0, "t_pp_2001": 8.487263526909945, "co2_2002": 2423963000.0, "pop_2002": 287625000.0, "t_pp_2002": 8.427511516731856, "co2_2003": 2445094000.0, "pop_2003": 290108000.0, "t_pp_2003": 8.428219835371655, "co2_2004": 2486982000.0, "pop_2004": 292805000.0, "t_pp_2004": 8.493645941838425, "co2_2005": 2543838000.0, "pop_2005": 295517000.0, "t_pp_2005": 8.60809361221182, "co2_2006": 2488918000.0, "pop_2006": 298380000.0, "t_pp_2006": 8.341437093638984, "co2_2007": 2547032000.0, "pop_2007": 301231000.0, "t_pp_2007": 8.455411295650181, "co2_2008": 2484012000.0, "pop_2008": 304094000.0, "t_pp_2008": 8.168566298578728, "co2_2009": 2269508000.0, "pop_2009": 306772000.0, "t_pp_2009": 7.39802850325323, "co2_2010": 2388596000.0, "pop_2010": 309327000.0, "t_pp_2010": 7.721912409844598, "co2_2011": 2287071000.0, "pop_2011": 311583000.0, "t_pp_2011": 7.3401661836493, "co2_2012": 2156875000.0, "pop_2012": 313878000.0, "t_pp_2012": 6.8716985580384735, "co2_2013": 2173806000.0, "pop_2013": 316060000.0, "t_pp_2013": 6.877826994874391, "co2_2014": 2168284000.0, "pop_2014": 318386000.0, "t_pp_2014": 6.810236631007645, "co2_2015": 2031452000.0, "pop_2015": 320739000.0, "t_pp_2015": 6.33366070231559, "co2_2016": 1928401000.0, "pop_2016": 323072000.0, "t_pp_2016": 5.968951193541997, "co2_2017": 1849750000.0, "pop_2017": 325122000.0, "t_pp_2017": 5.689402747276407, "co2_2018": 1872330000.0, "pop_2018": 326838000.0, "t_pp_2018": 5.728617847373928, "co2_2019": 1724873000.0, "pop_2019": 328330000.0, "t_pp_2019": 5.2534736393262875, "co2_2020": 1553586000.0, "pop_2020": 331578000.0, "t_pp_2020": 4.685431482185187, "co2_2021": 1651911000.0, "pop_2021": 332100000.0, "t_pp_2021": 4.974137308039747, "co2_2022": 1650367000.0, "pop_2022": 333996000.0, "t_pp_2022": 4.941277739853172, "co2_2023": 1531554000.0, "pop_2023": 336755000.0, "t_pp_2023": 4.547977015931464, "co2_2024": 1537073000.0, "pop_2024": 340004000.0, "t_pp_2024": 4.520749755885225, "t_pp_pct_first": -42.23863981537905, "co2_pct_first": -21.324984043089547}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q238.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
