"""Reprint the figures of question q418 of chain 920 from q418.csv alone.

How much of Spain's electricity came from the sun this year, against five years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q418.py [q418.csv]
"""
import csv, os, sys

SPEC = [["sum", "pv_mwh_2020", "solar_photovoltaic2020"], ["sum", "ren_2020", "renewable_generation2020"], ["sum", "nonren_2020", "non_renewable_generation2020"], ["sum", "gen_2020", "gen2020"], ["sum", "st_mwh_2020", "thermal_solar2020"], ["sum", "pv_mwh_2025", "solar_photovoltaic2025"], ["sum", "ren_2025", "renewable_generation2025"], ["sum", "nonren_2025", "non_renewable_generation2025"], ["sum", "gen_2025", "gen2025"], ["sum", "st_mwh_2025", "thermal_solar2025"], ["share", "pv_share_2020", "pv_mwh_2020", "gen_2020"], ["share", "pv_share_2025", "pv_mwh_2025", "gen_2025"], ["ratio", "pv_times", "pv_mwh_2025", "pv_mwh_2020"]]
EXPECTED = {"pv_mwh_2020": 15302144.732, "ren_2020": 110605198.34300001, "nonren_2020": 138042111.25, "gen_2020": 248647309.59300002, "st_mwh_2020": 4538310.13, "pv_mwh_2025": 50272834.212, "ren_2025": 151053004.99450007, "nonren_2025": 121268305.7615, "gen_2025": 272321310.7560001, "st_mwh_2025": 3681999.522, "pv_share_2020": 6.154156567005457, "pv_share_2025": 18.460852025291718, "pv_times": 3.2853456226217057}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q418.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
