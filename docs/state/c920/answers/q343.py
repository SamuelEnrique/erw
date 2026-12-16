"""Reprint the figures of question q343 of chain 920 from q343.csv alone.

How many earthquakes shook the oil fields of Texas and Oklahoma in 2025, against 2010?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q343.py [q343.csv]
"""
import csv, os, sys

SPEC = [["count", "ok_2010", "ok2010"], ["count", "ok_2011", "ok2011"], ["count", "ok_2012", "ok2012"], ["count", "ok_2013", "ok2013"], ["count", "ok_2014", "ok2014"], ["count", "ok_2015", "ok2015"], ["count", "ok_2016", "ok2016"], ["count", "ok_2017", "ok2017"], ["count", "ok_2018", "ok2018"], ["count", "ok_2019", "ok2019"], ["count", "ok_2020", "ok2020"], ["count", "ok_2021", "ok2021"], ["count", "ok_2022", "ok2022"], ["count", "ok_2023", "ok2023"], ["count", "ok_2024", "ok2024"], ["count", "ok_2025", "ok2025"], ["count", "ok_ytd_2025", "okytd2025"], ["count", "ok_ytd_2026", "okytd2026"], ["count", "te_2010", "te2010"], ["count", "te_2011", "te2011"], ["count", "te_2012", "te2012"], ["count", "te_2013", "te2013"], ["count", "te_2014", "te2014"], ["count", "te_2015", "te2015"], ["count", "te_2016", "te2016"], ["count", "te_2017", "te2017"], ["count", "te_2018", "te2018"], ["count", "te_2019", "te2019"], ["count", "te_2020", "te2020"], ["count", "te_2021", "te2021"], ["count", "te_2022", "te2022"], ["count", "te_2023", "te2023"], ["count", "te_2024", "te2024"], ["count", "te_2025", "te2025"], ["count", "te_ytd_2025", "teytd2025"], ["count", "te_ytd_2026", "teytd2026"], ["count", "nm_2010", "nm2010"], ["count", "nm_2011", "nm2011"], ["count", "nm_2012", "nm2012"], ["count", "nm_2013", "nm2013"], ["count", "nm_2014", "nm2014"], ["count", "nm_2015", "nm2015"], ["count", "nm_2016", "nm2016"], ["count", "nm_2017", "nm2017"], ["count", "nm_2018", "nm2018"], ["count", "nm_2019", "nm2019"], ["count", "nm_2020", "nm2020"], ["count", "nm_2021", "nm2021"], ["count", "nm_2022", "nm2022"], ["count", "nm_2023", "nm2023"], ["count", "nm_2024", "nm2024"], ["count", "nm_2025", "nm2025"], ["count", "nm_ytd_2025", "nmytd2025"], ["count", "nm_ytd_2026", "nmytd2026"]]
EXPECTED = {"ok_2010": 141.0, "ok_2011": 149.0, "ok_2012": 80.0, "ok_2013": 254.0, "ok_2014": 1883.0, "ok_2015": 2764.0, "ok_2016": 2003.0, "ok_2017": 924.0, "ok_2018": 572.0, "ok_2019": 217.0, "ok_2020": 126.0, "ok_2021": 117.0, "ok_2022": 75.0, "ok_2023": 53.0, "ok_2024": 65.0, "ok_2025": 28.0, "ok_ytd_2025": 24.0, "ok_ytd_2026": 37.0, "te_2010": 17.0, "te_2011": 41.0, "te_2012": 28.0, "te_2013": 49.0, "te_2014": 37.0, "te_2015": 61.0, "te_2016": 16.0, "te_2017": 57.0, "te_2018": 103.0, "te_2019": 120.0, "te_2020": 166.0, "te_2021": 327.0, "te_2022": 456.0, "te_2023": 443.0, "te_2024": 414.0, "te_2025": 255.0, "te_ytd_2025": 206.0, "te_ytd_2026": 232.0, "nm_2010": 7.0, "nm_2011": 10.0, "nm_2012": 5.0, "nm_2013": 7.0, "nm_2014": 5.0, "nm_2015": 12.0, "nm_2016": 3.0, "nm_2017": 9.0, "nm_2018": 19.0, "nm_2019": 45.0, "nm_2020": 141.0, "nm_2021": 355.0, "nm_2022": 392.0, "nm_2023": 322.0, "nm_2024": 253.0, "nm_2025": 301.0, "nm_ytd_2025": 248.0, "nm_ytd_2026": 281.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q343.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
