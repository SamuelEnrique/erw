"""Reprint the figures of question q571 of chain 920 from q571.csv alone.

What is waiting to connect to the grid of the central plains (the Southwest Power Pool): batteries, solar, wind or gas?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q571.py [q571.csv]
"""
import csv, os, sys

SPEC = [["sum", "all_mw", "all"], ["count", "positions", "all"], ["sum", "battery_mw", "battery"], ["share", "battery_share_pct", "battery_mw", "all_mw"], ["count", "battery_positions", "battery"], ["sum", "hybrid_mw", "hybrid"], ["share", "hybrid_share_pct", "hybrid_mw", "all_mw"], ["count", "hybrid_positions", "hybrid"], ["sum", "solar_mw", "solar"], ["share", "solar_share_pct", "solar_mw", "all_mw"], ["count", "solar_positions", "solar"], ["sum", "wind_mw", "wind"], ["share", "wind_share_pct", "wind_mw", "all_mw"], ["count", "wind_positions", "wind"], ["sum", "thermal_mw", "thermal"], ["share", "thermal_share_pct", "thermal_mw", "all_mw"], ["count", "thermal_positions", "thermal"], ["sum", "state_battery_mw_AR", "st_battery_AR"], ["sum", "state_hybrid_mw_AR", "st_hybrid_AR"], ["sum", "state_solar_mw_AR", "st_solar_AR"], ["sum", "state_thermal_mw_AR", "st_thermal_AR"], ["sum", "state_battery_mw_CO", "st_battery_CO"], ["sum", "state_hybrid_mw_CO", "st_hybrid_CO"], ["sum", "state_solar_mw_CO", "st_solar_CO"], ["sum", "state_thermal_mw_CO", "st_thermal_CO"], ["sum", "state_wind_mw_CO", "st_wind_CO"], ["sum", "state_thermal_mw_IA", "st_thermal_IA"], ["sum", "state_wind_mw_IA", "st_wind_IA"], ["sum", "state_battery_mw_KS", "st_battery_KS"], ["sum", "state_hybrid_mw_KS", "st_hybrid_KS"], ["sum", "state_solar_mw_KS", "st_solar_KS"], ["sum", "state_thermal_mw_KS", "st_thermal_KS"], ["sum", "state_wind_mw_KS", "st_wind_KS"], ["sum", "state_battery_mw_LA", "st_battery_LA"], ["sum", "state_hybrid_mw_LA", "st_hybrid_LA"], ["sum", "state_solar_mw_LA", "st_solar_LA"], ["sum", "state_thermal_mw_LA", "st_thermal_LA"], ["sum", "state_battery_mw_MO", "st_battery_MO"], ["sum", "state_hybrid_mw_MO", "st_hybrid_MO"], ["sum", "state_solar_mw_MO", "st_solar_MO"], ["sum", "state_thermal_mw_MO", "st_thermal_MO"], ["sum", "state_hybrid_mw_MT", "st_hybrid_MT"], ["sum", "state_battery_mw_ND", "st_battery_ND"], ["sum", "state_thermal_mw_ND", "st_thermal_ND"], ["sum", "state_wind_mw_ND", "st_wind_ND"], ["sum", "state_battery_mw_NE", "st_battery_NE"], ["sum", "state_hybrid_mw_NE", "st_hybrid_NE"], ["sum", "state_solar_mw_NE", "st_solar_NE"], ["sum", "state_thermal_mw_NE", "st_thermal_NE"], ["sum", "state_wind_mw_NE", "st_wind_NE"], ["sum", "state_battery_mw_NM", "st_battery_NM"], ["sum", "state_hybrid_mw_NM", "st_hybrid_NM"], ["sum", "state_solar_mw_NM", "st_solar_NM"], ["sum", "state_thermal_mw_NM", "st_thermal_NM"], ["sum", "state_wind_mw_NM", "st_wind_NM"], ["sum", "state_battery_mw_OK", "st_battery_OK"], ["sum", "state_hybrid_mw_OK", "st_hybrid_OK"], ["sum", "state_solar_mw_OK", "st_solar_OK"], ["sum", "state_thermal_mw_OK", "st_thermal_OK"], ["sum", "state_wind_mw_OK", "st_wind_OK"], ["sum", "state_hybrid_mw_SD", "st_hybrid_SD"], ["sum", "state_thermal_mw_SD", "st_thermal_SD"], ["sum", "state_wind_mw_SD", "st_wind_SD"], ["sum", "state_battery_mw_TX", "st_battery_TX"], ["sum", "state_hybrid_mw_TX", "st_hybrid_TX"], ["sum", "state_solar_mw_TX", "st_solar_TX"], ["sum", "state_thermal_mw_TX", "st_thermal_TX"], ["sum", "state_wind_mw_TX", "st_wind_TX"], ["sum", "state_hybrid_mw_WY", "st_hybrid_WY"], ["sum", "state_solar_mw_WY", "st_solar_WY"], ["sum", "state_wind_mw_WY", "st_wind_WY"], ["sum", "state_hybrid_mw_none", "st_hybrid_none"], ["sum", "state_all_mw_AR", "st_all_AR"], ["sum", "state_all_mw_CO", "st_all_CO"], ["sum", "state_all_mw_IA", "st_all_IA"], ["sum", "state_all_mw_KS", "st_all_KS"], ["sum", "state_all_mw_LA", "st_all_LA"], ["sum", "state_all_mw_MO", "st_all_MO"], ["sum", "state_all_mw_MT", "st_all_MT"], ["sum", "state_all_mw_ND", "st_all_ND"], ["sum", "state_all_mw_NE", "st_all_NE"], ["sum", "state_all_mw_NM", "st_all_NM"], ["sum", "state_all_mw_OK", "st_all_OK"], ["sum", "state_all_mw_SD", "st_all_SD"], ["sum", "state_all_mw_TX", "st_all_TX"], ["sum", "state_all_mw_WY", "st_all_WY"], ["sum", "state_all_mw_none", "st_all_none"]]
EXPECTED = {"all_mw": 133972.909, "positions": 624.0, "battery_mw": 30412.87, "battery_share_pct": 22.700761091930904, "battery_positions": 189.0, "hybrid_mw": 19261.8, "hybrid_share_pct": 14.377384311331179, "hybrid_positions": 88.0, "solar_mw": 26516.305, "solar_share_pct": 19.79228875294482, "solar_positions": 141.0, "wind_mw": 22841.46, "wind_share_pct": 17.049312559153282, "wind_positions": 109.0, "thermal_mw": 34940.474, "thermal_share_pct": 26.080253284639802, "thermal_positions": 97.0, "state_battery_mw_AR": 322.5, "state_hybrid_mw_AR": 150.0, "state_solar_mw_AR": 710.74, "state_thermal_mw_AR": 102.2, "state_battery_mw_CO": 1634.0, "state_hybrid_mw_CO": 3806.7, "state_solar_mw_CO": 2190.31, "state_thermal_mw_CO": 662.0, "state_wind_mw_CO": 2727.5, "state_thermal_mw_IA": 4.0, "state_wind_mw_IA": 252.0, "state_battery_mw_KS": 6741.46, "state_hybrid_mw_KS": 2780.0, "state_solar_mw_KS": 8015.98, "state_thermal_mw_KS": 4003.084, "state_wind_mw_KS": 4308.78, "state_battery_mw_LA": 271.5, "state_hybrid_mw_LA": 205.0, "state_solar_mw_LA": 438.5, "state_thermal_mw_LA": 1350.0, "state_battery_mw_MO": 3886.78, "state_hybrid_mw_MO": 325.0, "state_solar_mw_MO": 1235.0, "state_thermal_mw_MO": 2444.1, "state_hybrid_mw_MT": 74.5, "state_battery_mw_ND": 1072.0, "state_thermal_mw_ND": 2990.0, "state_wind_mw_ND": 989.86, "state_battery_mw_NE": 2295.0, "state_hybrid_mw_NE": 905.0, "state_solar_mw_NE": 2577.7, "state_thermal_mw_NE": 6077.0, "state_wind_mw_NE": 1564.0, "state_battery_mw_NM": 589.79, "state_hybrid_mw_NM": 2851.0, "state_solar_mw_NM": 1105.99, "state_thermal_mw_NM": 1637.5, "state_wind_mw_NM": 770.0, "state_battery_mw_OK": 9997.28, "state_hybrid_mw_OK": 4294.6, "state_solar_mw_OK": 6686.002, "state_thermal_mw_OK": 11867.53, "state_wind_mw_OK": 5713.89, "state_hybrid_mw_SD": 270.0, "state_thermal_mw_SD": 137.96, "state_wind_mw_SD": 830.6, "state_battery_mw_TX": 3602.56, "state_hybrid_mw_TX": 2490.0, "state_solar_mw_TX": 3246.083, "state_thermal_mw_TX": 3665.1, "state_wind_mw_TX": 4080.83, "state_hybrid_mw_WY": 950.0, "state_solar_mw_WY": 310.0, "state_wind_mw_WY": 1604.0, "state_hybrid_mw_none": 160.0, "state_all_mw_AR": 1285.44, "state_all_mw_CO": 11020.51, "state_all_mw_IA": 256.0, "state_all_mw_KS": 25849.304, "state_all_mw_LA": 2265.0, "state_all_mw_MO": 7890.88, "state_all_mw_MT": 74.5, "state_all_mw_ND": 5051.86, "state_all_mw_NE": 13418.7, "state_all_mw_NM": 6954.28, "state_all_mw_OK": 38559.302, "state_all_mw_SD": 1238.56, "state_all_mw_TX": 17084.573, "state_all_mw_WY": 2864.0, "state_all_mw_none": 160.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q571.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
