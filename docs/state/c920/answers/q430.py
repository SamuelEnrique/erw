"""Reprint the figures of question q430 of chain 920 from q430.csv alone.

What does it cost to build a wind farm now, for each kilowatt, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q430.py [q430.csv]
"""
import csv, os, sys

SPEC = [["val", "capex_2012", "capex2012"], ["val", "lcoe_2012", "lcoe2012"], ["val", "capex_2013", "capex2013"], ["val", "lcoe_2013", "lcoe2013"], ["val", "capex_2014", "capex2014"], ["val", "lcoe_2014", "lcoe2014"], ["val", "capex_2015", "capex2015"], ["val", "lcoe_2015", "lcoe2015"], ["val", "capex_2016", "capex2016"], ["val", "lcoe_2016", "lcoe2016"], ["val", "capex_2017", "capex2017"], ["val", "lcoe_2017", "lcoe2017"], ["val", "capex_2018", "capex2018"], ["val", "lcoe_2018", "lcoe2018"], ["val", "capex_2019", "capex2019"], ["val", "lcoe_2019", "lcoe2019"], ["val", "capex_2020", "capex2020"], ["val", "lcoe_2020", "lcoe2020"], ["val", "capex_2021", "capex2021"], ["val", "lcoe_2021", "lcoe2021"], ["val", "capex_2022", "capex2022"], ["val", "lcoe_2022", "lcoe2022"], ["val", "capex_2023", "capex2023"], ["val", "lcoe_2023", "lcoe2023"], ["val", "capex_2024", "capex2024"], ["val", "lcoe_2024", "lcoe2024"], ["val", "capex_2025", "capex2025"], ["val", "lcoe_2025", "lcoe2025"], ["min", "capex_min", "capall"], ["pct", "capex_change_10y", "capex_2025", "capex_2015"], ["pct", "capex_change_from_2022", "capex_2025", "capex_2022"], ["pct", "lcoe_change_10y", "lcoe_2025", "lcoe_2015"]]
EXPECTED = {"capex_2012": 2688.8384300786893, "lcoe_2012": 91.36182000682834, "capex_2013": 2637.9123930849487, "lcoe_2013": 74.43519705838126, "capex_2014": 2313.575650458822, "lcoe_2014": 61.57898887665392, "capex_2015": 2132.9801729098745, "lcoe_2015": 57.00550088761535, "capex_2016": 2163.6369890316723, "lcoe_2016": 50.78476398787975, "capex_2017": 2064.477179755346, "lcoe_2017": 47.7113979608697, "capex_2018": 1817.405787152282, "lcoe_2018": 42.02447137044419, "capex_2019": 1766.1468166399966, "lcoe_2019": 43.31181953746955, "capex_2020": 1801.7885968082696, "lcoe_2020": 44.12552479642236, "capex_2021": 1774.4060423704711, "lcoe_2021": 44.13794642895609, "capex_2022": 1583.137997592088, "lcoe_2022": 39.83157083728906, "capex_2023": 1858.2986265366767, "lcoe_2023": 47.913357749447385, "capex_2024": 1890.5012224135, "lcoe_2024": 49.38311273828172, "capex_2025": 2096.227202810496, "lcoe_2025": 52.08801267790668, "capex_min": 1583.137997592088, "capex_change_10y": -1.7230807189941744, "capex_change_from_2022": 32.40963238825696, "lcoe_change_10y": -8.626339797282634}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q430.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
