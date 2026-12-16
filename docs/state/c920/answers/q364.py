"""Reprint the figures of question q364 of chain 920 from q364.csv alone.

How many acres burned in American wildfires in 2025, against 2020?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q364.py [q364.csv]
"""
import csv, os, sys

SPEC = [["sum", "acres_2015", "y2015"], ["count", "n_2015", "y2015"], ["max", "max_2015", "y2015"], ["argmax", "max_at_2015", "y2015"], ["sum", "acres_2016", "y2016"], ["count", "n_2016", "y2016"], ["max", "max_2016", "y2016"], ["argmax", "max_at_2016", "y2016"], ["sum", "acres_2017", "y2017"], ["count", "n_2017", "y2017"], ["max", "max_2017", "y2017"], ["argmax", "max_at_2017", "y2017"], ["sum", "acres_2018", "y2018"], ["count", "n_2018", "y2018"], ["max", "max_2018", "y2018"], ["argmax", "max_at_2018", "y2018"], ["sum", "acres_2019", "y2019"], ["count", "n_2019", "y2019"], ["max", "max_2019", "y2019"], ["argmax", "max_at_2019", "y2019"], ["sum", "acres_2020", "y2020"], ["count", "n_2020", "y2020"], ["max", "max_2020", "y2020"], ["argmax", "max_at_2020", "y2020"], ["sum", "acres_2021", "y2021"], ["count", "n_2021", "y2021"], ["max", "max_2021", "y2021"], ["argmax", "max_at_2021", "y2021"], ["sum", "acres_2022", "y2022"], ["count", "n_2022", "y2022"], ["max", "max_2022", "y2022"], ["argmax", "max_at_2022", "y2022"], ["sum", "acres_2023", "y2023"], ["count", "n_2023", "y2023"], ["max", "max_2023", "y2023"], ["argmax", "max_at_2023", "y2023"], ["sum", "acres_2024", "y2024"], ["count", "n_2024", "y2024"], ["max", "max_2024", "y2024"], ["argmax", "max_at_2024", "y2024"], ["sum", "acres_2025", "y2025"], ["count", "n_2025", "y2025"], ["max", "max_2025", "y2025"], ["argmax", "max_at_2025", "y2025"], ["sum", "acres_2026", "y2026"], ["count", "n_2026", "y2026"], ["max", "max_2026", "y2026"], ["argmax", "max_at_2026", "y2026"]]
EXPECTED = {"acres_2015": 11809194.37, "n_2015": 630.0, "max_2015": 498043.0, "max_at_2015": "Tanana Area Fires; US-AK", "acres_2016": 4213542.56, "n_2016": 508.0, "max_2016": 367740.0, "max_at_2016": "Anderson Creek Fire; US-OK", "acres_2017": 9908819.58, "n_2017": 664.0, "max_2017": 662700.0, "max_at_2017": "OKS - Starbuck; US-OK", "acres_2018": 7376714.9, "n_2018": 552.0, "max_2018": 416821.0, "max_at_2018": "Martin; US-NV", "acres_2019": 4393744.86, "n_2019": 376.0, "max_2019": 308923.0, "max_at_2019": "Old Grouch Top; US-AK", "acres_2020": 10267244.63, "n_2020": 506.0, "max_2020": 589368.0, "max_at_2020": "DOE; US-CA", "acres_2021": 6967132.08, "n_2021": 419.0, "max_2021": 963309.0, "max_at_2021": "DIXIE; US-CA", "acres_2022": 6852959.99, "n_2022": 543.0, "max_2022": 341735.0, "max_at_2022": "Hermits Peak; US-NM", "acres_2023": 2184947.27, "n_2023": 365.0, "max_2023": 135000.0, "max_at_2023": "MILE 31; US-FL", "acres_2024": 8389786.59, "n_2024": 584.0, "max_2024": 1054150.0, "max_at_2024": "Smokehouse Creek; US-TX", "acres_2025": 4467912.63, "n_2025": 461.0, "max_2025": 145504.0, "max_at_2025": "Dragon Bravo; US-AZ", "acres_2026": 8320364.38, "n_2026": 590.0, "max_2026": 642029.0, "max_at_2026": "Morrill; US-NE"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q364.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
