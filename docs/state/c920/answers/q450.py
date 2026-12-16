"""Reprint the figures of question q450 of chain 920 from q450.csv alone.

How often did the Texas grid add a scarcity charge to its price this year, against the years before?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q450.py [q450.csv]
"""
import csv, os, sys

SPEC = [["count", "rtorpa_hours_2015", "pos_2015"], ["val", "held_2015", "held_2015"], ["count", "rtorpa_hours_2016", "pos_2016"], ["val", "held_2016", "held_2016"], ["count", "rtorpa_hours_2017", "pos_2017"], ["val", "held_2017", "held_2017"], ["count", "rtorpa_hours_2018", "pos_2018"], ["val", "held_2018", "held_2018"], ["count", "rtorpa_hours_2019", "pos_2019"], ["val", "held_2019", "held_2019"], ["count", "rtorpa_hours_2020", "pos_2020"], ["val", "held_2020", "held_2020"], ["count", "rtorpa_hours_2021", "pos_2021"], ["val", "held_2021", "held_2021"], ["count", "rtorpa_hours_2022", "pos_2022"], ["val", "held_2022", "held_2022"], ["count", "rtorpa_hours_2023", "pos_2023"], ["val", "held_2023", "held_2023"], ["count", "rtorpa_hours_2024", "pos_2024"], ["val", "held_2024", "held_2024"], ["count", "rtorpa_hours_2025", "pos_2025"], ["val", "held_2025", "held_2025"], ["count", "rtrdpa_held_2025", "rd_2025"], ["count", "rtrdpa_hours_2025", "rdpos_2025"], ["count", "rtrdpa_held_2026", "rd_2026"], ["count", "rtrdpa_hours_2026", "rdpos_2026"]]
EXPECTED = {"rtorpa_hours_2015": 2060.0, "held_2015": 8115.0, "rtorpa_hours_2016": 1456.0, "held_2016": 8137.0, "rtorpa_hours_2017": 1478.0, "held_2017": 8116.0, "rtorpa_hours_2018": 1562.0, "held_2018": 8113.0, "rtorpa_hours_2019": 2070.0, "held_2019": 8114.0, "rtorpa_hours_2020": 1470.0, "held_2020": 8142.0, "rtorpa_hours_2021": 1245.0, "held_2021": 8110.0, "rtorpa_hours_2022": 2231.0, "held_2022": 8116.0, "rtorpa_hours_2023": 1468.0, "held_2023": 8117.0, "rtorpa_hours_2024": 429.0, "held_2024": 8139.0, "rtorpa_hours_2025": 193.0, "held_2025": 8114.0, "rtrdpa_held_2025": 641.0, "rtrdpa_hours_2025": 23.0, "rtrdpa_held_2026": 8306.0, "rtrdpa_hours_2026": 1685.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q450.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
