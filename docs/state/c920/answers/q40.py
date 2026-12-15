"""Reprint the figures of question q40 of chain 920 from q40.csv alone.

Which source of power grew most this year, measured by electricity made?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q40.py [q40.csv]
"""
import csv, os, sys

SPEC = [["sum", "2024_coal", "2024_coal"], ["sum", "2024_hydro", "2024_hydro"], ["sum", "2024_natural_gas", "2024_natural_gas"], ["sum", "2024_nuclear", "2024_nuclear"], ["sum", "2024_oil_and_other", "2024_oil_and_other"], ["sum", "2024_other_renewables", "2024_other_renewables"], ["sum", "2024_solar", "2024_solar"], ["sum", "2024_wind", "2024_wind"], ["sum", "2024_total", "2024_total"], ["sum", "2025_coal", "2025_coal"], ["sum", "2025_hydro", "2025_hydro"], ["sum", "2025_natural_gas", "2025_natural_gas"], ["sum", "2025_nuclear", "2025_nuclear"], ["sum", "2025_oil_and_other", "2025_oil_and_other"], ["sum", "2025_other_renewables", "2025_other_renewables"], ["sum", "2025_solar", "2025_solar"], ["sum", "2025_wind", "2025_wind"], ["sum", "2025_total", "2025_total"], ["sum", "2026_coal", "2026_coal"], ["sum", "2026_hydro", "2026_hydro"], ["sum", "2026_natural_gas", "2026_natural_gas"], ["sum", "2026_nuclear", "2026_nuclear"], ["sum", "2026_oil_and_other", "2026_oil_and_other"], ["sum", "2026_other_renewables", "2026_other_renewables"], ["sum", "2026_solar", "2026_solar"], ["sum", "2026_wind", "2026_wind"], ["sum", "2026_total", "2026_total"], ["diff", "coal_added", "2026_coal", "2025_coal"], ["diff", "hydro_added", "2026_hydro", "2025_hydro"], ["diff", "natural_gas_added", "2026_natural_gas", "2025_natural_gas"], ["diff", "nuclear_added", "2026_nuclear", "2025_nuclear"], ["diff", "oil_and_other_added", "2026_oil_and_other", "2025_oil_and_other"], ["diff", "other_renewables_added", "2026_other_renewables", "2025_other_renewables"], ["diff", "solar_added", "2026_solar", "2025_solar"], ["diff", "wind_added", "2026_wind", "2025_wind"], ["pct", "coal_pct", "2026_coal", "2025_coal"], ["pct", "hydro_pct", "2026_hydro", "2025_hydro"], ["pct", "natural_gas_pct", "2026_natural_gas", "2025_natural_gas"], ["pct", "nuclear_pct", "2026_nuclear", "2025_nuclear"], ["pct", "oil_and_other_pct", "2026_oil_and_other", "2025_oil_and_other"], ["pct", "other_renewables_pct", "2026_other_renewables", "2025_other_renewables"], ["pct", "solar_pct", "2026_solar", "2025_solar"], ["pct", "wind_pct", "2026_wind", "2025_wind"], ["share", "2025_coal_share", "2025_coal", "2025_total"], ["share", "2025_hydro_share", "2025_hydro", "2025_total"], ["share", "2025_natural_gas_share", "2025_natural_gas", "2025_total"], ["share", "2025_nuclear_share", "2025_nuclear", "2025_total"], ["share", "2025_oil_and_other_share", "2025_oil_and_other", "2025_total"], ["share", "2025_other_renewables_share", "2025_other_renewables", "2025_total"], ["share", "2025_solar_share", "2025_solar", "2025_total"], ["share", "2025_wind_share", "2025_wind", "2025_total"], ["share", "2026_coal_share", "2026_coal", "2026_total"], ["share", "2026_hydro_share", "2026_hydro", "2026_total"], ["share", "2026_natural_gas_share", "2026_natural_gas", "2026_total"], ["share", "2026_nuclear_share", "2026_nuclear", "2026_total"], ["share", "2026_oil_and_other_share", "2026_oil_and_other", "2026_total"], ["share", "2026_other_renewables_share", "2026_other_renewables", "2026_total"], ["share", "2026_solar_share", "2026_solar", "2026_total"], ["share", "2026_wind_share", "2026_wind", "2026_total"], ["pct", "total_pct", "2026_total", "2025_total"], ["pct", "coal_2025_vs_2024_pct", "2025_coal", "2024_coal"]]
EXPECTED = {"2024_coal": 497541616.26, "2024_hydro": 191287279.26, "2024_natural_gas": 1437874848.95, "2024_nuclear": 589987812.0, "2024_oil_and_other": 21493872.57, "2024_other_renewables": 46609607.87, "2024_solar": 173563914.78, "2024_wind": 332652304.7, "2024_total": 3291011256.39, "2025_coal": 560330386.3199999, "2025_hydro": 188615185.4, "2025_natural_gas": 1387447131.5900002, "2025_nuclear": 589437167.0, "2025_oil_and_other": 22701388.439999998, "2025_other_renewables": 45609613.63, "2025_solar": 241315773.67, "2025_wind": 335423644.5, "2025_total": 3370880290.55, "2026_coal": 522893728.67, "2026_hydro": 196414790.6, "2026_natural_gas": 1428130927.08, "2026_nuclear": 595750466.0, "2026_oil_and_other": 23705534.55, "2026_other_renewables": 45735929.64, "2026_solar": 288377155.65999997, "2026_wind": 367014437.03, "2026_total": 3468022969.23, "coal_added": -37436657.64999992, "hydro_added": 7799605.199999988, "natural_gas_added": 40683795.48999977, "nuclear_added": 6313299.0, "oil_and_other_added": 1004146.1100000031, "other_renewables_added": 126316.00999999791, "solar_added": 47061381.98999998, "wind_added": 31590792.52999997, "coal_pct": -6.681175707044407, "hydro_pct": 4.135194726479319, "natural_gas_pct": 2.9322771703291117, "nuclear_pct": 1.07107243205109, "oil_and_other_pct": 4.42328059648851, "other_renewables_pct": 0.2769504057296146, "solar_pct": 19.501991632903604, "wind_pct": 9.41817699735832, "2025_coal_share": 16.62267235923039, "2025_hydro_share": 5.59542817135239, "2025_natural_gas_share": 41.15978652459418, "2025_nuclear_share": 17.486149497875704, "2025_oil_and_other_share": 0.6734557884966004, "2025_other_renewables_share": 1.353047563209616, "2025_solar_share": 7.158835463439919, "2025_wind_share": 9.950624631801194, "2026_coal_share": 15.077573975413932, "2026_hydro_share": 5.663595435863266, "2026_natural_gas_share": 41.17997313602238, "2026_nuclear_share": 17.178388704048107, "2026_oil_and_other_share": 0.683546065303694, "2026_other_renewables_share": 1.3187896979285196, "2026_solar_share": 8.315318503326635, "2026_wind_share": 10.582814482093458, "total_pct": 2.881819296648769, "coal_2025_vs_2024_pct": 12.619802647260059}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q40.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
