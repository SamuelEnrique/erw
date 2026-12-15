"""Reprint the figures of question q183 of chain 920 from q183.csv alone.

Does the country spend more on electricity at home than on gasoline?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q183.py [q183.csv]
"""
import csv, os, sys

SPEC = [["sum", "es17", "es17"], ["sum", "es26", "es26"], ["sum", "gq17", "gq17"], ["sum", "gq26", "gq26"], ["sum", "kwh_2017", "kwh_2017"], ["sum", "gal_2017", "gal_2017"], ["sum", "kwh_2018", "kwh_2018"], ["sum", "gal_2018", "gal_2018"], ["sum", "kwh_2019", "kwh_2019"], ["sum", "gal_2019", "gal_2019"], ["sum", "kwh_2020", "kwh_2020"], ["sum", "gal_2020", "gal_2020"], ["sum", "kwh_2021", "kwh_2021"], ["sum", "gal_2021", "gal_2021"], ["sum", "kwh_2022", "kwh_2022"], ["sum", "gal_2022", "gal_2022"], ["sum", "kwh_2023", "kwh_2023"], ["sum", "gal_2023", "gal_2023"], ["sum", "kwh_2024", "kwh_2024"], ["sum", "gal_2024", "gal_2024"], ["sum", "kwh_2025", "kwh_2025"], ["sum", "gal_2025", "gal_2025"], ["sum", "kwh_2026", "kwh_2026"], ["sum", "gal_2026", "gal_2026"]]
EXPECTED = {"es17": 794725568.15, "es26": 892348586.11, "gq17": 1970527.0, "gq26": 1858505.0, "kwh_2017": 794725568.15, "gal_2017": 1970527.0, "kwh_2018": 852667659.05, "gal_2018": 1976023.0, "kwh_2019": 827110919.6700001, "gal_2019": 1974206.0, "kwh_2020": 842906374.19, "gal_2020": 1684168.0, "kwh_2021": 859305120.38, "gal_2021": 1839375.0, "kwh_2022": 885374405.76, "gal_2022": 1863347.0, "kwh_2023": 831620663.7, "gal_2023": 1890983.0, "kwh_2024": 866066213.19, "gal_2024": 1907192.0, "kwh_2025": 897378698.75, "gal_2025": 1891127.0, "kwh_2026": 892348586.11, "gal_2026": 1858505.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q183.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
