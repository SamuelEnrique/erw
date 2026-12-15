"""Reprint the figures of question q93 of chain 920 from q93.csv alone.

How much new generating capacity is planned to switch on in 2027, and which source leads?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q93.py [q93.csv]
"""
import csv, os, sys

SPEC = [["sum", "all_mw", "p_all"], ["count", "all_units", "p_all"], ["sum", "uc_mw", "p_uc"], ["share", "uc_share_pct", "uc_mw", "all_mw"], ["sum", "added26_mw", "a26"], ["sum", "biomass_mw", "p_biomass"], ["share", "biomass_share_pct", "biomass_mw", "all_mw"], ["sum", "geothermal_mw", "p_geothermal"], ["share", "geothermal_share_pct", "geothermal_mw", "all_mw"], ["sum", "hydro_mw", "p_hydro"], ["share", "hydro_share_pct", "hydro_mw", "all_mw"], ["sum", "natural_gas_mw", "p_natural_gas"], ["share", "natural_gas_share_pct", "natural_gas_mw", "all_mw"], ["sum", "petroleum_mw", "p_petroleum"], ["share", "petroleum_share_pct", "petroleum_mw", "all_mw"], ["sum", "solar_mw", "p_solar"], ["share", "solar_share_pct", "solar_mw", "all_mw"], ["sum", "storage_mw", "p_storage"], ["share", "storage_share_pct", "storage_mw", "all_mw"], ["sum", "wind_mw", "p_wind"], ["share", "wind_share_pct", "wind_mw", "all_mw"]]
EXPECTED = {"all_mw": 94302.9, "all_units": 918.0, "uc_mw": 49858.4, "uc_share_pct": 52.87048436474383, "added26_mw": 47033.2, "biomass_mw": 84.0, "biomass_share_pct": 0.08907467320729268, "geothermal_mw": 112.5, "geothermal_share_pct": 0.11929643733119555, "hydro_mw": 32.4, "hydro_share_pct": 0.034357373951384315, "natural_gas_mw": 10743.0, "natural_gas_share_pct": 11.392014455546967, "petroleum_mw": 150.6, "petroleum_share_pct": 0.15969816410736043, "solar_mw": 45289.4, "solar_share_pct": 48.025458389932865, "storage_mw": 27992.4, "storage_share_pct": 29.68349859866452, "wind_mw": 9898.6, "wind_share_pct": 10.496601907258421}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q93.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
