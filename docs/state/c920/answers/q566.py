"""Reprint the figures of question q566 of chain 920 from q566.csv alone.

How much of Northern Ireland's electricity comes from wind in winter, against summer?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q566.py [q566.csv]
"""
import csv, os, sys

SPEC = [["sum", "wind_mwh_winter_2025", "w_winter"], ["sum", "_t_winter", "t_winter"], ["share", "wind_share_pct_winter_2025", "wind_mwh_winter_2025", "_t_winter"], ["sum", "wind_mwh_summer_2025", "w_summer"], ["sum", "_t_summer", "t_summer"], ["share", "wind_share_pct_summer_2025", "wind_mwh_summer_2025", "_t_summer"], ["sum", "wind_mwh_year_2025", "w_2025_year"], ["sum", "_t_year", "t_2025_year"], ["share", "wind_share_pct_year_2025", "wind_mwh_year_2025", "_t_year"], ["sum", "_w18", "w_2018_year"], ["sum", "_t18", "t_2018_year"], ["share", "wind_share_pct_year_2018", "_w18", "_t18"], ["ratio", "winter_over_summer_mwh", "wind_mwh_winter_2025", "wind_mwh_summer_2025"]]
EXPECTED = {"wind_mwh_winter_2025": 935000.0, "_t_winter": 2357000.0, "wind_share_pct_winter_2025": 39.66907085277895, "wind_mwh_summer_2025": 571000.0, "_t_summer": 1811000.0, "wind_share_pct_summer_2025": 31.52954168967421, "wind_mwh_year_2025": 2936000.0, "_t_year": 8178000.0, "wind_share_pct_year_2025": 35.90119833700171, "_w18": 2967000.0, "_t18": 9340000.0, "wind_share_pct_year_2018": 31.76659528907923, "winter_over_summer_mwh": 1.637478108581436}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q566.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
