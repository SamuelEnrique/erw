"""Reprint the figures of question q353 of chain 920 from q353.csv alone.

How many coal mines are still working in the US, against 2008?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q353.py [q353.csv]
"""
import csv, os, sys

SPEC = [["count", "mines_2010", "m2010"], ["sum", "tons_2010", "m2010"], ["count", "mines_2011", "m2011"], ["sum", "tons_2011", "m2011"], ["count", "mines_2012", "m2012"], ["sum", "tons_2012", "m2012"], ["count", "mines_2013", "m2013"], ["sum", "tons_2013", "m2013"], ["count", "mines_2014", "m2014"], ["sum", "tons_2014", "m2014"], ["count", "mines_2015", "m2015"], ["sum", "tons_2015", "m2015"], ["count", "mines_2016", "m2016"], ["sum", "tons_2016", "m2016"], ["count", "mines_2017", "m2017"], ["sum", "tons_2017", "m2017"], ["count", "mines_2018", "m2018"], ["sum", "tons_2018", "m2018"], ["count", "mines_2019", "m2019"], ["sum", "tons_2019", "m2019"], ["count", "mines_2020", "m2020"], ["sum", "tons_2020", "m2020"], ["count", "mines_2021", "m2021"], ["sum", "tons_2021", "m2021"], ["count", "mines_2022", "m2022"], ["sum", "tons_2022", "m2022"], ["count", "mines_2023", "m2023"], ["sum", "tons_2023", "m2023"], ["count", "mines_2024", "m2024"], ["sum", "tons_2024", "m2024"], ["count", "mines_2025", "m2025"], ["sum", "tons_2025", "m2025"], ["pct", "mines_vs_2010", "mines_2025", "mines_2010"], ["pct", "tons_vs_2010", "tons_2025", "tons_2010"]]
EXPECTED = {"mines_2010": 1287.0, "tons_2010": 1086385806.0, "mines_2011": 1326.0, "tons_2011": 1094967246.0, "mines_2012": 1230.0, "tons_2012": 1017762844.0, "mines_2013": 1064.0, "tons_2013": 983998063.0, "mines_2014": 987.0, "tons_2014": 1000052461.0, "mines_2015": 854.0, "tons_2015": 896752414.0, "mines_2016": 710.0, "tons_2016": 728318116.0, "mines_2017": 685.0, "tons_2017": 774731380.0, "mines_2018": 680.0, "tons_2018": 756126288.0, "mines_2019": 669.0, "tons_2019": 706289695.0, "mines_2020": 552.0, "tons_2020": 535470872.0, "mines_2021": 514.0, "tons_2021": 577686163.0, "mines_2022": 548.0, "tons_2022": 595379252.0, "mines_2023": 561.0, "tons_2023": 578085383.0, "mines_2024": 525.0, "tons_2024": 512548386.0, "mines_2025": 473.0, "tons_2025": 527653155.0, "mines_vs_2010": -63.24786324786324, "tons_vs_2010": -51.43040786377874}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q353.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
