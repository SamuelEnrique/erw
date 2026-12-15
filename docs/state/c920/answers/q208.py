"""Reprint the figures of question q208 of chain 920 from q208.csv alone.

How many dollars did American homes spend on natural gas this year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q208.py [q208.csv]
"""
import csv, os, sys

SPEC = [["sum", "gas_mmcf_2001", "gv2001"], ["sum", "gas_mmcf_2002", "gv2002"], ["sum", "gas_mmcf_2003", "gv2003"], ["sum", "gas_mmcf_2004", "gv2004"], ["sum", "gas_mmcf_2005", "gv2005"], ["sum", "gas_mmcf_2006", "gv2006"], ["sum", "gas_mmcf_2007", "gv2007"], ["sum", "gas_mmcf_2008", "gv2008"], ["sum", "gas_mmcf_2009", "gv2009"], ["sum", "gas_mmcf_2010", "gv2010"], ["sum", "gas_mmcf_2011", "gv2011"], ["sum", "gas_mmcf_2012", "gv2012"], ["sum", "gas_mmcf_2013", "gv2013"], ["sum", "gas_mmcf_2014", "gv2014"], ["sum", "gas_mmcf_2015", "gv2015"], ["sum", "gas_mmcf_2016", "gv2016"], ["sum", "gas_mmcf_2017", "gv2017"], ["sum", "gas_mmcf_2018", "gv2018"], ["sum", "gas_mmcf_2019", "gv2019"], ["sum", "gas_mmcf_2020", "gv2020"], ["sum", "gas_mmcf_2021", "gv2021"], ["sum", "gas_mmcf_2022", "gv2022"], ["sum", "gas_mmcf_2023", "gv2023"], ["sum", "gas_mmcf_2024", "gv2024"], ["sum", "gas_mmcf_2025", "gv2025"], ["sum", "gas_mmcf_2026", "gv2026"], ["sum", "elec_mwh_2001", "ev2001"], ["sum", "elec_mwh_2002", "ev2002"], ["sum", "elec_mwh_2003", "ev2003"], ["sum", "elec_mwh_2004", "ev2004"], ["sum", "elec_mwh_2005", "ev2005"], ["sum", "elec_mwh_2006", "ev2006"], ["sum", "elec_mwh_2007", "ev2007"], ["sum", "elec_mwh_2008", "ev2008"], ["sum", "elec_mwh_2009", "ev2009"], ["sum", "elec_mwh_2010", "ev2010"], ["sum", "elec_mwh_2011", "ev2011"], ["sum", "elec_mwh_2012", "ev2012"], ["sum", "elec_mwh_2013", "ev2013"], ["sum", "elec_mwh_2014", "ev2014"], ["sum", "elec_mwh_2015", "ev2015"], ["sum", "elec_mwh_2016", "ev2016"], ["sum", "elec_mwh_2017", "ev2017"], ["sum", "elec_mwh_2018", "ev2018"], ["sum", "elec_mwh_2019", "ev2019"], ["sum", "elec_mwh_2020", "ev2020"], ["sum", "elec_mwh_2021", "ev2021"], ["sum", "elec_mwh_2022", "ev2022"], ["sum", "elec_mwh_2023", "ev2023"], ["sum", "elec_mwh_2024", "ev2024"], ["sum", "elec_mwh_2025", "ev2025"], ["sum", "elec_mwh_2026", "ev2026"]]
EXPECTED = {"gas_mmcf_2001": 3319712.0, "gas_mmcf_2002": 3143837.0, "gas_mmcf_2003": 3451061.0, "gas_mmcf_2004": 3274842.0, "gas_mmcf_2005": 3235480.0, "gas_mmcf_2006": 2857654.0, "gas_mmcf_2007": 3197284.0, "gas_mmcf_2008": 3239594.0, "gas_mmcf_2009": 3155945.0, "gas_mmcf_2010": 3062656.0, "gas_mmcf_2011": 3125508.0, "gas_mmcf_2012": 2532721.0, "gas_mmcf_2013": 3083445.0, "gas_mmcf_2014": 3388024.0, "gas_mmcf_2015": 3202480.0, "gas_mmcf_2016": 2775055.0, "gas_mmcf_2017": 2700274.0, "gas_mmcf_2018": 3165581.0, "gas_mmcf_2019": 3233400.0, "gas_mmcf_2020": 2957804.0, "gas_mmcf_2021": 3147747.0, "gas_mmcf_2022": 3157305.0, "gas_mmcf_2023": 2917569.0, "gas_mmcf_2024": 2807868.0, "gas_mmcf_2025": 3115009.0, "gas_mmcf_2026": 2886921.0, "elec_mwh_2001": 704047700.38, "elec_mwh_2002": 722394342.31, "elec_mwh_2003": 737983734.81, "elec_mwh_2004": 756148203.03, "elec_mwh_2005": 771257020.47, "elec_mwh_2006": 779412783.22, "elec_mwh_2007": 795560769.9, "elec_mwh_2008": 808051120.0, "elec_mwh_2009": 795778860.8, "elec_mwh_2010": 847204183.62, "elec_mwh_2011": 842196222.09, "elec_mwh_2012": 799730055.83, "elec_mwh_2013": 809564752.07, "elec_mwh_2014": 832313093.85, "elec_mwh_2015": 830467454.39, "elec_mwh_2016": 809220785.19, "elec_mwh_2017": 794725568.15, "elec_mwh_2018": 852667659.05, "elec_mwh_2019": 827110919.6700001, "elec_mwh_2020": 842906374.19, "elec_mwh_2021": 859305120.38, "elec_mwh_2022": 885374405.76, "elec_mwh_2023": 831620663.7, "elec_mwh_2024": 866066213.19, "elec_mwh_2025": 897378698.75, "elec_mwh_2026": 892348586.11}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q208.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
