"""Reprint the figures of question q367 of chain 920 from q367.csv alone.

How many safety findings did inspectors give America's nuclear plants this year, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q367.py [q367.csv]
"""
import csv, os, sys

SPEC = [["count", "n_2010", "y2010"], ["count", "above_green_2010", "g2010"], ["count", "n_2011", "y2011"], ["count", "above_green_2011", "g2011"], ["count", "n_2012", "y2012"], ["count", "above_green_2012", "g2012"], ["count", "n_2013", "y2013"], ["count", "above_green_2013", "g2013"], ["count", "n_2014", "y2014"], ["count", "above_green_2014", "g2014"], ["count", "n_2015", "y2015"], ["count", "above_green_2015", "g2015"], ["count", "n_2016", "y2016"], ["count", "above_green_2016", "g2016"], ["count", "n_2017", "y2017"], ["count", "above_green_2017", "g2017"], ["count", "n_2018", "y2018"], ["count", "above_green_2018", "g2018"], ["count", "n_2019", "y2019"], ["count", "above_green_2019", "g2019"], ["count", "n_2020", "y2020"], ["count", "above_green_2020", "g2020"], ["count", "n_2021", "y2021"], ["count", "above_green_2021", "g2021"], ["count", "n_2022", "y2022"], ["count", "above_green_2022", "g2022"], ["count", "n_2023", "y2023"], ["count", "above_green_2023", "g2023"], ["count", "n_2024", "y2024"], ["count", "above_green_2024", "g2024"], ["count", "n_2025", "y2025"], ["count", "above_green_2025", "g2025"]]
EXPECTED = {"n_2010": 970.0, "above_green_2010": 66.0, "n_2011": 1075.0, "above_green_2011": 56.0, "n_2012": 1007.0, "above_green_2012": 55.0, "n_2013": 947.0, "above_green_2013": 53.0, "n_2014": 894.0, "above_green_2014": 61.0, "n_2015": 862.0, "above_green_2015": 55.0, "n_2016": 782.0, "above_green_2016": 23.0, "n_2017": 614.0, "above_green_2017": 33.0, "n_2018": 519.0, "above_green_2018": 18.0, "n_2019": 395.0, "above_green_2019": 3.0, "n_2020": 295.0, "above_green_2020": 7.0, "n_2021": 281.0, "above_green_2021": 5.0, "n_2022": 402.0, "above_green_2022": 9.0, "n_2023": 467.0, "above_green_2023": 22.0, "n_2024": 523.0, "above_green_2024": 14.0, "n_2025": 124.0, "above_green_2025": 9.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q367.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
