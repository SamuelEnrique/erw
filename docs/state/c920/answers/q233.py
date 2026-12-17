"""Reprint the figures of question q233 of chain 920 from q233.csv alone.

Does the US ship more natural gas abroad by sea than all its homes burn?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q233.py [q233.csv]
"""
import csv, os, sys

SPEC = [["sum", "lng_2016", "l2016"], ["sum", "home_2016", "h2016"], ["ratio", "lng_over_home_2016", "lng_2016", "home_2016"], ["sum", "lng_2017", "l2017"], ["sum", "home_2017", "h2017"], ["ratio", "lng_over_home_2017", "lng_2017", "home_2017"], ["sum", "lng_2018", "l2018"], ["sum", "home_2018", "h2018"], ["ratio", "lng_over_home_2018", "lng_2018", "home_2018"], ["sum", "lng_2019", "l2019"], ["sum", "home_2019", "h2019"], ["ratio", "lng_over_home_2019", "lng_2019", "home_2019"], ["sum", "lng_2020", "l2020"], ["sum", "home_2020", "h2020"], ["ratio", "lng_over_home_2020", "lng_2020", "home_2020"], ["sum", "lng_2021", "l2021"], ["sum", "home_2021", "h2021"], ["ratio", "lng_over_home_2021", "lng_2021", "home_2021"], ["sum", "lng_2022", "l2022"], ["sum", "home_2022", "h2022"], ["ratio", "lng_over_home_2022", "lng_2022", "home_2022"], ["sum", "lng_2023", "l2023"], ["sum", "home_2023", "h2023"], ["ratio", "lng_over_home_2023", "lng_2023", "home_2023"], ["sum", "lng_2024", "l2024"], ["sum", "home_2024", "h2024"], ["ratio", "lng_over_home_2024", "lng_2024", "home_2024"], ["sum", "lng_2025", "l2025"], ["sum", "home_2025", "h2025"], ["ratio", "lng_over_home_2025", "lng_2025", "home_2025"], ["sum", "lng_jan_2025", "lj2025"], ["sum", "home_jan_2025", "hj2025"], ["ratio", "lng_over_home_jan_2025", "lng_jan_2025", "home_jan_2025"], ["sum", "lng_jan_2026", "lj2026"], ["sum", "home_jan_2026", "hj2026"], ["ratio", "lng_over_home_jan_2026", "lng_jan_2026", "home_jan_2026"]]
EXPECTED = {"lng_2016": 186840.0, "home_2016": 4346587.0, "lng_over_home_2016": 0.042985450423516196, "lng_2017": 707542.0, "home_2017": 4413323.0, "lng_over_home_2017": 0.1603195596606004, "lng_2018": 1083118.0, "home_2018": 4997554.0, "lng_over_home_2018": 0.21672962413212543, "lng_2019": 1819547.0, "home_2019": 5018519.0, "lng_over_home_2019": 0.3625665261006285, "lng_2020": 2389964.0, "home_2020": 4674457.0, "lng_over_home_2020": 0.511281631214064, "lng_2021": 3560818.0, "home_2021": 4716660.0, "lng_over_home_2021": 0.7549448126428447, "lng_2022": 3865643.0, "home_2022": 4964255.0, "lng_over_home_2022": 0.7786954940872296, "lng_2023": 4343026.0, "home_2023": 4524344.0, "lng_over_home_2023": 0.9599239138314859, "lng_2024": 4367171.0, "home_2024": 4389002.0, "lng_over_home_2024": 0.9950259762925604, "lng_2025": 5508984.0, "home_2025": 4842571.0, "lng_over_home_2025": 1.1376155352187918, "lng_jan_2025": 3008259.0, "home_jan_2025": 3115009.0, "lng_over_home_jan_2025": 0.965730436091838, "lng_jan_2026": 3686303.0, "home_jan_2026": 2886921.0, "lng_over_home_jan_2026": 1.2768977744801469}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q233.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
