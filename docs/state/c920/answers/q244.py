"""Reprint the figures of question q244 of chain 920 from q244.csv alone.

Did the average home use less electricity in 2026, as the price rose?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q244.py [q244.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_2008", "mwh2008"], ["mean", "cus_2008", "cus2008"], ["ratio", "use_2008", "mwh_2008", "cus_2008"], ["sum", "mwh_2009", "mwh2009"], ["mean", "cus_2009", "cus2009"], ["ratio", "use_2009", "mwh_2009", "cus_2009"], ["sum", "mwh_2010", "mwh2010"], ["mean", "cus_2010", "cus2010"], ["ratio", "use_2010", "mwh_2010", "cus_2010"], ["sum", "mwh_2011", "mwh2011"], ["mean", "cus_2011", "cus2011"], ["ratio", "use_2011", "mwh_2011", "cus_2011"], ["sum", "mwh_2012", "mwh2012"], ["mean", "cus_2012", "cus2012"], ["ratio", "use_2012", "mwh_2012", "cus_2012"], ["sum", "mwh_2013", "mwh2013"], ["mean", "cus_2013", "cus2013"], ["ratio", "use_2013", "mwh_2013", "cus_2013"], ["sum", "mwh_2014", "mwh2014"], ["mean", "cus_2014", "cus2014"], ["ratio", "use_2014", "mwh_2014", "cus_2014"], ["sum", "mwh_2015", "mwh2015"], ["mean", "cus_2015", "cus2015"], ["ratio", "use_2015", "mwh_2015", "cus_2015"], ["sum", "mwh_2016", "mwh2016"], ["mean", "cus_2016", "cus2016"], ["ratio", "use_2016", "mwh_2016", "cus_2016"], ["sum", "mwh_2017", "mwh2017"], ["mean", "cus_2017", "cus2017"], ["ratio", "use_2017", "mwh_2017", "cus_2017"], ["sum", "mwh_2018", "mwh2018"], ["mean", "cus_2018", "cus2018"], ["ratio", "use_2018", "mwh_2018", "cus_2018"], ["sum", "mwh_2019", "mwh2019"], ["mean", "cus_2019", "cus2019"], ["ratio", "use_2019", "mwh_2019", "cus_2019"], ["sum", "mwh_2020", "mwh2020"], ["mean", "cus_2020", "cus2020"], ["ratio", "use_2020", "mwh_2020", "cus_2020"], ["sum", "mwh_2021", "mwh2021"], ["mean", "cus_2021", "cus2021"], ["ratio", "use_2021", "mwh_2021", "cus_2021"], ["sum", "mwh_2022", "mwh2022"], ["mean", "cus_2022", "cus2022"], ["ratio", "use_2022", "mwh_2022", "cus_2022"], ["sum", "mwh_2023", "mwh2023"], ["mean", "cus_2023", "cus2023"], ["ratio", "use_2023", "mwh_2023", "cus_2023"], ["sum", "mwh_2024", "mwh2024"], ["mean", "cus_2024", "cus2024"], ["ratio", "use_2024", "mwh_2024", "cus_2024"], ["sum", "mwh_2025", "mwh2025"], ["mean", "cus_2025", "cus2025"], ["ratio", "use_2025", "mwh_2025", "cus_2025"], ["sum", "mwh_2026", "mwh2026"], ["mean", "cus_2026", "cus2026"], ["ratio", "use_2026", "mwh_2026", "cus_2026"], ["pct", "use_pct_26_25", "use_2026", "use_2025"], ["pct", "use_pct_26_24", "use_2026", "use_2024"], ["sum", "hdd_2025", "hdd2025"], ["count", "hdd_days_2025", "hdd2025"], ["sum", "cdd_2025", "cdd2025"], ["count", "cdd_days_2025", "cdd2025"], ["sum", "hdd_2026", "hdd2026"], ["count", "hdd_days_2026", "hdd2026"], ["sum", "cdd_2026", "cdd2026"], ["count", "cdd_days_2026", "cdd2026"], ["pct", "hdd_pct", "hdd_2026", "hdd_2025"], ["pct", "cdd_pct", "cdd_2026", "cdd_2025"]]
EXPECTED = {"mwh_2008": 1063589171.76, "cus_2008": 124969144.8888889, "use_2008": 8.51081419102008, "mwh_2009": 1049164920.75, "cus_2009": 125123783.0, "use_2009": 8.385015986529115, "mwh_2010": 1125840346.58, "cus_2010": 125589758.33333333, "use_2010": 8.964428003690056, "mwh_2011": 1118654453.37, "cus_2011": 126082657.55555555, "use_2011": 8.872389550300282, "mwh_2012": 1066502440.53, "cus_2012": 126803084.1111111, "use_2012": 8.41069795743673, "mwh_2013": 1069049037.44, "cus_2013": 127613461.22222222, "use_2013": 8.377243491408718, "mwh_2014": 1088884237.91, "cus_2014": 128482819.8888889, "use_2014": 8.474940376088103, "mwh_2015": 1100399265.26, "cus_2015": 129654031.55555555, "use_2015": 8.487196673005029, "mwh_2016": 1095025240.41, "cus_2016": 130924539.22222222, "use_2016": 8.363789148429847, "mwh_2017": 1055511517.01, "cus_2017": 132379368.33333333, "use_2017": 7.9733838459797255, "mwh_2018": 1135073945.86, "cus_2018": 133740164.44444445, "use_2018": 8.48715829365911, "mwh_2019": 1108760702.08, "cus_2019": 135016026.44444445, "use_2019": 8.21206734695474, "mwh_2020": 1129669414.81, "cus_2020": 136459236.33333334, "use_2020": 8.278438639730625, "mwh_2021": 1148208196.18, "cus_2021": 138141290.55555555, "use_2021": 8.311839215938345, "mwh_2022": 1174887190.97, "cus_2022": 139658492.0, "use_2022": 8.41257251274058, "mwh_2023": 1125887861.92, "cus_2023": 141104056.33333334, "use_2023": 7.979131792358182, "mwh_2024": 1152504690.1200001, "cus_2024": 142896333.7777778, "use_2024": 8.065320219567658, "mwh_2025": 1179674807.15, "cus_2025": 144492120.66666666, "use_2025": 8.164284680072129, "mwh_2026": 1204880777.0, "cus_2026": 145254094.66666666, "use_2026": 8.294986656073247, "use_pct_26_25": 1.600899296421443, "use_pct_26_24": 2.8475798883767167, "hdd_2025": 2686.0, "hdd_days_2025": 273.0, "cdd_2025": 1243.0, "cdd_days_2025": 273.0, "hdd_2026": 2490.0, "hdd_days_2026": 273.0, "cdd_2026": 1390.0, "cdd_days_2026": 273.0, "hdd_pct": -7.297096053611318, "cdd_pct": 11.826226870474654}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q244.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
