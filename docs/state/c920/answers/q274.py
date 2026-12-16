"""Reprint the figures of question q274 of chain 920 from q274.csv alone.

How much natural gas do American homes burn for each American, against 2001?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q274.py [q274.csv]
"""
import csv, os, sys

SPEC = [["sum", "mmcf_2001", "g2001"], ["val", "pop_2001", "pop2001"], ["scale", "cf_2001", "mmcf_2001", 1000000.0], ["ratio", "cf_pp_2001", "cf_2001", "pop_2001"], ["sum", "mmcf_2002", "g2002"], ["val", "pop_2002", "pop2002"], ["scale", "cf_2002", "mmcf_2002", 1000000.0], ["ratio", "cf_pp_2002", "cf_2002", "pop_2002"], ["sum", "mmcf_2003", "g2003"], ["val", "pop_2003", "pop2003"], ["scale", "cf_2003", "mmcf_2003", 1000000.0], ["ratio", "cf_pp_2003", "cf_2003", "pop_2003"], ["sum", "mmcf_2004", "g2004"], ["val", "pop_2004", "pop2004"], ["scale", "cf_2004", "mmcf_2004", 1000000.0], ["ratio", "cf_pp_2004", "cf_2004", "pop_2004"], ["sum", "mmcf_2005", "g2005"], ["val", "pop_2005", "pop2005"], ["scale", "cf_2005", "mmcf_2005", 1000000.0], ["ratio", "cf_pp_2005", "cf_2005", "pop_2005"], ["sum", "mmcf_2006", "g2006"], ["val", "pop_2006", "pop2006"], ["scale", "cf_2006", "mmcf_2006", 1000000.0], ["ratio", "cf_pp_2006", "cf_2006", "pop_2006"], ["sum", "mmcf_2007", "g2007"], ["val", "pop_2007", "pop2007"], ["scale", "cf_2007", "mmcf_2007", 1000000.0], ["ratio", "cf_pp_2007", "cf_2007", "pop_2007"], ["sum", "mmcf_2008", "g2008"], ["val", "pop_2008", "pop2008"], ["scale", "cf_2008", "mmcf_2008", 1000000.0], ["ratio", "cf_pp_2008", "cf_2008", "pop_2008"], ["sum", "mmcf_2009", "g2009"], ["val", "pop_2009", "pop2009"], ["scale", "cf_2009", "mmcf_2009", 1000000.0], ["ratio", "cf_pp_2009", "cf_2009", "pop_2009"], ["sum", "mmcf_2010", "g2010"], ["val", "pop_2010", "pop2010"], ["scale", "cf_2010", "mmcf_2010", 1000000.0], ["ratio", "cf_pp_2010", "cf_2010", "pop_2010"], ["sum", "mmcf_2011", "g2011"], ["val", "pop_2011", "pop2011"], ["scale", "cf_2011", "mmcf_2011", 1000000.0], ["ratio", "cf_pp_2011", "cf_2011", "pop_2011"], ["sum", "mmcf_2012", "g2012"], ["val", "pop_2012", "pop2012"], ["scale", "cf_2012", "mmcf_2012", 1000000.0], ["ratio", "cf_pp_2012", "cf_2012", "pop_2012"], ["sum", "mmcf_2013", "g2013"], ["val", "pop_2013", "pop2013"], ["scale", "cf_2013", "mmcf_2013", 1000000.0], ["ratio", "cf_pp_2013", "cf_2013", "pop_2013"], ["sum", "mmcf_2014", "g2014"], ["val", "pop_2014", "pop2014"], ["scale", "cf_2014", "mmcf_2014", 1000000.0], ["ratio", "cf_pp_2014", "cf_2014", "pop_2014"], ["sum", "mmcf_2015", "g2015"], ["val", "pop_2015", "pop2015"], ["scale", "cf_2015", "mmcf_2015", 1000000.0], ["ratio", "cf_pp_2015", "cf_2015", "pop_2015"], ["sum", "mmcf_2016", "g2016"], ["val", "pop_2016", "pop2016"], ["scale", "cf_2016", "mmcf_2016", 1000000.0], ["ratio", "cf_pp_2016", "cf_2016", "pop_2016"], ["sum", "mmcf_2017", "g2017"], ["val", "pop_2017", "pop2017"], ["scale", "cf_2017", "mmcf_2017", 1000000.0], ["ratio", "cf_pp_2017", "cf_2017", "pop_2017"], ["sum", "mmcf_2018", "g2018"], ["val", "pop_2018", "pop2018"], ["scale", "cf_2018", "mmcf_2018", 1000000.0], ["ratio", "cf_pp_2018", "cf_2018", "pop_2018"], ["sum", "mmcf_2019", "g2019"], ["val", "pop_2019", "pop2019"], ["scale", "cf_2019", "mmcf_2019", 1000000.0], ["ratio", "cf_pp_2019", "cf_2019", "pop_2019"], ["sum", "mmcf_2020", "g2020"], ["val", "pop_2020", "pop2020"], ["scale", "cf_2020", "mmcf_2020", 1000000.0], ["ratio", "cf_pp_2020", "cf_2020", "pop_2020"], ["sum", "mmcf_2021", "g2021"], ["val", "pop_2021", "pop2021"], ["scale", "cf_2021", "mmcf_2021", 1000000.0], ["ratio", "cf_pp_2021", "cf_2021", "pop_2021"], ["sum", "mmcf_2022", "g2022"], ["val", "pop_2022", "pop2022"], ["scale", "cf_2022", "mmcf_2022", 1000000.0], ["ratio", "cf_pp_2022", "cf_2022", "pop_2022"], ["sum", "mmcf_2023", "g2023"], ["val", "pop_2023", "pop2023"], ["scale", "cf_2023", "mmcf_2023", 1000000.0], ["ratio", "cf_pp_2023", "cf_2023", "pop_2023"], ["sum", "mmcf_2024", "g2024"], ["val", "pop_2024", "pop2024"], ["scale", "cf_2024", "mmcf_2024", 1000000.0], ["ratio", "cf_pp_2024", "cf_2024", "pop_2024"], ["pct", "cf_pp_pct", "cf_pp_2024", "cf_pp_2001"], ["pct", "mmcf_pct", "mmcf_2024", "mmcf_2001"], ["pct", "pop_pct", "pop_2024", "pop_2001"]]
EXPECTED = {"mmcf_2001": 4771340.0, "pop_2001": 284969000.0, "cf_2001": 4771340000000.0, "cf_pp_2001": 16743.3650677793, "mmcf_2002": 4888818.0, "pop_2002": 287625000.0, "cf_2002": 4888818000000.0, "cf_pp_2002": 16997.194263363755, "mmcf_2003": 5079351.0, "pop_2003": 290108000.0, "cf_2003": 5079351000000.0, "cf_pp_2003": 17508.48304769258, "mmcf_2004": 4868797.0, "pop_2004": 292805000.0, "cf_2004": 4868797000000.0, "cf_pp_2004": 16628.121104489335, "mmcf_2005": 4826775.0, "pop_2005": 295517000.0, "cf_2005": 4826775000000.0, "cf_pp_2005": 16333.324309599786, "mmcf_2006": 4368467.0, "pop_2006": 298380000.0, "cf_2006": 4368467000000.0, "cf_pp_2006": 14640.615993029023, "mmcf_2007": 4722358.0, "pop_2007": 301231000.0, "cf_2007": 4722358000000.0, "cf_pp_2007": 15676.865926813642, "mmcf_2008": 4892277.0, "pop_2008": 304094000.0, "cf_2008": 4892277000000.0, "cf_pp_2008": 16088.041855478898, "mmcf_2009": 4778907.0, "pop_2009": 306772000.0, "cf_2009": 4778907000000.0, "cf_pp_2009": 15578.041672642876, "mmcf_2010": 4782411.0, "pop_2010": 309327000.0, "cf_2010": 4782411000000.0, "cf_pp_2010": 15460.696932372537, "mmcf_2011": 4713779.0, "pop_2011": 311583000.0, "cf_2011": 4713779000000.0, "cf_pp_2011": 15128.485828816078, "mmcf_2012": 4149519.0, "pop_2012": 313878000.0, "cf_2012": 4149519000000.0, "cf_pp_2012": 13220.165159711734, "mmcf_2013": 4897371.0, "pop_2013": 316060000.0, "cf_2013": 4897371000000.0, "cf_pp_2013": 15495.06739226729, "mmcf_2014": 5087471.0, "pop_2014": 318386000.0, "cf_2014": 5087471000000.0, "cf_pp_2014": 15978.940656938434, "mmcf_2015": 4612887.0, "pop_2015": 320739000.0, "cf_2015": 4612887000000.0, "cf_pp_2015": 14382.05830909244, "mmcf_2016": 4346587.0, "pop_2016": 323072000.0, "cf_2016": 4346587000000.0, "cf_pp_2016": 13453.926678882726, "mmcf_2017": 4413323.0, "pop_2017": 325122000.0, "cf_2017": 4413323000000.0, "cf_pp_2017": 13574.359778790731, "mmcf_2018": 4997554.0, "pop_2018": 326838000.0, "cf_2018": 4997554000000.0, "cf_pp_2018": 15290.614922377446, "mmcf_2019": 5018519.0, "pop_2019": 328330000.0, "cf_2019": 5018519000000.0, "cf_pp_2019": 15284.984619133189, "mmcf_2020": 4674457.0, "pop_2020": 331578000.0, "cf_2020": 4674457000000.0, "cf_pp_2020": 14097.609009041613, "mmcf_2021": 4716660.0, "pop_2021": 332100000.0, "cf_2021": 4716660000000.0, "cf_pp_2021": 14202.52935862692, "mmcf_2022": 4964255.0, "pop_2022": 333996000.0, "cf_2022": 4964255000000.0, "cf_pp_2022": 14863.21692475359, "mmcf_2023": 4524344.0, "pop_2023": 336755000.0, "cf_2023": 4524344000000.0, "cf_pp_2023": 13435.120488188742, "mmcf_2024": 4389002.0, "pop_2024": 340004000.0, "cf_2024": 4389002000000.0, "cf_pp_2024": 12908.67754497006, "cf_pp_pct": -22.902728975244415, "mmcf_pct": -8.01322060469386, "pop_pct": 19.312626987496895}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q274.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
