"""Reprint the figures of question q144 of chain 920 from q144.csv alone.

Are the refineries running harder in December than in summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q144.py [q144.csv]
"""
import csv, os, sys

SPEC = [["mean", "d2011", "d2011"], ["mean", "s2011", "s2011"], ["mean", "d2012", "d2012"], ["mean", "s2012", "s2012"], ["mean", "d2013", "d2013"], ["mean", "s2013", "s2013"], ["mean", "d2014", "d2014"], ["mean", "s2014", "s2014"], ["mean", "d2015", "d2015"], ["mean", "s2015", "s2015"], ["mean", "d2016", "d2016"], ["mean", "s2016", "s2016"], ["mean", "d2017", "d2017"], ["mean", "s2017", "s2017"], ["mean", "d2018", "d2018"], ["mean", "s2018", "s2018"], ["mean", "d2019", "d2019"], ["mean", "s2019", "s2019"], ["mean", "d2020", "d2020"], ["mean", "s2020", "s2020"], ["mean", "d2021", "d2021"], ["mean", "s2021", "s2021"], ["mean", "d2022", "d2022"], ["mean", "s2022", "s2022"], ["mean", "d2023", "d2023"], ["mean", "s2023", "s2023"], ["mean", "d2024", "d2024"], ["mean", "s2024", "s2024"], ["mean", "d2025", "d2025"], ["mean", "s2025", "s2025"], ["mean", "dall", "dall"], ["mean", "sall", "sall"], ["diff", "gap", "dall", "sall"], ["mean", "s2026", "s2026"], ["val", "now", "now"]]
EXPECTED = {"d2011": 85.38, "s2011": 88.73076923076923, "d2012": 90.65, "s2012": 91.64999999999999, "d2013": 92.3, "s2013": 90.93846153846154, "d2014": 94.2, "s2014": 91.67692307692307, "d2015": 92.225, "s2015": 94.76153846153845, "d2016": 91.08, "s2016": 92.3153846153846, "d2017": 94.74, "s2017": 94.70769230769231, "d2018": 95.7, "s2018": 96.35714285714286, "d2019": 92.25, "s2019": 94.44615384615385, "d2020": 79.1, "s2020": 77.70769230769231, "d2021": 89.74, "s2021": 91.88461538461539, "d2022": 90.03999999999999, "s2022": 93.65384615384616, "d2023": 91.97999999999999, "s2023": 93.56153846153846, "d2024": 92.35, "s2024": 92.76153846153846, "d2025": 94.65, "s2025": 95.03076923076924, "dall": 91.03787878787878, "sall": 92.03248730964468, "gap": -0.9946085217658975, "s2026": 96.56153846153846, "now": 97.8}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q144.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
