"""Reprint the figures of question q664 of chain 920 from q664.csv alone.

Was 2026 a harder year for America's grids than 2025?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q664.py [q664.csv]
"""
import csv, os, sys

SPEC = [["val", "caiso_evening_ramp_3h_max_mw_2025", "caiso_evening_ramp_3h_max_mw_2025"], ["val", "caiso_evening_ramp_3h_max_mw_2026", "caiso_evening_ramp_3h_max_mw_2026"], ["val", "caiso_months_held_2025", "caiso_months_held_2025"], ["val", "caiso_months_held_2026", "caiso_months_held_2026"], ["val", "caiso_peak_demand_mw_2025", "caiso_peak_demand_mw_2025"], ["val", "caiso_peak_demand_mw_2026", "caiso_peak_demand_mw_2026"], ["val", "ercot_evening_ramp_3h_max_mw_2026", "ercot_evening_ramp_3h_max_mw_2026"], ["val", "ercot_evening_ramp_3h_max_mw_2025", "ercot_evening_ramp_3h_max_mw_2025"], ["val", "ercot_months_held_2025", "ercot_months_held_2025"], ["val", "ercot_months_held_2026", "ercot_months_held_2026"], ["val", "ercot_peak_demand_mw_2025", "ercot_peak_demand_mw_2025"], ["val", "ercot_peak_demand_mw_2026", "ercot_peak_demand_mw_2026"], ["val", "isone_evening_ramp_3h_max_mw_2026", "isone_evening_ramp_3h_max_mw_2026"], ["val", "isone_evening_ramp_3h_max_mw_2025", "isone_evening_ramp_3h_max_mw_2025"], ["val", "isone_months_held_2026", "isone_months_held_2026"], ["val", "isone_months_held_2025", "isone_months_held_2025"], ["val", "isone_peak_demand_mw_2025", "isone_peak_demand_mw_2025"], ["val", "isone_peak_demand_mw_2026", "isone_peak_demand_mw_2026"], ["val", "miso_evening_ramp_3h_max_mw_2025", "miso_evening_ramp_3h_max_mw_2025"], ["val", "miso_evening_ramp_3h_max_mw_2026", "miso_evening_ramp_3h_max_mw_2026"], ["val", "miso_months_held_2025", "miso_months_held_2025"], ["val", "miso_months_held_2026", "miso_months_held_2026"], ["val", "miso_peak_demand_mw_2026", "miso_peak_demand_mw_2026"], ["val", "miso_peak_demand_mw_2025", "miso_peak_demand_mw_2025"], ["val", "nyiso_evening_ramp_3h_max_mw_2026", "nyiso_evening_ramp_3h_max_mw_2026"], ["val", "nyiso_evening_ramp_3h_max_mw_2025", "nyiso_evening_ramp_3h_max_mw_2025"], ["val", "nyiso_months_held_2025", "nyiso_months_held_2025"], ["val", "nyiso_months_held_2026", "nyiso_months_held_2026"], ["val", "nyiso_peak_demand_mw_2025", "nyiso_peak_demand_mw_2025"], ["val", "nyiso_peak_demand_mw_2026", "nyiso_peak_demand_mw_2026"], ["val", "pjm_evening_ramp_3h_max_mw_2025", "pjm_evening_ramp_3h_max_mw_2025"], ["val", "pjm_evening_ramp_3h_max_mw_2026", "pjm_evening_ramp_3h_max_mw_2026"], ["val", "pjm_months_held_2026", "pjm_months_held_2026"], ["val", "pjm_months_held_2025", "pjm_months_held_2025"], ["val", "pjm_peak_demand_mw_2026", "pjm_peak_demand_mw_2026"], ["val", "pjm_peak_demand_mw_2025", "pjm_peak_demand_mw_2025"], ["val", "spp_evening_ramp_3h_max_mw_2025", "spp_evening_ramp_3h_max_mw_2025"], ["val", "spp_months_held_2025", "spp_months_held_2025"], ["val", "spp_peak_demand_mw_2025", "spp_peak_demand_mw_2025"], ["val", "caiso_net_load_min_mw_2022", "caiso_net_load_min_mw_2022"], ["val", "caiso_net_load_min_mw_2020", "caiso_net_load_min_mw_2020"], ["val", "caiso_net_load_min_mw_2021", "caiso_net_load_min_mw_2021"], ["val", "caiso_net_load_min_mw_2025", "caiso_net_load_min_mw_2025"], ["val", "caiso_net_load_min_mw_2026", "caiso_net_load_min_mw_2026"], ["val", "caiso_net_load_min_mw_2019", "caiso_net_load_min_mw_2019"], ["val", "caiso_net_load_min_mw_2024", "caiso_net_load_min_mw_2024"], ["val", "caiso_net_load_min_mw_2023", "caiso_net_load_min_mw_2023"], ["argmin", "nl_min_year", "nl"], ["val", "caiso_ws_share_at_min_2026", "ws26"]]
EXPECTED = {"caiso_evening_ramp_3h_max_mw_2025": 20679.0, "caiso_evening_ramp_3h_max_mw_2026": 23496.75, "caiso_months_held_2025": 12.0, "caiso_months_held_2026": 10.0, "caiso_peak_demand_mw_2025": 43860.0, "caiso_peak_demand_mw_2026": 49959.0, "ercot_evening_ramp_3h_max_mw_2026": 32531.0, "ercot_evening_ramp_3h_max_mw_2025": 27450.0, "ercot_months_held_2025": 12.0, "ercot_months_held_2026": 10.0, "ercot_peak_demand_mw_2025": 83597.0, "ercot_peak_demand_mw_2026": 91075.0, "isone_evening_ramp_3h_max_mw_2026": 5657.0, "isone_evening_ramp_3h_max_mw_2025": 5909.0, "isone_months_held_2026": 10.0, "isone_months_held_2025": 12.0, "isone_peak_demand_mw_2025": 25898.0, "isone_peak_demand_mw_2026": 25289.0, "miso_evening_ramp_3h_max_mw_2025": 24339.0, "miso_evening_ramp_3h_max_mw_2026": 25272.0, "miso_months_held_2025": 12.0, "miso_months_held_2026": 10.0, "miso_peak_demand_mw_2026": 121514.0, "miso_peak_demand_mw_2025": 120343.0, "nyiso_evening_ramp_3h_max_mw_2026": 4693.0, "nyiso_evening_ramp_3h_max_mw_2025": 4071.0, "nyiso_months_held_2025": 12.0, "nyiso_months_held_2026": 10.0, "nyiso_peak_demand_mw_2025": 31857.0, "nyiso_peak_demand_mw_2026": 31097.0, "pjm_evening_ramp_3h_max_mw_2025": 21681.0, "pjm_evening_ramp_3h_max_mw_2026": 23524.0, "pjm_months_held_2026": 10.0, "pjm_months_held_2025": 12.0, "pjm_peak_demand_mw_2026": 162648.0, "pjm_peak_demand_mw_2025": 160560.0, "spp_evening_ramp_3h_max_mw_2025": 10933.0, "spp_months_held_2025": 12.0, "spp_peak_demand_mw_2025": 54411.0, "caiso_net_load_min_mw_2022": 1938.0, "caiso_net_load_min_mw_2020": 4623.333, "caiso_net_load_min_mw_2021": 3021.0, "caiso_net_load_min_mw_2025": 1379.0, "caiso_net_load_min_mw_2026": -1341.5, "caiso_net_load_min_mw_2019": 5249.0, "caiso_net_load_min_mw_2024": 556.0, "caiso_net_load_min_mw_2023": 1658.0, "nl_min_year": "2026", "caiso_ws_share_at_min_2026": 110.407}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q664.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
