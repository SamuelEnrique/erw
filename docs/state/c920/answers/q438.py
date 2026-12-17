"""Reprint the figures of question q438 of chain 920 from q438.csv alone.

How many times did California ask people to cut their power use this year, and how much did they cut?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q438.py [q438.csv]
"""
import csv, os, sys

SPEC = [["count", "alert_days_2018", "d2018"], ["val", "year_reduction_mwh_2018", "year_reduction_mwh2018"], ["val", "year_reduction_pct_2018", "year_reduction_pct2018"], ["count", "alert_days_2019", "d2019"], ["val", "year_reduction_mwh_2019", "year_reduction_mwh2019"], ["val", "year_reduction_pct_2019", "year_reduction_pct2019"], ["count", "alert_days_2020", "d2020"], ["val", "year_reduction_mwh_2020", "year_reduction_mwh2020"], ["val", "year_reduction_pct_2020", "year_reduction_pct2020"], ["count", "alert_days_2021", "d2021"], ["val", "year_reduction_mwh_2021", "year_reduction_mwh2021"], ["val", "year_reduction_pct_2021", "year_reduction_pct2021"], ["count", "alert_days_2022", "d2022"], ["val", "year_reduction_mwh_2022", "year_reduction_mwh2022"], ["val", "year_reduction_pct_2022", "year_reduction_pct2022"], ["count", "alert_days_2023", "d2023"], ["val", "year_reduction_mwh_2023", "year_reduction_mwh2023"], ["val", "year_reduction_pct_2023", "year_reduction_pct2023"], ["count", "alert_days_2024", "d2024"], ["val", "year_reduction_mwh_2024", "year_reduction_mwh2024"], ["val", "year_reduction_pct_2024", "year_reduction_pct2024"]]
EXPECTED = {"alert_days_2018": 2.0, "year_reduction_mwh_2018": -14447.981755, "year_reduction_pct_2018": -4.214832, "alert_days_2019": 2.0, "year_reduction_mwh_2019": -12697.841498, "year_reduction_pct_2019": -2.872008, "alert_days_2020": 11.0, "year_reduction_mwh_2020": 7299.545707, "year_reduction_pct_2020": 0.243547, "alert_days_2021": 8.0, "year_reduction_mwh_2021": -1898.545815, "year_reduction_pct_2021": -0.130941, "alert_days_2022": 11.0, "year_reduction_mwh_2022": -37495.281257, "year_reduction_pct_2022": -1.459566, "alert_days_2023": 3.0, "year_reduction_mwh_2023": -26516.299023, "year_reduction_pct_2023": -5.69143, "alert_days_2024": 1.0, "year_reduction_mwh_2024": -16893.324968, "year_reduction_pct_2024": -6.054528}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q438.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
