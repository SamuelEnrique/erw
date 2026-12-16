"""Reprint the figures of question q271 of chain 920 from q271.csv alone.

How many gallons of gasoline does each American burn in a year, against the most ever?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q271.py [q271.csv]
"""
import csv, os, sys

SPEC = [["sum", "kbbl_2018", "g2018"], ["sum", "pop_2018", "pop2018"], ["count", "counties_2018", "pop2018"], ["scale", "gal_2018", "kbbl_2018", 42000], ["ratio", "gal_pp_2018", "gal_2018", "pop_2018"], ["sum", "kbbl_2019", "g2019"], ["sum", "pop_2019", "pop2019"], ["count", "counties_2019", "pop2019"], ["scale", "gal_2019", "kbbl_2019", 42000], ["ratio", "gal_pp_2019", "gal_2019", "pop_2019"], ["sum", "kbbl_2020", "g2020"], ["sum", "pop_2020", "pop2020"], ["count", "counties_2020", "pop2020"], ["scale", "gal_2020", "kbbl_2020", 42000], ["ratio", "gal_pp_2020", "gal_2020", "pop_2020"], ["sum", "kbbl_2021", "g2021"], ["sum", "pop_2021", "pop2021"], ["count", "counties_2021", "pop2021"], ["scale", "gal_2021", "kbbl_2021", 42000], ["ratio", "gal_pp_2021", "gal_2021", "pop_2021"], ["sum", "kbbl_2022", "g2022"], ["sum", "pop_2022", "pop2022"], ["count", "counties_2022", "pop2022"], ["scale", "gal_2022", "kbbl_2022", 42000], ["ratio", "gal_pp_2022", "gal_2022", "pop_2022"], ["sum", "kbbl_2023", "g2023"], ["sum", "pop_2023", "pop2023"], ["count", "counties_2023", "pop2023"], ["scale", "gal_2023", "kbbl_2023", 42000], ["ratio", "gal_pp_2023", "gal_2023", "pop_2023"], ["sum", "kbbl_2024", "g2024"], ["sum", "pop_2024", "pop2024"], ["count", "counties_2024", "pop2024"], ["scale", "gal_2024", "kbbl_2024", 42000], ["ratio", "gal_pp_2024", "gal_2024", "pop_2024"], ["sum", "kbbl_2025", "g2025"], ["sum", "pop_2025", "pop2025"], ["count", "counties_2025", "pop2025"], ["scale", "gal_2025", "kbbl_2025", 42000], ["ratio", "gal_pp_2025", "gal_2025", "pop_2025"]]
EXPECTED = {"kbbl_2018": 3405079.0, "pop_2018": 328529577.0, "counties_2018": 3143.0, "gal_2018": 143013318000.0, "gal_pp_2018": 435.3133721046979, "kbbl_2019": 3397909.0, "pop_2019": 330226227.0, "counties_2019": 3143.0, "gal_2019": 142712178000.0, "gal_pp_2019": 432.16488071372964, "kbbl_2020": 2946016.0, "pop_2020": 331578104.0, "counties_2020": 3144.0, "gal_2020": 123732672000.0, "gal_pp_2020": 373.162975803734, "kbbl_2021": 3217730.0, "pop_2021": 332100166.0, "counties_2021": 3144.0, "gal_2021": 135144660000.0, "gal_pp_2021": 406.9394533214416, "kbbl_2022": 3215611.0, "pop_2022": 333996304.0, "counties_2022": 3144.0, "gal_2022": 135055662000.0, "gal_pp_2022": 404.36274408593454, "kbbl_2023": 3264917.0, "pop_2023": 336755052.0, "counties_2023": 3144.0, "gal_2023": 137126514000.0, "gal_pp_2023": 407.1995748411222, "kbbl_2024": 3281750.0, "pop_2024": 340003797.0, "counties_2024": 3144.0, "gal_2024": 137833500000.0, "gal_pp_2024": 405.38811982737946, "kbbl_2025": 3261180.0, "pop_2025": 341784857.0, "counties_2025": 3144.0, "gal_2025": 136969560000.0, "gal_pp_2025": 400.74788919042135}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q271.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
