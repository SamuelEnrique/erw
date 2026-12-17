"""Reprint the figures of question q196 of chain 920 from q196.csv alone.

Did the US send more crude oil abroad in 2026 than in any year before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q196.py [q196.csv]
"""
import csv, os, sys

SPEC = [["mean", "y2010", "y2010"], ["mean", "y2011", "y2011"], ["mean", "y2012", "y2012"], ["mean", "y2013", "y2013"], ["mean", "y2014", "y2014"], ["mean", "y2015", "y2015"], ["mean", "y2016", "y2016"], ["mean", "y2017", "y2017"], ["mean", "y2018", "y2018"], ["mean", "y2019", "y2019"], ["mean", "y2020", "y2020"], ["mean", "y2021", "y2021"], ["mean", "y2022", "y2022"], ["mean", "y2023", "y2023"], ["mean", "y2024", "y2024"], ["mean", "y2025", "y2025"], ["mean", "y2026", "y2026"], ["count", "n2010", "y2010"], ["count", "n2011", "y2011"], ["count", "n2012", "y2012"], ["count", "n2013", "y2013"], ["count", "n2014", "y2014"], ["count", "n2015", "y2015"], ["count", "n2016", "y2016"], ["count", "n2017", "y2017"], ["count", "n2018", "y2018"], ["count", "n2019", "y2019"], ["count", "n2020", "y2020"], ["count", "n2021", "y2021"], ["count", "n2022", "y2022"], ["count", "n2023", "y2023"], ["count", "n2024", "y2024"], ["count", "n2025", "y2025"], ["count", "n2026", "y2026"], ["pct", "pct25", "y2026", "y2025"], ["max", "wk_max", "y2026"], ["argmax", "wk_max_at", "y2026"]]
EXPECTED = {"y2010": 33.132075471698116, "y2011": 34.71153846153846, "y2012": 39.5, "y2013": 50.42307692307692, "y2014": 224.07692307692307, "y2015": 493.65384615384613, "y2016": 485.07547169811323, "y2017": 977.6730769230769, "y2018": 1960.1153846153845, "y2019": 2971.3076923076924, "y2020": 3079.25, "y2021": 2907.264150943396, "y2022": 3532.0384615384614, "y2023": 4207.307692307692, "y2024": 4090.75, "y2025": 3865.3653846153848, "y2026": 4198.895833333333, "n2010": 53.0, "n2011": 52.0, "n2012": 52.0, "n2013": 52.0, "n2014": 52.0, "n2015": 52.0, "n2016": 53.0, "n2017": 52.0, "n2018": 52.0, "n2019": 52.0, "n2020": 52.0, "n2021": 53.0, "n2022": 52.0, "n2023": 52.0, "n2024": 52.0, "n2025": 52.0, "n2026": 48.0, "pct25": 8.628691353356643, "wk_max": 6438.0, "wk_max_at": "2026-04-24"}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q196.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
