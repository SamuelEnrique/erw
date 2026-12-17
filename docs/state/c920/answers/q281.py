"""Reprint the figures of question q281 of chain 920 from q281.csv alone.

How much generating capacity is set to close in the last month of 2026, and what does it burn?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q281.py [q281.csv]
"""
import csv, os, sys

SPEC = [["sum", "dec_mw_2012", "dec2012"], ["sum", "rest_mw_2012", "all2012"], ["sum", "dec_mw_2013", "dec2013"], ["sum", "rest_mw_2013", "all2013"], ["sum", "dec_mw_2014", "dec2014"], ["sum", "rest_mw_2014", "all2014"], ["sum", "dec_mw_2015", "dec2015"], ["sum", "rest_mw_2015", "all2015"], ["sum", "dec_mw_2016", "dec2016"], ["sum", "rest_mw_2016", "all2016"], ["sum", "dec_mw_2017", "dec2017"], ["sum", "rest_mw_2017", "all2017"], ["sum", "dec_mw_2018", "dec2018"], ["sum", "rest_mw_2018", "all2018"], ["sum", "dec_mw_2019", "dec2019"], ["sum", "rest_mw_2019", "all2019"], ["sum", "dec_mw_2020", "dec2020"], ["sum", "rest_mw_2020", "all2020"], ["sum", "dec_mw_2021", "dec2021"], ["sum", "rest_mw_2021", "all2021"], ["sum", "dec_mw_2022", "dec2022"], ["sum", "rest_mw_2022", "all2022"], ["sum", "dec_mw_2023", "dec2023"], ["sum", "rest_mw_2023", "all2023"], ["sum", "dec_mw_2024", "dec2024"], ["sum", "rest_mw_2024", "all2024"], ["sum", "dec_mw_2025", "dec2025"], ["sum", "rest_mw_2025", "all2025"], ["sum", "dec26_mw", "dec26"], ["count", "dec26_units", "dec26"], ["sum", "nov26_mw", "nov26"], ["sum", "ret26_mw", "ret26"], ["count", "ret26_units", "ret26"]]
EXPECTED = {"dec_mw_2012": 2423.5, "rest_mw_2012": 16759.4, "dec_mw_2013": 2937.4, "rest_mw_2013": 17107.4, "dec_mw_2014": 3127.6, "rest_mw_2014": 8514.1, "dec_mw_2015": 3455.3, "rest_mw_2015": 22258.9, "dec_mw_2016": 4915.5, "rest_mw_2016": 13996.1, "dec_mw_2017": 3653.7, "rest_mw_2017": 10302.3, "dec_mw_2018": 6151.6, "rest_mw_2018": 20029.1, "dec_mw_2019": 2240.2, "rest_mw_2019": 19310.1, "dec_mw_2020": 3893.3, "rest_mw_2020": 15254.5, "dec_mw_2021": 2147.3, "rest_mw_2021": 8956.4, "dec_mw_2022": 4144.7, "rest_mw_2022": 14811.9, "dec_mw_2023": 1993.1, "rest_mw_2023": 15349.4, "dec_mw_2024": 1773.5, "rest_mw_2024": 9708.0, "dec_mw_2025": 254.0, "rest_mw_2025": 5456.2, "dec26_mw": 3893.9, "dec26_units": 15.0, "nov26_mw": 2512.9, "ret26_mw": 2233.8, "ret26_units": 56.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q281.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
