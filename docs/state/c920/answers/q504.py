"""Reprint the figures of question q504 of chain 920 from q504.csv alone.

How much of Finland's electricity comes from nuclear power now, against before its newest reactor opened?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q504.py [q504.csv]
"""
import csv, os, sys

SPEC = [["sum", "nuclear_mwh_2015", "nuc_2015"], ["sum", "gen_mwh_2015", "gen_2015"], ["share", "nuclear_share_pct_2015", "nuclear_mwh_2015", "gen_mwh_2015"], ["sum", "net_imports_mwh_2015", "imp_2015"], ["count", "months_2015", "nuc_2015"], ["sum", "nuclear_mwh_2016", "nuc_2016"], ["sum", "gen_mwh_2016", "gen_2016"], ["share", "nuclear_share_pct_2016", "nuclear_mwh_2016", "gen_mwh_2016"], ["sum", "net_imports_mwh_2016", "imp_2016"], ["count", "months_2016", "nuc_2016"], ["sum", "nuclear_mwh_2017", "nuc_2017"], ["sum", "gen_mwh_2017", "gen_2017"], ["share", "nuclear_share_pct_2017", "nuclear_mwh_2017", "gen_mwh_2017"], ["sum", "net_imports_mwh_2017", "imp_2017"], ["count", "months_2017", "nuc_2017"], ["sum", "nuclear_mwh_2018", "nuc_2018"], ["sum", "gen_mwh_2018", "gen_2018"], ["share", "nuclear_share_pct_2018", "nuclear_mwh_2018", "gen_mwh_2018"], ["sum", "net_imports_mwh_2018", "imp_2018"], ["count", "months_2018", "nuc_2018"], ["sum", "nuclear_mwh_2019", "nuc_2019"], ["sum", "gen_mwh_2019", "gen_2019"], ["share", "nuclear_share_pct_2019", "nuclear_mwh_2019", "gen_mwh_2019"], ["sum", "net_imports_mwh_2019", "imp_2019"], ["count", "months_2019", "nuc_2019"], ["sum", "nuclear_mwh_2020", "nuc_2020"], ["sum", "gen_mwh_2020", "gen_2020"], ["share", "nuclear_share_pct_2020", "nuclear_mwh_2020", "gen_mwh_2020"], ["sum", "net_imports_mwh_2020", "imp_2020"], ["count", "months_2020", "nuc_2020"], ["sum", "nuclear_mwh_2021", "nuc_2021"], ["sum", "gen_mwh_2021", "gen_2021"], ["share", "nuclear_share_pct_2021", "nuclear_mwh_2021", "gen_mwh_2021"], ["sum", "net_imports_mwh_2021", "imp_2021"], ["count", "months_2021", "nuc_2021"], ["sum", "nuclear_mwh_2022", "nuc_2022"], ["sum", "gen_mwh_2022", "gen_2022"], ["share", "nuclear_share_pct_2022", "nuclear_mwh_2022", "gen_mwh_2022"], ["sum", "net_imports_mwh_2022", "imp_2022"], ["count", "months_2022", "nuc_2022"], ["sum", "nuclear_mwh_2023", "nuc_2023"], ["sum", "gen_mwh_2023", "gen_2023"], ["share", "nuclear_share_pct_2023", "nuclear_mwh_2023", "gen_mwh_2023"], ["sum", "net_imports_mwh_2023", "imp_2023"], ["count", "months_2023", "nuc_2023"], ["sum", "nuclear_mwh_2024", "nuc_2024"], ["sum", "gen_mwh_2024", "gen_2024"], ["share", "nuclear_share_pct_2024", "nuclear_mwh_2024", "gen_mwh_2024"], ["sum", "net_imports_mwh_2024", "imp_2024"], ["count", "months_2024", "nuc_2024"], ["sum", "nuclear_mwh_2025", "nuc_2025"], ["sum", "gen_mwh_2025", "gen_2025"], ["share", "nuclear_share_pct_2025", "nuclear_mwh_2025", "gen_mwh_2025"], ["sum", "net_imports_mwh_2025", "imp_2025"], ["count", "months_2025", "nuc_2025"]]
EXPECTED = {"nuclear_mwh_2015": 22324000.0, "gen_mwh_2015": 66156000.0, "nuclear_share_pct_2015": 33.74448273777133, "net_imports_mwh_2015": 16337000.0, "months_2015": 12.0, "nuclear_mwh_2016": 22279000.0, "gen_mwh_2016": 66204000.0, "nuclear_share_pct_2016": 33.652045193643886, "net_imports_mwh_2016": 18951000.0, "months_2016": 12.0, "nuclear_mwh_2017": 21573000.0, "gen_mwh_2017": 65041000.0, "nuclear_share_pct_2017": 33.16830922033794, "net_imports_mwh_2017": 20426000.0, "months_2017": 12.0, "nuclear_mwh_2018": 21880000.0, "gen_mwh_2018": 67531000.0, "nuclear_share_pct_2018": 32.39993484473797, "net_imports_mwh_2018": 19936000.0, "months_2018": 12.0, "nuclear_mwh_2019": 22914000.0, "gen_mwh_2019": 66050000.0, "nuclear_share_pct_2019": 34.691900075700225, "net_imports_mwh_2019": 20043000.0, "months_2019": 12.0, "nuclear_mwh_2020": 22356000.0, "gen_mwh_2020": 66595000.0, "nuclear_share_pct_2020": 33.57008784443277, "net_imports_mwh_2020": 15105000.0, "months_2020": 12.0, "nuclear_mwh_2021": 22645000.0, "gen_mwh_2021": 69325000.0, "nuclear_share_pct_2021": 32.66498377208799, "net_imports_mwh_2021": 17770000.0, "months_2021": 12.0, "nuclear_mwh_2022": 24242000.0, "gen_mwh_2022": 69143000.0, "nuclear_share_pct_2022": 35.06067136224925, "net_imports_mwh_2022": 12517000.0, "months_2022": 12.0, "nuclear_mwh_2023": 32759000.0, "gen_mwh_2023": 78282000.0, "nuclear_share_pct_2023": 41.847423417899385, "net_imports_mwh_2023": 1723000.0, "months_2023": 12.0, "nuclear_mwh_2024": 31128000.0, "gen_mwh_2024": 79872000.0, "nuclear_share_pct_2024": 38.972355769230774, "net_imports_mwh_2024": 3183000.0, "months_2024": 12.0, "nuclear_mwh_2025": 31328000.0, "gen_mwh_2025": 78912000.0, "nuclear_share_pct_2025": 39.699918896999186, "net_imports_mwh_2025": 5562000.0, "months_2025": 12.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q504.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
