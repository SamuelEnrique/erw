"""Reprint the figures of question q534 of chain 920 from q534.csv alone.

How many power stations does Britain have, and what fuels the largest?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q534.py [q534.csv]
"""
import csv, os, sys

SPEC = [["count", "stations", "all"], ["sum", "mw", "all"], ["max", "largest_mw", "all"], ["argmax", "largest", "all"], ["sum", "mw_bioenergy", "t_bioenergy"], ["sum", "mw_fossil_fuel", "t_fossil_fuel"], ["sum", "mw_hydro", "t_hydro"], ["sum", "mw_nuclear", "t_nuclear"], ["sum", "mw_pumped_hydro", "t_pumped_hydro"], ["sum", "mw_solar", "t_solar"], ["sum", "mw_wind", "t_wind"], ["share", "share_pct_bioenergy", "mw_bioenergy", "mw"], ["share", "share_pct_fossil_fuel", "mw_fossil_fuel", "mw"], ["share", "share_pct_hydro", "mw_hydro", "mw"], ["share", "share_pct_nuclear", "mw_nuclear", "mw"], ["share", "share_pct_pumped_hydro", "mw_pumped_hydro", "mw"], ["share", "share_pct_solar", "mw_solar", "mw"], ["share", "share_pct_wind", "mw_wind", "mw"]]
EXPECTED = {"stations": 1364.0, "mw": 85099.538665, "largest_mw": 2580.0, "largest": "Drax Power Station Biomass Units", "mw_bioenergy": 3838.316, "mw_fossil_fuel": 34720.2, "mw_hydro": 1466.547, "mw_nuclear": 5883.0, "mw_pumped_hydro": 2900.0, "mw_solar": 6453.982265, "mw_wind": 29837.4934, "share_pct_bioenergy": 4.510384028178796, "share_pct_fossil_fuel": 40.79951612508545, "share_pct_hydro": 1.7233313164871078, "share_pct_nuclear": 6.913080954714481, "share_pct_pumped_hydro": 3.4077740555281304, "share_pct_solar": 7.584039075001958, "share_pct_wind": 35.06187444500408}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q534.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
