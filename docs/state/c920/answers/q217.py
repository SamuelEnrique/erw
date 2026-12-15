"""Reprint the figures of question q217 of chain 920 from q217.csv alone.

How much of the coal the US mines is shipped abroad?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q217.py [q217.csv]
"""
import csv, os, sys

SPEC = [["val", "prod_2001", "pro2001"], ["val", "exp_2001", "exp2001"], ["val", "cons_2001", "con2001"], ["share", "exp_share_2001", "exp_2001", "prod_2001"], ["val", "prod_2002", "pro2002"], ["val", "exp_2002", "exp2002"], ["val", "cons_2002", "con2002"], ["share", "exp_share_2002", "exp_2002", "prod_2002"], ["val", "prod_2003", "pro2003"], ["val", "exp_2003", "exp2003"], ["val", "cons_2003", "con2003"], ["share", "exp_share_2003", "exp_2003", "prod_2003"], ["val", "prod_2004", "pro2004"], ["val", "exp_2004", "exp2004"], ["val", "cons_2004", "con2004"], ["share", "exp_share_2004", "exp_2004", "prod_2004"], ["val", "prod_2005", "pro2005"], ["val", "exp_2005", "exp2005"], ["val", "cons_2005", "con2005"], ["share", "exp_share_2005", "exp_2005", "prod_2005"], ["val", "prod_2006", "pro2006"], ["val", "exp_2006", "exp2006"], ["val", "cons_2006", "con2006"], ["share", "exp_share_2006", "exp_2006", "prod_2006"], ["val", "prod_2007", "pro2007"], ["val", "exp_2007", "exp2007"], ["val", "cons_2007", "con2007"], ["share", "exp_share_2007", "exp_2007", "prod_2007"], ["val", "prod_2008", "pro2008"], ["val", "exp_2008", "exp2008"], ["val", "cons_2008", "con2008"], ["share", "exp_share_2008", "exp_2008", "prod_2008"], ["val", "prod_2009", "pro2009"], ["val", "exp_2009", "exp2009"], ["val", "cons_2009", "con2009"], ["share", "exp_share_2009", "exp_2009", "prod_2009"], ["val", "prod_2010", "pro2010"], ["val", "exp_2010", "exp2010"], ["val", "cons_2010", "con2010"], ["share", "exp_share_2010", "exp_2010", "prod_2010"], ["val", "prod_2011", "pro2011"], ["val", "exp_2011", "exp2011"], ["val", "cons_2011", "con2011"], ["share", "exp_share_2011", "exp_2011", "prod_2011"], ["val", "prod_2012", "pro2012"], ["val", "exp_2012", "exp2012"], ["val", "cons_2012", "con2012"], ["share", "exp_share_2012", "exp_2012", "prod_2012"], ["val", "prod_2013", "pro2013"], ["val", "exp_2013", "exp2013"], ["val", "cons_2013", "con2013"], ["share", "exp_share_2013", "exp_2013", "prod_2013"], ["val", "prod_2014", "pro2014"], ["val", "exp_2014", "exp2014"], ["val", "cons_2014", "con2014"], ["share", "exp_share_2014", "exp_2014", "prod_2014"], ["val", "prod_2015", "pro2015"], ["val", "exp_2015", "exp2015"], ["val", "cons_2015", "con2015"], ["share", "exp_share_2015", "exp_2015", "prod_2015"], ["val", "prod_2016", "pro2016"], ["val", "exp_2016", "exp2016"], ["val", "cons_2016", "con2016"], ["share", "exp_share_2016", "exp_2016", "prod_2016"], ["val", "prod_2017", "pro2017"], ["val", "exp_2017", "exp2017"], ["val", "cons_2017", "con2017"], ["share", "exp_share_2017", "exp_2017", "prod_2017"], ["val", "prod_2018", "pro2018"], ["val", "exp_2018", "exp2018"], ["val", "cons_2018", "con2018"], ["share", "exp_share_2018", "exp_2018", "prod_2018"], ["val", "prod_2019", "pro2019"], ["val", "exp_2019", "exp2019"], ["val", "cons_2019", "con2019"], ["share", "exp_share_2019", "exp_2019", "prod_2019"], ["val", "prod_2020", "pro2020"], ["val", "exp_2020", "exp2020"], ["val", "cons_2020", "con2020"], ["share", "exp_share_2020", "exp_2020", "prod_2020"], ["val", "prod_2021", "pro2021"], ["val", "exp_2021", "exp2021"], ["val", "cons_2021", "con2021"], ["share", "exp_share_2021", "exp_2021", "prod_2021"], ["val", "prod_2022", "pro2022"], ["val", "exp_2022", "exp2022"], ["val", "cons_2022", "con2022"], ["share", "exp_share_2022", "exp_2022", "prod_2022"], ["val", "prod_2023", "pro2023"], ["val", "exp_2023", "exp2023"], ["val", "cons_2023", "con2023"], ["share", "exp_share_2023", "exp_2023", "prod_2023"], ["val", "prod_2024", "pro2024"], ["val", "exp_2024", "exp2024"], ["val", "cons_2024", "con2024"], ["share", "exp_share_2024", "exp_2024", "prod_2024"], ["val", "met_exp", "met_exp"], ["share", "met_share_of_exp", "met_exp", "exp_2024"], ["ratio", "exp_over_cons_2024", "exp_2024", "cons_2024"], ["pct", "prod_pct", "prod_2024", "prod_2001"]]
EXPECTED = {"prod_2001": 1127688806.0, "exp_2001": 48666038.0, "cons_2001": 1060145532.0, "exp_share_2001": 4.315555651618307, "prod_2002": 1094283061.0, "exp_2002": 39601241.0, "cons_2002": 1066354573.0, "exp_share_2002": 3.6189211376269306, "prod_2003": 1071752573.0, "exp_2003": 43013508.0, "cons_2003": 1094860843.0, "exp_share_2003": 4.0133804278723195, "prod_2004": 1112098870.0, "exp_2004": 47997895.0, "cons_2004": 1107254539.0, "exp_share_2004": 4.3159737227320445, "prod_2005": 1131498099.0, "exp_2005": 49942211.0, "cons_2005": 1125977612.0, "exp_share_2005": 4.413813071726602, "prod_2006": 1162749659.0, "exp_2006": 49647269.0, "cons_2006": 1112291765.0, "exp_share_2006": 4.269815829720231, "prod_2007": 1146635345.0, "exp_2007": 59163103.0, "cons_2007": 1127998129.0, "exp_share_2007": 5.159713875730911, "prod_2008": 1171808669.0, "exp_2008": 81519115.0, "cons_2008": 1120548443.0, "exp_share_2008": 6.956691579143796, "prod_2009": 1074923392.0, "exp_2009": 59096951.0, "cons_2009": 997477607.0, "exp_share_2009": 5.497782580584124, "prod_2010": 1084368148.0, "exp_2010": 81715675.0, "cons_2010": 1048513717.0, "exp_share_2010": 7.535787098755689, "prod_2011": 1095627536.0, "exp_2011": 105764253.0, "cons_2011": 1002948167.0, "exp_share_2011": 9.653303657019443, "prod_2012": 1016458418.0, "exp_2012": 124585903.0, "cons_2012": 889185120.9999999, "exp_share_2012": 12.256861746015861, "prod_2013": 984841779.0, "exp_2013": 117659268.0, "cons_2013": 924441815.0000048, "exp_share_2013": 11.947022405920901, "prod_2014": 1000049043.110059, "exp_2014": 97257223.74442254, "cons_2014": 917731478.0, "exp_share_2014": 9.72524541816086, "prod_2015": 896940563.0, "exp_2015": 73957584.83000001, "cons_2015": 798114680.0, "exp_share_2015": 8.245539100454309, "prod_2016": 728364497.999996, "exp_2016": 60271000.0, "cons_2016": 731070689.9999973, "exp_share_2016": 8.274840435729246, "prod_2017": 774609357.0, "exp_2017": 96945000.0, "cons_2017": 716855684.0, "exp_share_2017": 12.515340684168885, "prod_2018": 756167095.0, "exp_2018": 116244000.0, "cons_2018": 688105000.0000013, "exp_share_2018": 15.372792702649935, "prod_2019": 706307337.12, "exp_2019": 93764693.22, "cons_2019": 586543000.0, "exp_share_2019": 13.275338976702376, "prod_2020": 535434000.0, "exp_2020": 69067000.0, "cons_2020": 476693000.0, "exp_share_2020": 12.89925555717418, "prod_2021": 577431278.0, "exp_2021": 85115000.0000006, "cons_2021": 545679000.000001, "exp_share_2021": 14.740282219350195, "prod_2022": 594155282.0, "exp_2022": 85955999.99999928, "cons_2022": 515534000.0000032, "exp_share_2022": 14.466925163176331, "prod_2023": 577954017.0, "exp_2023": 100208000.00000004, "cons_2023": 425894999.9999971, "exp_share_2023": 17.33840358444988, "prod_2024": 512540324.0, "exp_2024": 108325999.99999993, "cons_2024": 410939000.0000043, "exp_share_2024": 21.13511755613592, "met_exp": 56586399.214433, "met_share_of_exp": 52.23713532709879, "exp_over_cons_2024": 0.2636060339855764, "prod_pct": -54.549489072431214}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q217.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
