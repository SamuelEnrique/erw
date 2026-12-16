"""Reprint the figures of question q341 of chain 920 from q341.csv alone.

Does Hoover Dam make less electricity than it used to, now that Lake Mead is lower?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q341.py [q341.csv]
"""
import csv, os, sys

SPEC = [["sum", "mwh_2014", "h2014"], ["sum", "mwh_2015", "h2015"], ["sum", "mwh_2016", "h2016"], ["sum", "mwh_2017", "h2017"], ["sum", "mwh_2018", "h2018"], ["sum", "mwh_2019", "h2019"], ["sum", "mwh_2020", "h2020"], ["sum", "mwh_2021", "h2021"], ["sum", "mwh_2022", "h2022"], ["sum", "mwh_2023", "h2023"], ["sum", "mwh_2024", "h2024"], ["sum", "ytd_2014", "ytd2014"], ["sum", "ytd_2015", "ytd2015"], ["sum", "ytd_2016", "ytd2016"], ["sum", "ytd_2017", "ytd2017"], ["sum", "ytd_2018", "ytd2018"], ["sum", "ytd_2019", "ytd2019"], ["sum", "ytd_2020", "ytd2020"], ["sum", "ytd_2021", "ytd2021"], ["sum", "ytd_2022", "ytd2022"], ["sum", "ytd_2023", "ytd2023"], ["sum", "ytd_2024", "ytd2024"], ["sum", "ytd_2025", "ytd2025"], ["mean", "lake_2000", "lake2000"], ["mean", "lake_2014", "lake2014"], ["mean", "lake_2015", "lake2015"], ["mean", "lake_2016", "lake2016"], ["mean", "lake_2017", "lake2017"], ["mean", "lake_2018", "lake2018"], ["mean", "lake_2019", "lake2019"], ["mean", "lake_2020", "lake2020"], ["mean", "lake_2021", "lake2021"], ["mean", "lake_2022", "lake2022"], ["mean", "lake_2023", "lake2023"], ["mean", "lake_2024", "lake2024"], ["mean", "lake_2025", "lake2025"]]
EXPECTED = {"mwh_2014": 3793847.735, "mwh_2015": 3650497.3865, "mwh_2016": 3566733.4869999997, "mwh_2017": 3392147.272, "mwh_2018": 3541190.958, "mwh_2019": 3331916.86, "mwh_2020": 3449085.477, "mwh_2021": 3495009.739, "mwh_2022": 3138928.576, "mwh_2023": 2704771.5640000002, "mwh_2024": 2943268.658, "ytd_2014": 3336509.925, "ytd_2015": 3166081.0765, "ytd_2016": 3071179.711, "ytd_2017": 2870732.319, "ytd_2018": 3097705.365, "ytd_2019": 3030649.835, "ytd_2020": 2984424.129, "ytd_2021": 3070048.494, "ytd_2022": 2733459.86, "ytd_2023": 2374629.937, "ytd_2024": 2596386.371, "ytd_2025": 2488328.503, "lake_2000": 1204.2214196448087, "lake_2014": 1090.7389863013698, "lake_2015": 1080.706591780822, "lake_2016": 1077.2231967213115, "lake_2017": 1083.0446301369861, "lake_2018": 1081.5672602739726, "lake_2019": 1085.4642191780822, "lake_2020": 1088.781931693989, "lake_2021": 1074.0116493150683, "lake_2022": 1051.1153643835617, "lake_2023": 1056.6056931506848, "lake_2024": 1066.9027609289617, "lake_2025": 1060.1016712328767}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q341.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
