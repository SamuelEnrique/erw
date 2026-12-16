"""Reprint the figures of question q451 of chain 920 from q451.csv alone.

How much wind power did the grid of the central plains (the Southwest Power Pool) turn away this year, against last year?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q451.py [q451.csv]
"""
import csv, os, sys

SPEC = [["sum", "wind_ytd_2015", "wy2015"], ["sum", "solar_ytd_2015", "sy2015"], ["sum", "wind_full_2015", "wf2015"], ["sum", "wind_ytd_2016", "wy2016"], ["sum", "solar_ytd_2016", "sy2016"], ["sum", "wind_full_2016", "wf2016"], ["sum", "wind_ytd_2017", "wy2017"], ["sum", "solar_ytd_2017", "sy2017"], ["sum", "wind_full_2017", "wf2017"], ["sum", "wind_ytd_2018", "wy2018"], ["sum", "solar_ytd_2018", "sy2018"], ["sum", "wind_full_2018", "wf2018"], ["sum", "wind_ytd_2019", "wy2019"], ["sum", "solar_ytd_2019", "sy2019"], ["sum", "wind_full_2019", "wf2019"], ["sum", "wind_ytd_2020", "wy2020"], ["sum", "solar_ytd_2020", "sy2020"], ["sum", "wind_full_2020", "wf2020"], ["sum", "wind_ytd_2021", "wy2021"], ["sum", "solar_ytd_2021", "sy2021"], ["sum", "wind_full_2021", "wf2021"], ["sum", "wind_ytd_2022", "wy2022"], ["sum", "solar_ytd_2022", "sy2022"], ["sum", "wind_full_2022", "wf2022"], ["sum", "wind_ytd_2023", "wy2023"], ["sum", "solar_ytd_2023", "sy2023"], ["sum", "wind_full_2023", "wf2023"], ["sum", "wind_ytd_2024", "wy2024"], ["sum", "solar_ytd_2024", "sy2024"], ["sum", "wind_full_2024", "wf2024"], ["sum", "wind_ytd_2025", "wy2025"], ["sum", "solar_ytd_2025", "sy2025"], ["sum", "wind_full_2025", "wf2025"], ["sum", "wind_ytd_2026", "wy2026"], ["sum", "solar_ytd_2026", "sy2026"], ["sum", "curtailed_wind_economic_mwh_2026", "curtailed_wind_economic_mwh_2026"], ["sum", "curtailed_wind_manual_mwh_2026", "curtailed_wind_manual_mwh_2026"], ["sum", "curtailed_wind_redispatch_mwh_2026", "curtailed_wind_redispatch_mwh_2026"], ["sum", "swpw_wind_2026", "swpw_wind_2026"], ["sum", "swpw_solar_2026", "swpw_solar_2026"], ["pct", "wind_change_ytd", "wind_ytd_2026", "wind_ytd_2025"]]
EXPECTED = {"wind_ytd_2015": 275632.84, "solar_ytd_2015": 0.0, "wind_full_2015": 295944.071, "wind_ytd_2016": 632059.627, "solar_ytd_2016": 0.0, "wind_full_2016": 760917.493, "wind_ytd_2017": 1677180.954, "solar_ytd_2017": 0.0, "wind_full_2017": 1694987.8260000001, "wind_ytd_2018": 790064.165, "solar_ytd_2018": 0.0, "wind_full_2018": 838554.842, "wind_ytd_2019": 1157211.46, "solar_ytd_2019": 0.0, "wind_full_2019": 1189171.829, "wind_ytd_2020": 1928509.3159999999, "solar_ytd_2020": 0.0, "wind_full_2020": 2134390.656, "wind_ytd_2021": 5794941.069, "solar_ytd_2021": 0.0, "wind_full_2021": 6353740.393, "wind_ytd_2022": 10576426.631, "solar_ytd_2022": 4563.336, "wind_full_2022": 11235614.119, "wind_ytd_2023": 10773475.44, "solar_ytd_2023": 36126.159999999996, "wind_full_2023": 11423441.235, "wind_ytd_2024": 14923945.906, "solar_ytd_2024": 82078.739, "wind_full_2024": 15568332.363, "wind_ytd_2025": 12528263.952, "solar_ytd_2025": 102298.88, "wind_full_2025": 13389377.705, "wind_ytd_2026": 12529643.895, "solar_ytd_2026": 202327.842, "curtailed_wind_economic_mwh_2026": 1556613.865, "curtailed_wind_manual_mwh_2026": 285608.992, "curtailed_wind_redispatch_mwh_2026": 10687421.028, "swpw_wind_2026": 42028.921, "swpw_solar_2026": 212512.51, "wind_change_ytd": 0.01101463862260843}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q451.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
