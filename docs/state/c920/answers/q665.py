"""Reprint the figures of question q665 of chain 920 from q665.csv alone.

Which American grid has the most batteries running at the end of 2026?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q665.py [q665.csv]
"""
import csv, os, sys

SPEC = [["sum", "mw_CAISO", "mw_CAISO"], ["sum", "mw_ERCOT", "mw_ERCOT"], ["sum", "mw_ISO-NE", "mw_ISO-NE"], ["sum", "mw_MISO", "mw_MISO"], ["sum", "mw_NYISO", "mw_NYISO"], ["sum", "mw_PJM", "mw_PJM"], ["sum", "mw_SPP", "mw_SPP"], ["sum", "mw_none", "mw_none"], ["sum", "mwh_CAISO", "mwh_CAISO"], ["sum", "mwh_ERCOT", "mwh_ERCOT"], ["sum", "mwh_ISO-NE", "mwh_ISO-NE"], ["sum", "mwh_MISO", "mwh_MISO"], ["sum", "mwh_NYISO", "mwh_NYISO"], ["sum", "mwh_PJM", "mwh_PJM"], ["sum", "mwh_SPP", "mwh_SPP"], ["sum", "mwh_none", "mwh_none"], ["sum", "mw_started_CAISO_2012", "oy_CAISO_2012"], ["sum", "mw_started_CAISO_2014", "oy_CAISO_2014"], ["sum", "mw_started_CAISO_2015", "oy_CAISO_2015"], ["sum", "mw_started_CAISO_2016", "oy_CAISO_2016"], ["sum", "mw_started_CAISO_2017", "oy_CAISO_2017"], ["sum", "mw_started_CAISO_2018", "oy_CAISO_2018"], ["sum", "mw_started_CAISO_2019", "oy_CAISO_2019"], ["sum", "mw_started_CAISO_2020", "oy_CAISO_2020"], ["sum", "mw_started_CAISO_2021", "oy_CAISO_2021"], ["sum", "mw_started_CAISO_2022", "oy_CAISO_2022"], ["sum", "mw_started_CAISO_2023", "oy_CAISO_2023"], ["sum", "mw_started_CAISO_2024", "oy_CAISO_2024"], ["sum", "mw_started_CAISO_2025", "oy_CAISO_2025"], ["sum", "mw_started_CAISO_2026", "oy_CAISO_2026"], ["sum", "mw_started_ERCOT_2012", "oy_ERCOT_2012"], ["sum", "mw_started_ERCOT_2017", "oy_ERCOT_2017"], ["sum", "mw_started_ERCOT_2018", "oy_ERCOT_2018"], ["sum", "mw_started_ERCOT_2019", "oy_ERCOT_2019"], ["sum", "mw_started_ERCOT_2020", "oy_ERCOT_2020"], ["sum", "mw_started_ERCOT_2021", "oy_ERCOT_2021"], ["sum", "mw_started_ERCOT_2022", "oy_ERCOT_2022"], ["sum", "mw_started_ERCOT_2023", "oy_ERCOT_2023"], ["sum", "mw_started_ERCOT_2024", "oy_ERCOT_2024"], ["sum", "mw_started_ERCOT_2025", "oy_ERCOT_2025"], ["sum", "mw_started_ERCOT_2026", "oy_ERCOT_2026"], ["ratio", "hours_ERCOT", "mwh_ERCOT", "mw_ERCOT"], ["ratio", "hours_CAISO", "mwh_CAISO", "mw_CAISO"], ["ratio", "hours_ISO-NE", "mwh_ISO-NE", "mw_ISO-NE"], ["ratio", "hours_MISO", "mwh_MISO", "mw_MISO"], ["ratio", "hours_NYISO", "mwh_NYISO", "mw_NYISO"], ["ratio", "hours_PJM", "mwh_PJM", "mw_PJM"], ["ratio", "hours_SPP", "mwh_SPP", "mw_SPP"], ["ratio", "hours_none", "mwh_none", "mw_none"]]
EXPECTED = {"mw_CAISO": 17265.5, "mw_ERCOT": 19604.9, "mw_ISO-NE": 1026.6, "mw_MISO": 1175.9, "mw_NYISO": 268.7, "mw_PJM": 694.7, "mw_SPP": 490.5, "mw_none": 16245.4, "mwh_CAISO": 59726.3, "mwh_ERCOT": 33020.6, "mwh_ISO-NE": 2130.8, "mwh_MISO": 3449.9, "mwh_NYISO": 760.6, "mwh_PJM": 1564.9, "mwh_SPP": 1609.5, "mwh_none": 54231.5, "mw_started_CAISO_2012": 1.5, "mw_started_CAISO_2014": 2.0, "mw_started_CAISO_2015": 3.0, "mw_started_CAISO_2016": 62.0, "mw_started_CAISO_2017": 43.5, "mw_started_CAISO_2018": 52.1, "mw_started_CAISO_2019": 17.1, "mw_started_CAISO_2020": 361.1, "mw_started_CAISO_2021": 1646.1, "mw_started_CAISO_2022": 2492.8, "mw_started_CAISO_2023": 3121.7, "mw_started_CAISO_2024": 3638.9, "mw_started_CAISO_2025": 4335.5, "mw_started_CAISO_2026": 1488.2, "mw_started_ERCOT_2012": 36.0, "mw_started_ERCOT_2017": 30.0, "mw_started_ERCOT_2018": 21.3, "mw_started_ERCOT_2019": 19.9, "mw_started_ERCOT_2020": 111.2, "mw_started_ERCOT_2021": 602.5, "mw_started_ERCOT_2022": 1309.1000000000001, "mw_started_ERCOT_2023": 2043.5, "mw_started_ERCOT_2024": 4120.3, "mw_started_ERCOT_2025": 5615.5, "mw_started_ERCOT_2026": 5695.6, "hours_ERCOT": 1.6843034139424327, "hours_CAISO": 3.459285859083143, "hours_ISO-NE": 2.075589323982077, "hours_MISO": 2.9338379113870228, "hours_NYISO": 2.8306661704503164, "hours_PJM": 2.2526270332517635, "hours_SPP": 3.2813455657492354, "hours_none": 3.33826806357492}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q665.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
