"""Reprint the figures of question q214 of chain 920 from q214.csv alone.

Do the old "water batteries" (pumped storage) still hold more power than the new grid batteries?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q214.py [q214.csv]
"""
import csv, os, sys

SPEC = [["sum", "ph_mw", "ph"], ["count", "ph_n", "ph"], ["sum", "bt_mw", "bt"], ["count", "bt_n", "bt"], ["sum", "bt15_mw", "bt15"], ["ratio", "bt_over_ph", "bt_mw", "ph_mw"], ["sum", "bt_mwh", "bt_mwh"], ["count", "bt_mwh_n", "bt_mwh"], ["ratio", "bt_hours", "bt_mwh", "bt_mw"], ["sum", "bt_mw_2003", "bt2003"], ["sum", "bt_mw_2011", "bt2011"], ["sum", "bt_mw_2012", "bt2012"], ["sum", "bt_mw_2013", "bt2013"], ["sum", "bt_mw_2014", "bt2014"], ["sum", "bt_mw_2015", "bt2015"], ["sum", "bt_mw_2016", "bt2016"], ["sum", "bt_mw_2017", "bt2017"], ["sum", "bt_mw_2018", "bt2018"], ["sum", "bt_mw_2019", "bt2019"], ["sum", "bt_mw_2020", "bt2020"], ["sum", "bt_mw_2021", "bt2021"], ["sum", "bt_mw_2022", "bt2022"], ["sum", "bt_mw_2023", "bt2023"], ["sum", "bt_mw_2024", "bt2024"], ["sum", "bt_mw_2025", "bt2025"], ["sum", "bt_mw_2026", "bt2026"]]
EXPECTED = {"ph_mw": 21931.2, "ph_n": 145.0, "bt_mw": 56264.2, "bt_n": 1146.0, "bt15_mw": 56136.4, "bt_over_ph": 2.5654866126796527, "bt_mwh": 155104.1, "bt_mwh_n": 1144.0, "bt_hours": 2.756710306020525, "bt_mw_2003": 40.0, "bt_mw_2011": 0.8, "bt_mw_2012": 60.5, "bt_mw_2013": 4.5, "bt_mw_2014": 22.0, "bt_mw_2015": 99.9, "bt_mw_2016": 185.2, "bt_mw_2017": 82.6, "bt_mw_2018": 200.4, "bt_mw_2019": 193.1, "bt_mw_2020": 584.0, "bt_mw_2021": 3005.8, "bt_mw_2022": 4126.5, "bt_mw_2023": 7118.5, "bt_mw_2024": 11066.0, "bt_mw_2025": 16375.4, "bt_mw_2026": 13099.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q214.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
