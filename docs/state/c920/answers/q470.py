"""Reprint the figures of question q470 of chain 920 from q470.csv alone.

How much capacity signed agreements to connect to the grid in the newest year held, against five years before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q470.py [q470.csv]
"""
import csv, os, sys

SPEC = [["sum", "signed_mw", "signed"], ["count", "signed_n", "signed"], ["max", "signed_top_mw", "signed_fuel"], ["argmax", "signed_top_fuel", "signed_fuel"], ["sum", "mw_2015", "y2015"], ["count", "n_2015", "y2015"], ["sum", "mw_2016", "y2016"], ["count", "n_2016", "y2016"], ["sum", "mw_2017", "y2017"], ["count", "n_2017", "y2017"], ["sum", "mw_2018", "y2018"], ["count", "n_2018", "y2018"], ["sum", "mw_2019", "y2019"], ["count", "n_2019", "y2019"], ["sum", "mw_2020", "y2020"], ["count", "n_2020", "y2020"], ["sum", "mw_2021", "y2021"], ["count", "n_2021", "y2021"], ["sum", "mw_2022", "y2022"], ["count", "n_2022", "y2022"], ["sum", "mw_2023", "y2023"], ["count", "n_2023", "y2023"], ["sum", "mw_2024", "y2024"], ["count", "n_2024", "y2024"], ["sum", "mw_2025", "y2025"], ["count", "n_2025", "y2025"], ["ratio", "mw_2025_on_2020", "mw_2025", "mw_2020"]]
EXPECTED = {"signed_mw": 499251.4652871611, "signed_n": 2522.0, "signed_top_mw": 142012.41399068738, "signed_top_fuel": "Solar", "mw_2015": 28002.36480236511, "n_2015": 178.0, "mw_2016": 22913.19600296974, "n_2016": 130.0, "mw_2017": 15533.162000231743, "n_2017": 115.0, "mw_2018": 31647.090000332, "n_2018": 216.0, "mw_2019": 40631.46499780655, "n_2019": 270.0, "mw_2020": 45695.867001714825, "n_2020": 302.0, "mw_2021": 62163.86499846673, "n_2021": 338.0, "mw_2022": 52326.888999523166, "n_2022": 265.0, "mw_2023": 74667.16000817204, "n_2023": 363.0, "mw_2024": 63089.31667366333, "n_2024": 290.0, "mw_2025": 114131.95540454278, "n_2025": 426.0, "mw_2025_on_2020": 2.4976428480995834}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q470.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
