"""Reprint the figures of question q638 of chain 920 from q638.csv alone.

How much of Liechtenstein's electricity does it make itself?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q638.py [q638.csv]
"""
import csv, os, sys

SPEC = [["val", "g1985", "gen1985"], ["val", "c1985", "con1985"], ["share", "own_share_pct_1985", "g1985", "c1985"], ["val", "g1986", "gen1986"], ["val", "c1986", "con1986"], ["share", "own_share_pct_1986", "g1986", "c1986"], ["val", "g1987", "gen1987"], ["val", "c1987", "con1987"], ["share", "own_share_pct_1987", "g1987", "c1987"], ["val", "g1988", "gen1988"], ["val", "c1988", "con1988"], ["share", "own_share_pct_1988", "g1988", "c1988"], ["val", "g1989", "gen1989"], ["val", "c1989", "con1989"], ["share", "own_share_pct_1989", "g1989", "c1989"], ["val", "g1990", "gen1990"], ["val", "c1990", "con1990"], ["share", "own_share_pct_1990", "g1990", "c1990"], ["val", "g1991", "gen1991"], ["val", "c1991", "con1991"], ["share", "own_share_pct_1991", "g1991", "c1991"], ["val", "g1992", "gen1992"], ["val", "c1992", "con1992"], ["share", "own_share_pct_1992", "g1992", "c1992"], ["val", "g1993", "gen1993"], ["val", "c1993", "con1993"], ["share", "own_share_pct_1993", "g1993", "c1993"], ["val", "g1994", "gen1994"], ["val", "c1994", "con1994"], ["share", "own_share_pct_1994", "g1994", "c1994"], ["val", "g1995", "gen1995"], ["val", "c1995", "con1995"], ["share", "own_share_pct_1995", "g1995", "c1995"], ["val", "g1996", "gen1996"], ["val", "c1996", "con1996"], ["share", "own_share_pct_1996", "g1996", "c1996"], ["val", "g1997", "gen1997"], ["val", "c1997", "con1997"], ["share", "own_share_pct_1997", "g1997", "c1997"], ["val", "g1998", "gen1998"], ["val", "c1998", "con1998"], ["share", "own_share_pct_1998", "g1998", "c1998"], ["val", "g1999", "gen1999"], ["val", "c1999", "con1999"], ["share", "own_share_pct_1999", "g1999", "c1999"], ["val", "g2000", "gen2000"], ["val", "c2000", "con2000"], ["share", "own_share_pct_2000", "g2000", "c2000"], ["val", "g2001", "gen2001"], ["val", "c2001", "con2001"], ["share", "own_share_pct_2001", "g2001", "c2001"], ["val", "g2002", "gen2002"], ["val", "c2002", "con2002"], ["share", "own_share_pct_2002", "g2002", "c2002"], ["val", "g2003", "gen2003"], ["val", "c2003", "con2003"], ["share", "own_share_pct_2003", "g2003", "c2003"], ["val", "g2004", "gen2004"], ["val", "c2004", "con2004"], ["share", "own_share_pct_2004", "g2004", "c2004"], ["val", "g2005", "gen2005"], ["val", "c2005", "con2005"], ["share", "own_share_pct_2005", "g2005", "c2005"], ["val", "g2006", "gen2006"], ["val", "c2006", "con2006"], ["share", "own_share_pct_2006", "g2006", "c2006"], ["val", "g2007", "gen2007"], ["val", "c2007", "con2007"], ["share", "own_share_pct_2007", "g2007", "c2007"], ["val", "g2008", "gen2008"], ["val", "c2008", "con2008"], ["share", "own_share_pct_2008", "g2008", "c2008"], ["val", "g2009", "gen2009"], ["val", "c2009", "con2009"], ["share", "own_share_pct_2009", "g2009", "c2009"], ["val", "g2010", "gen2010"], ["val", "c2010", "con2010"], ["share", "own_share_pct_2010", "g2010", "c2010"], ["val", "g2011", "gen2011"], ["val", "c2011", "con2011"], ["share", "own_share_pct_2011", "g2011", "c2011"], ["val", "g2012", "gen2012"], ["val", "c2012", "con2012"], ["share", "own_share_pct_2012", "g2012", "c2012"], ["val", "g2013", "gen2013"], ["val", "c2013", "con2013"], ["share", "own_share_pct_2013", "g2013", "c2013"], ["val", "g2014", "gen2014"], ["val", "c2014", "con2014"], ["share", "own_share_pct_2014", "g2014", "c2014"], ["val", "g2015", "gen2015"], ["val", "c2015", "con2015"], ["share", "own_share_pct_2015", "g2015", "c2015"], ["val", "g2016", "gen2016"], ["val", "c2016", "con2016"], ["share", "own_share_pct_2016", "g2016", "c2016"], ["val", "g2017", "gen2017"], ["val", "c2017", "con2017"], ["share", "own_share_pct_2017", "g2017", "c2017"], ["val", "g2018", "gen2018"], ["val", "c2018", "con2018"], ["share", "own_share_pct_2018", "g2018", "c2018"], ["val", "g2019", "gen2019"], ["val", "c2019", "con2019"], ["share", "own_share_pct_2019", "g2019", "c2019"], ["val", "g2020", "gen2020"], ["val", "c2020", "con2020"], ["share", "own_share_pct_2020", "g2020", "c2020"], ["val", "g2021", "gen2021"], ["val", "c2021", "con2021"], ["share", "own_share_pct_2021", "g2021", "c2021"], ["val", "g2022", "gen2022"], ["val", "c2022", "con2022"], ["share", "own_share_pct_2022", "g2022", "c2022"], ["val", "g2023", "gen2023"], ["val", "c2023", "con2023"], ["share", "own_share_pct_2023", "g2023", "c2023"], ["val", "g2024", "gen2024"], ["val", "c2024", "con2024"], ["share", "own_share_pct_2024", "g2024", "c2024"], ["val", "g2025", "gen2025"], ["val", "c2025", "con2025"], ["share", "own_share_pct_2025", "g2025", "c2025"], ["val", "imp", "imp2025"], ["share", "imports_share_pct_2025", "imp", "c2025"], ["scale", "production_mwh_2025", "g2025", 1], ["scale", "consumption_mwh_2025", "c2025", 1], ["scale", "production_mwh_2015", "g2015", 1]]
EXPECTED = {"g1985": 48878.0, "c1985": 172982.0, "own_share_pct_1985": 28.256119133782704, "g1986": 44351.0, "c1986": 183170.0, "own_share_pct_1986": 24.213026150570506, "g1987": 48776.0, "c1987": 196823.0, "own_share_pct_1987": 24.78165661533459, "g1988": 61133.0, "c1988": 204672.0, "own_share_pct_1988": 29.868765634771734, "g1989": 64759.0, "c1989": 215127.0, "own_share_pct_1989": 30.102683531123475, "g1990": 55535.0, "c1990": 221915.0, "own_share_pct_1990": 25.025347542978167, "g1991": 55724.0, "c1991": 225761.0, "own_share_pct_1991": 24.68273971146478, "g1992": 64896.0, "c1992": 233791.0, "own_share_pct_1992": 27.75812584744494, "g1993": 70669.0, "c1993": 235382.0, "own_share_pct_1993": 30.023111367904086, "g1994": 67173.0, "c1994": 242003.0, "own_share_pct_1994": 27.7570939203233, "g1995": 73064.0, "c1995": 252593.0, "own_share_pct_1995": 28.92558384436623, "g1996": 68461.0, "c1996": 259303.0, "own_share_pct_1996": 26.40193133129968, "g1997": 66898.0, "c1997": 263372.0, "own_share_pct_1997": 25.400574092918006, "g1998": 72916.0, "c1998": 283639.0, "own_share_pct_1998": 25.70732515627259, "g1999": 76579.0, "c1999": 295031.0, "own_share_pct_1999": 25.956255444343135, "g2000": 81035.0, "c2000": 302018.0, "own_share_pct_2000": 26.831182247415718, "g2001": 80603.0, "c2001": 313450.0, "own_share_pct_2001": 25.714787047375975, "g2002": 80857.0, "c2002": 318340.0, "own_share_pct_2002": 25.399572783816044, "g2003": 59249.0, "c2003": 329582.0, "own_share_pct_2003": 17.977013307765592, "g2004": 68915.0, "c2004": 344715.0, "own_share_pct_2004": 19.991877347954105, "g2005": 67756.0, "c2005": 353128.0, "own_share_pct_2005": 19.187376815205816, "g2006": 67135.0, "c2006": 369497.0, "own_share_pct_2006": 18.169295014573866, "g2007": 72273.0, "c2007": 379013.0, "own_share_pct_2007": 19.068739066997704, "g2008": 71393.0, "c2008": 386290.0, "own_share_pct_2008": 18.481710631908673, "g2009": 71000.0, "c2009": 377558.0, "own_share_pct_2009": 18.805057765959138, "g2010": 78972.0, "c2010": 396580.0, "own_share_pct_2010": 19.913258358969184, "g2011": 72239.0, "c2011": 398241.0, "own_share_pct_2011": 18.139518532747758, "g2012": 85862.0, "c2012": 404008.0, "own_share_pct_2012": 21.252549454466248, "g2013": 85303.4, "c2013": 403893.4, "own_share_pct_2013": 21.120275795544067, "g2014": 41445.954, "c2014": 396366.954, "own_share_pct_2014": 10.456460505029892, "g2015": 70048.48, "c2015": 395207.48, "own_share_pct_2015": 17.724482340263396, "g2016": 89845.1, "c2016": 398915.1, "own_share_pct_2016": 22.522361274366403, "g2017": 92762.803, "c2017": 406592.803, "own_share_pct_2017": 22.814669201117166, "g2018": 88958.0, "c2018": 409647.0, "own_share_pct_2018": 21.71576991897902, "g2019": 102582.107, "c2019": 409973.107, "own_share_pct_2019": 25.021667335852836, "g2020": 103715.9, "c2020": 402322.9, "own_share_pct_2020": 25.779268343909827, "g2021": 106776.639, "c2021": 417594.639, "own_share_pct_2021": 25.56944678592964, "g2022": 103291.88, "c2022": 412116.88, "own_share_pct_2022": 25.063734346431044, "g2023": 125494.137, "c2023": 401452.137, "own_share_pct_2023": 31.260049563517455, "g2024": 142309.084, "c2024": 409996.084, "own_share_pct_2024": 34.70986420445909, "g2025": 136358.697, "c2025": 407584.697, "own_share_pct_2025": 33.455303401638744, "imp": 271226.0, "imports_share_pct_2025": 66.54469659836126, "production_mwh_2025": 136358.697, "consumption_mwh_2025": 407584.697, "production_mwh_2015": 70048.48}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q638.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
